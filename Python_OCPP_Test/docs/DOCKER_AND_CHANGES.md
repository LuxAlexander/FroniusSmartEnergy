# Docker-Umstellung, Härtung und Änderungsprotokoll

Branch: `feature/docker-hardening` (Ausgangsstand auf `main`: `b7fa371` + `ROADMAP.md` in `5d20ac1`).

## 1. Vorher/Nachher-Vergleich (für Kapitel 5.7 und 6.3)

| Bereich | Vorher (`main`) | Nachher (`feature/docker-hardening`) |
|---|---|---|
| **Startvorgang** | Drei PowerShell-Skripte (`start.ps1`, `start_all.ps1`, `openems/start.ps1`) öffnen separate Fenster | Ein Docker-Compose-Befehl je Betriebsart (`docker-compose.yml` + optionales Override) |
| **Betriebssystem-Abhängigkeit** | Windows/PowerShell-spezifisch; lokale Python- & Java-21-Installation nötig | Reproduzierbare Container (`python:3.12-slim`, `eclipse-temurin:21-jre`, `nginx:alpine`) |
| **Python-Abhängigkeiten** | Ungepinnt (`pip install ocpp websockets`) | Fixiert in `requirements.txt` (`ocpp==2.0.0`, `websockets==16.1.1`) |
| **Weboberfläche** | `web/index.html` direkt als `file://`, Chart.js vom externen CDN, `web/env.js` mit Klartext-Passwort | `nginx:alpine` auf Port `8088` mit lokal gebündeltem Chart.js `4.4.1` (offline-fähig), kein `env.js` |
| **Port `8081` & Zugriffsschutz** | Offen im gesamten LAN, `Access-Control-Allow-Origin: *`, `/settings` & `/dismiss` per Query-String | Im Standard-/Simulationsbetrieb gar nicht nach außen publiziert; nginx erlaubt nur `/api/{wallbox,settings,history,sessions,dismiss}` und blockiert `/api/mqtt` & `/api/status` (`HTTP 403`). Bei externem OpenEMS: `ALLOW_GOE_IPS` Allowlist + `POST`-JSON-Body |
| **Messung der Regelgüte** | `LAST_PROFILE.time` erst nach Antwort (keine RTT-/Wirkzeitmessung) | `sent_at`, `ack_at`, `rtt_ms`, `applied_ms` in `control_metrics_*.csv`; `last_meter_time` in `/wallbox` & UI |
| **Simulator (`client.py`)** | Fest 60 s `MeterValues`, ignorierte `ChangeConfiguration` | Unterstützt `ChangeConfiguration` (`MeterValueSampleInterval`) und Umgebungsvariablen (`OCPP_URL`, `SIM_MINUTES`, `SAMPLE_INTERVAL`) |
| **Tests** | 17 Unit-Tests | 32 Unit-, HTTP-Härtungs- und OCPP-Konformitätstests (inkl. Negativtests nach Priyasta 2023) |

## 2. Sicherheitsmaßnahmen und bewusste Grenzen

**Umgesetzt:**
- Keine Exposition von Port `8081` im lokalen Betrieb; `nginx` Reverse Proxy mit expliziter Freigabeliste (`403` auf `/api/mqtt`, `/api/status` und alle anderen Pfade).
- `POST` mit JSON-Body und `Content-Length`-Begrenzung (`64 KiB`) sowie Read-Timeouts (`5 s`) für `/settings` und `/dismiss`; `GET` wird mit `405 Method Not Allowed` abgewiesen.
- Kein `Access-Control-Allow-Origin: *` (optional nur über `CORS_ORIGIN`).
- IP-Allowlist (`ALLOW_GOE_IPS`) auf `/status` und `/mqtt` für den Modus mit externem OpenEMS.
- Eingabevalidierung in `update_state()` (ignoriert fehlerhafte/`NaN`/`Infinity`-Werte ohne Absturz), `/history?min=` (`1..1440`), `trip_unit` (`kwh`/`km`) und `bool`-Ausschluss in `update_settings()`.
- Entfernung der Klartext-Passwortübergabe über `web/env.js`.

