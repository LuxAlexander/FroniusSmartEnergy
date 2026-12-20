# Wattpilot, OCPP-Server und OpenEMS (Docker)

```text
Wallbox / client.py ──OCPP 1.6J (:9000)──► ocpp-server (OCPP.py + regler.py) ──HTTP go-e (:8081 intern)──► openems-edge (2026.11.0)
                                                   ▲                                                                ▲
                                                   │ /api/* (Freigabeliste)                                         │ /ws (WebSocket)
                                                   └────────────────── web (nginx:alpine, :8088) ───────────────────┘
```

Ausführliche UML-Diagramme (Deployment, Klassen, Sequenz, Zustände) liegen in [docs/ARCHITECTURE_UML.md](docs/ARCHITECTURE_UML.md).

- **`ocpp-server` (`OCPP.py`, `regler.py`, `charging_sessions.py`):** OCPP-1.6J-Central-System (Port `9000`), go-e-HTTP-Adapter (Port `8081`, nur intern bzw. per `ALLOW_GOE_IPS` freigegeben), Laderegelung (5 Modi, Zeitplan, Fallback), SQLite-Ladevorgänge und Latenzmessung (`control_metrics_*.csv`).
- **`openems-edge`:** OpenEMS Edge `2026.11.0` (`eclipse-temurin:21-jre`), WebSocket API (`8075`) und Felix ConfigMgr (`8080`).
- **`web`:** `nginx:alpine` auf `http://localhost:8088` mit lokal gebündeltem Chart.js `4.4.1` (offline-fähig) und Reverse Proxy. `/api/mqtt` und `/api/status` sind im Proxy gesperrt (`HTTP 403`).
- **`simulator` (`client.py`, optional):** Simuliert die Fronius Wattpilot Flex inkl. `SetChargingProfile`, `GetConfiguration` und `ChangeConfiguration` (`MeterValueSampleInterval`).

> **Hinweis:** Die bisherigen PowerShell-Startskripte (`start.ps1`, `start_all.ps1`, `openems/start.ps1`) bleiben als Rückfallstand auf dem Branch `main` erhalten. Auf `feature/docker-hardening` läuft das System vollständig über Docker Compose.

## Voraussetzungen

- Docker Engine + Docker Compose v2/v5 (z. B. Docker Desktop)
- Für lokale Unit-Tests ohne Docker: Python 3.10+ mit `pip install -r requirements.txt` (`ocpp==2.0.0`, `websockets==16.1.1`)

## Starten mit Docker Compose

Alle Befehle im Ordner `Python_OCPP_Test/` ausführen.

### 1. Simulation (Wallbox-Simulator + simulierte 500-W-PV)

```powershell
docker compose -f docker-compose.yml -f docker-compose.sim.yml up --build
```

- Nutzt `openems/config-docker-sim` und speichert Daten getrennt in `logs/sim/`.
- Optionale Parameter über Umgebungsvariablen oder `.env`: `SIM_MINUTES` (Standard `60`), `SAMPLE_INTERVAL` (Standard `60`, wird bei Anmeldung vom Server per `ChangeConfiguration` auf `10` s gestellt).

### 2. Lokaler Echtbetrieb (echte Wallbox, keine Simulatoren)

```powershell
docker compose up --build
```

- Nutzt `openems/config-docker-echt` (ohne PV-Simulator) und speichert Daten getrennt in `logs/echt/`.
- In der Wattpilot-App als `CentralSystemAddress` `ws://<IP-dieses-Rechners>:9000/<ID>` eintragen; Port `9000` in der Firewall freigeben. Simulator nie gleichzeitig verbinden.
- Reale Zähler (Fronius Modbus TCP, OpenDTU, Shelly) können in der OpenEMS-Konfiguration (`http://localhost:8080/system/console/configMgr`, `admin` / `admin`) angelegt werden.

### 3. Externes OpenEMS Edge (z. B. FH-Labor)

1. `.env.example` als `.env` kopieren und `OPENEMS_IP`, `OPENEMS_PORT`, `OPENEMS_PASSWORD`, ggf. `OPENEMS_EVCS` und `OPENEMS_EDGE` eintragen.
2. Im externen OpenEMS `Evcs.Goe.ChargerHome` mit `ip = <IP-dieses-Rechners>:8081` anlegen.
3. Starten:

