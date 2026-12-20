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

### 3.2 Live-Container-Kennzahlen (gemessen am 20.12.2026, Simulation)
Getestet mit Docker Engine `29.8.2` und Docker Compose `v5.6.0` (Windows/WSL2). Im Live-Lauf wurde dabei ein nginx-Reihenfolgefehler in `web/nginx.conf.template` entdeckt und sofort behoben (`set $ocpp_upstream` muss vor `rewrite ... break;` stehen).

- **Build:** `docker compose -f docker-compose.yml -f docker-compose.sim.yml build` → alle 4 Images erfolgreich gebaut (**36 s**, inkl. Download von OpenEMS `2026.11.0` und Chart.js `4.4.1`).
- **Start & Gesundheitscheck:** `up -d --wait` → alle Container inkl. `openems-edge` (`Port 8075`) gesund nach **7,5 s**.
- **OCPP & OpenEMS Kopplung:** `TESTCP01` hat `ChangeConfiguration(MeterValueSampleInterval=10)` mit `Accepted` bestätigt und alle 7 `GetConfiguration`-Schlüssel gemeldet; `openems-edge` hat sich über den Hostnamen `ocpp-server:8081` verbunden (`evcs0`) und `regler.py` authentifizierte sich ohne Fehler (`User [owner:Owner] connected.`).
- **HTTP- und Sicherheitsprüfung (`http://localhost:8088`):**
  - `GET /` → **`200`**
  - `GET /vendor/chart.umd.min.js` → **`200`** (`205 399` Bytes, offline ausgeliefert)
  - `GET /api/mqtt` → **`403`** (gesperrt)
  - `GET /api/status` → **`403`** (gesperrt)
  - `GET /api/settings` → **`405`** (nur `POST`)
  - `GET /api/wallbox` → **`200`** (`connected: ["TESTCP01"]`, `openems_ok: true`, `last_meter_time` gesetzt)
  - `POST /api/settings` (`{"mode":"sofort","current":10}`) → **`200`** (`error: null`, Wechsel auf `10 A` erfolgreich)

| Kennzahl | Gemessener Wert (Simulation, 20.12.2026) |
|---|---|
| Image-Größe `python_ocpp_test-openems-edge:latest` (`2026.11.0`) | `593 MB` |
| Image-Größe `python_ocpp_test-ocpp-server:latest` | `186 MB` |
| Image-Größe `python_ocpp_test-simulator:latest` | `186 MB` |
| Image-Größe `python_ocpp_test-web:latest` (`nginx:alpine` + Chart.js) | `103 MB` |
| Startzeit `up -d --wait` (inkl. `openems-edge` bis Port `8075` gesund) | `7,5 s` |
| RAM / CPU `openems-edge` (`docker stats --no-stream`) | `443 MiB` / `0,56 %` |
| RAM / CPU `ocpp-server` | `30,12 MiB` / `0,02 %` |
| RAM / CPU `simulator` | `27,74 MiB` / `0,01 %` |
| RAM / CPU `web` | `14,57 MiB` / `0,00 %` |
| `SetChargingProfile` → `6 A` (`pv`, `control_metrics_*.csv`) | `rtt_ms = 2,7 ms`, `applied_ms = 5310,5 ms` (`offered_a=6.0`, `import_l1_a=6.0`) |
| `SetChargingProfile` → `10 A` (`sofort`, `control_metrics_*.csv`) | `rtt_ms = 2,1 ms`, `applied_ms = 381,2 ms` (`offered_a=10.0`, `import_l1_a=10.03`) |

> **Hinweis zur Einordnung:** `rtt_ms` und `applied_ms` stammen hier aus der **Docker-Simulation** (lokales Bridge-Netz, `SAMPLE_INTERVAL=10`). Für reale Wallbox-Latenzen weiterhin die 15-Minuten-Prüfliste (`docs/HARDWARE_TEST_CHECKLIST.md`) am Wattpilot Flex durchführen und getrennt ausweisen!