**Bewusst nicht umgesetzt (Abgrenzung für Kapitel 5.7 und 6.4):**
- Keine Transportverschlüsselung (WSS/TLS) oder Basic Auth auf dem OCPP-Port `9000` (für lokales Labor-LAN konzipiert; produktiv wären OCPP Security Profile 2/3 erforderlich).
- Keine Benutzeranmeldung/Rollenverwaltung in der eigenen Weboberfläche (Port `8088` nur im vertrauenswürdigen lokalen Netz betreiben; bei Bedarf lässt sich `nginx` um Basic Auth erweitern).

## 3. Verifikation und Kennzahlen (Kapitel 6.3)

### 3.1 Automatisierte Tests (ausgeführt am 20.12.2026)
- `Python_OCPP_Test\.venv\Scripts\python.exe -m unittest discover -v`: **32 Tests bestanden in 1.046 s** (`OK`), keine Dateien in `logs/` verändert.
- `docker compose config --quiet` erfolgreich (`exit=0`) für:
  - Basis (`docker-compose.yml` — lokaler Echtbetrieb)
  - Simulation (`-f docker-compose.yml -f docker-compose.sim.yml`)
  - Externes OpenEMS (`-f docker-compose.yml -f docker-compose.external-ems.yml` mit `OPENEMS_IP=192.0.2.50`)
  - Profil `--profile openems-ui`

### 3.2 Live-Container-Kennzahlen (noch ausstehend!)
> **Status:** Docker Engine (`29.8.2`) und Docker Compose (`v5.6.0`) sind installiert, aber **Docker Desktop lief zum Ausführungszeitpunkt nicht** (`open //./pipe/dockerDesktopLinuxEngine`). Es wurden bewusst **keine geschätzten Werte** eingetragen.

Nach dem Start von Docker Desktop einmalig im Ordner `Python_OCPP_Test` ausführen und Ergebnisse hier nachtragen:

```powershell
# 1. Build und Start (Simulation)
docker compose -f docker-compose.yml -f docker-compose.sim.yml build
Measure-Command { docker compose -f docker-compose.yml -f docker-compose.sim.yml up -d --wait }

# 2. Sicherheits- und Funktionsprüfung
Invoke-WebRequest http://localhost:8088/ -UseBasicParsing | Select-Object StatusCode
Invoke-WebRequest http://localhost:8088/vendor/chart.umd.min.js -UseBasicParsing | Select-Object StatusCode
Invoke-WebRequest http://localhost:8088/api/wallbox -UseBasicParsing | Select-Object StatusCode, Content
try { Invoke-WebRequest http://localhost:8088/api/mqtt -UseBasicParsing } catch { $_.Exception.Response.StatusCode.value__ }   # erwartet: 403
try { Invoke-WebRequest http://localhost:8088/api/status -UseBasicParsing } catch { $_.Exception.Response.StatusCode.value__ } # erwartet: 403
Invoke-RestMethod -Method Post -Uri http://localhost:8088/api/settings -ContentType 'application/json' -Body '{"mode":"sofort","current":10}'

# 3. Kennzahlen für Kapitel 6.3 erfassen
docker images --format "table {{.Repository}}:{{.Tag}}\t{{.Size}}"
docker stats --no-stream

# 4. Aufräumen
docker compose -f docker-compose.yml -f docker-compose.sim.yml down
```

| Kennzahl | Gemessener Wert |
|---|---|
| Image-Größe `ocpp-server` / `simulator` | *offen* |
| Image-Größe `openems-edge` (`2026.11.0`) | *offen* |
| Image-Größe `web` (`nginx:alpine` + Chart.js) | *offen* |
| Startzeit `openems-edge` bis Port `8075` gesund | *offen* |
| RAM / CPU im Leerlauf (`docker stats`) | *offen* |
| `rtt_ms` & `applied_ms` (Simulator, `SAMPLE_INTERVAL=10`) | *offen* |