```powershell
docker compose -f docker-compose.yml -f docker-compose.external-ems.yml up --build
```

Dabei wird `openems-edge` deaktiviert und Port `8081` ausschließlich für `OPENEMS_IP` (plus Loopback) per `ALLOW_GOE_IPS` freigegeben.

### Optionale OpenEMS-UI (`:4200`)

```powershell
docker compose --profile openems-ui up -d
```

## Oberflächen und Endpunkte

| Was | Adresse | Hinweis |
|---|---|---|
| **Eigene Weboberfläche** | http://localhost:8088 | nutzt `/api/*` und `/ws` über nginx (offline-fähig) |
| OpenEMS-Konfiguration | http://localhost:8080/system/console/configMgr | `admin` / `admin` |
| OpenEMS-UI (optional) | http://localhost:4200 | nur mit `--profile openems-ui`, Passwort `user` |
| OCPP-WebSocket (Wallbox) | `ws://<Server-IP>:9000/<CP-ID>` | OCPP 1.6J |
| go-e-API (`/status`, `/mqtt`) | `http://ocpp-server:8081` | intern; über nginx auf `:8088` mit `403` gesperrt |

## Lademodi und Messdaten

| Modus | Verhalten |
|---|---|
| PV-optimiert (Standard) | mindestens 6 A, mehr sobald die PV reicht |
| Sofortladen | fester Strom (unabhängig von OpenEMS) |
| Eco | nur bei PV-Überschuss über der Startschwelle (`start_w` / `stop_w`, Mindestdauern) |
| Zielladen | spätestens rechtzeitig mit Maximalstrom bis Abfahrt; mit Prognose bevorzugt im sonnigsten Fenster; `trip_continue` respektiert den OpenEMS-Fallback |
| OpenEMS | Vorgabe des OpenEMS-Controllers (`ctrlEvcs0`) |

Protokolldateien im gemounteten Datenordner (`logs/echt/` bzw. `logs/sim/`):
- `wattpilot_daten_<Datum>_<Uhrzeit>.csv`: alle OCPP-Nachrichten
- `control_metrics_<Datum>_<Uhrzeit>.csv`: `ProfileSent` (`sent_at`, `ack_at`, `rtt_ms`) und `ProfileApplied` (`applied_ms`, `offered_a`, `import_l1_a`)
- `charging_sessions.sqlite3`: dauerhafte Ladevorgänge inkl. PV-/Netz-Aufteilung
- `einstellungen.json`: gespeicherte Ladeeinstellungen
- `verlauf.jsonl`: auf 24 h begrenzter Diagrammverlauf

## Sicherheit (kurz)

- `/settings` und `/dismiss` akzeptieren ausschließlich `POST` mit JSON-Body (`405` bei `GET`), maximal 64 KiB.
- Kein `Access-Control-Allow-Origin: *` (bei Bedarf explizit über `CORS_ORIGIN`).
- Keine Klartext-Passwortdatei (`web/env.js`) mehr für den Browser.
- **Bewusste Grenzen:** Kein OCPP-TLS/Basic-Auth auf Port `9000` und kein Login in der eigenen Weboberfläche (`:8088`). Nur im vertrauenswürdigen lokalen Netz betreiben.

## Tests

```powershell
python -m unittest discover -v
```

Es laufen 32 Tests (Lademodi, Zeitplan über Mitternacht, Fallback, Validierung, Verlauf-Kappung, SQLite-Ladevorgänge, `goe_status()`, HTTP-Härtung, OCPP-Negativtests und Latenzmessung). Die Tests brauchen keine laufenden Container und schreiben nicht in `logs/`.

## Weiterführende Dokumente

- [docs/ARCHITECTURE_UML.md](docs/ARCHITECTURE_UML.md) — UML-Diagramme (Deployment, Klassen, Sequenz, Zustände)
- [docs/DOCKER_AND_CHANGES.md](docs/DOCKER_AND_CHANGES.md) — Vorher/Nachher-Vergleich, Sicherheitsgrenzen & Benchmark-Status
- [docs/HARDWARE_TEST_CHECKLIST.md](docs/HARDWARE_TEST_CHECKLIST.md) — 15-Minuten-Prüfliste für den nächsten Hardware-Test
- [docs/TODO.md](docs/TODO.md) — offene Punkte und bewusste Abgrenzungen
