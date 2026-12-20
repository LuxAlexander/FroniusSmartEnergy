# Roadmap – `FroniusSmartEnergy`

**Aktiver Entwicklungsbranch:** `feature/docker-hardening`  
**Stabiler Stand:** `main` (PowerShell-Startskripte und bisheriger Python-Stand bleiben bis zur erfolgreichen Hardware-Verifikation unverändert erhalten.)

> Hinweis für das Team (Alex & Susi): Alle größeren Umbauten, Docker-Dateien und Tests entstehen zunächst auf dem Branch `feature/docker-hardening`, damit `main` jederzeit als funktionierender Demo- und Rückfallstand („Vorher“-Referenz für Kapitel 5.7/6.3) verfügbar bleibt. Erst nach erfolgreicher Prüfung (Unit-Tests, Docker-Simulation, ggf. Hardware-Test) wird in `main` gemergt.

## Geplante Arbeitspakete auf `feature/docker-hardening`

1. **Python-Härtung, Messinstrumentierung & Tests (`Python_OCPP_Test/`)**
   - Abhängigkeiten fixieren (`requirements.txt`: `ocpp==2.0.0`, `websockets==16.1.1`).
   - `OCPP.py`: HTTP-Fehlerbehandlung/Timeouts, `POST` mit JSON-Body für `/settings` und `/dismiss`, IP-Allowlist (`ALLOW_GOE_IPS`) für `/status` und `/mqtt`, Entfernung von `Access-Control-Allow-Origin: *`, Eingabevalidierung in `update_state()`, Latenzmessung (`sent_at`, `ack_at`, `rtt_ms`, `applied_ms` → `logs/control_metrics.csv`) und `last_meter_time`.
   - `regler.py`: `trip_continue`-Fallback bei veralteten OpenEMS-Daten beheben, `trip_unit`- und `bool`-Validierung, Begrenzung von `verlauf.jsonl` auf 24 h.
   - `client.py`: Unterstützung von `ChangeConfiguration` (`MeterValueSampleInterval`), sodass der Simulator das 10-s-Intervall des Servers übernimmt.
   - `web/index.html`: relative Proxy-Pfade (`/api`, `/ws`), `POST`-Aufrufe, lokal gebündeltes Chart.js (offline-fähig), Anzeige von Messwert-Alter und letztem Ladeprofil (`rtt_ms`/`applied_ms`) in der Übersicht. Kein Klartext-Passwort in `env.js`.
   - Erweiterte Unit- und OCPP-Konformitätstests (alle 5 Lademodi, Zeitplan über Mitternacht, Fallback, HTTP-Härtung, negative/fehlerhafte OCPP-Nachrichten).

2. **Containerisierung mit Docker Compose (3 Kern-Container)**
   - `ocpp-server` (Python 3.12-slim, Port `9000` nach außen, Port `8081` intern bzw. allowlisted bei externem OpenEMS).
   - `openems-edge` (Eclipse Temurin JRE 21, OpenEMS Edge `2026.11.0`, getrennte Konfigurationen für Simulation und Echtbetrieb).
   - `web` (`nginx:alpine` mit lokalem Chart.js und Reverse Proxy: erlaubt nur `/api/{wallbox,settings,history,sessions,dismiss}` und `/ws`, blockiert `/api/mqtt` und `/api/status`).
   - Modi: Standard = lokaler Echtbetrieb (`docker-compose.yml`), Simulation (`-f docker-compose.sim.yml`), externes FH-OpenEMS (`-f docker-compose.external-ems.yml`), optionale OpenEMS-UI (`--profile openems-ui`).
   - Die drei alten PowerShell-Startskripte werden auf dem Feature-Branch entfernt (bleiben auf `main` erhalten).

3. **UML-Diagramme, Dokumentation & Hardware-Prüfliste**
   - `Python_OCPP_Test/docs/ARCHITECTURE_UML.md` (Deployment-, Klassen-, Sequenz- und Zustandsdiagramme in Mermaid).
   - `Python_OCPP_Test/docs/DOCKER_AND_CHANGES.md` (Vorher/Nachher-Vergleich & echte Container-Kennzahlen für Kapitel 6.3).
   - `Python_OCPP_Test/docs/HARDWARE_TEST_CHECKLIST.md` (15-Minuten-Prüfliste für den nächsten Vor-Ort-Test).
   - Aktualisierte `Python_OCPP_Test/README.md` und `Python_OCPP_Test/docs/TODO.md`.

4. **Quellenabgleich & Obsidian-Wissensbasis (`C:\AI_Workspace\Studio Notes\Projects\bachelor-thesis\`)**
   - Aktualisierung der Architektur- und Codeverweise, Kapitel-Quellenmatrix (`2.1–6.4`) mit FH-WS26-Z-11-Seitenverweisen und korrigiertem *Hsaini 2022*-Eintrag sowie KI-Nutzungsprotokoll-Vorlage für Kapitel 8.
   - `.docx`-Dateien und PDFs unter `Theorie/` bleiben bewusst unverändert.
