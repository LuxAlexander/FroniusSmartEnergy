# Roadmap und Änderungsprotokoll (`feature/docker-hardening`)

[[Bachelor Thesis]] · Stand: 20.12.2026

## Branch-Strategie
- **`main` (`5d20ac1`):** Enthält unverändert die funktionierenden PowerShell-Startskripte und den bisherigen Python-Stand als sichere Rückfall- und „Vorher“-Referenz, ergänzt um `ROADMAP.md` für das Team.
- **`feature/docker-hardening` (`dbde05b`):** Enthält alle Härtungen, Messinstrumentierung, Tests, Docker-Compose-Dateien, UML-Diagramme und Dokumentation. Noch nicht nach `main` gemergt und noch nicht gepusht.

## Umgesetzte Änderungen (20.12.2026)

1. **Python-Härtung & Messinstrumentierung (`Python_OCPP_Test/`):**
   - `requirements.txt` angelegt (`ocpp==2.0.0`, `websockets==16.1.1`).
   - `OCPP.py`: `goe_http` mit Timeouts, `try/finally`, `64 KiB` Limit, `POST` mit JSON-Body für `/settings` & `/dismiss` (`405` bei `GET`), Entfernung von `Access-Control-Allow-Origin: *`, IP-Allowlist `ALLOW_GOE_IPS` für `/status` & `/mqtt`, Eingabevalidierung in `update_state()` und `/history?min=`.
   - **Latenzmessung für Kap. 6.2:** `sent_at`, `ack_at`, `rtt_ms`, `applied_at`, `applied_ms` → `control_metrics_*.csv` sowie `last_meter_time` in `/wallbox`.
   - `regler.py`: `trip_continue` respektiert nun `ems_ok(now)` (Fallback bei veralteten OpenEMS-Daten); `trip_unit`- und `bool`-Validierung; automatische Begrenzung von `verlauf.jsonl` auf 24 h.
   - `client.py`: Unterstützung von `ChangeConfiguration` (`MeterValueSampleInterval`) und Umgebungsvariablen (`OCPP_URL`, `SIM_MINUTES`, `SAMPLE_INTERVAL`).
   - `web/index.html`: Relative Proxy-Pfade (`/api`, `/ws`), `POST`-JSON, lokales Chart.js `4.4.1`, `env.js` entfernt, Anzeige von `Messwert-Alter` und `Letztes Ladeprofil` (`RTT`, `wirksam nach … s`) in „Übersicht“.
2. **Docker-Compose-Stack (ersetzt die 3 `.ps1`-Skripte auf diesem Branch):**
   - `Dockerfile` (`python:3.12-slim`), `openems/Dockerfile` (`eclipse-temurin:21-jre`, OpenEMS `2026.11.0`), `openems/Dockerfile.ui` (`--profile openems-ui`), `web/Dockerfile` (`nginx:alpine` + Chart.js `4.4.1`) & `web/nginx.conf.template` (Reverse Proxy mit expliziter Freigabeliste; blockiert `/api/mqtt` & `/api/status` mit `403`).
   - `docker-compose.yml` (lokaler Echtbetrieb), `docker-compose.sim.yml` (Simulation), `docker-compose.external-ems.yml` (externes FH-OpenEMS), plus `openems/config-docker-echt` und `openems/config-docker-sim` (inkl. UTF-8-Korrektur in `evcs0.config`).
3. **Dokumentation & UML-Diagramme im Repo:**
   - `Python_OCPP_Test/docs/ARCHITECTURE_UML.md` (Deployment-, Klassen-, Sequenz- und Zustandsdiagramme in Mermaid).
   - `Python_OCPP_Test/docs/DOCKER_AND_CHANGES.md` (Vorher/Nachher-Tabelle, Sicherheitsgrenzen & Benchmark-Template).
   - `Python_OCPP_Test/docs/HARDWARE_TEST_CHECKLIST.md` (15-Minuten-Prüfliste inkl. Brinkel-2024-Pause/Wiederanlauf).
   - `Python_OCPP_Test/README.md` und `Python_OCPP_Test/docs/TODO.md` aktualisiert.

## Verifikationsstatus
- **Bestanden:** `python -m unittest discover -v` → **32/32 Tests OK** (`1.046 s`), keine Schreibzugriffe in `logs/`.
- **Bestanden:** `docker compose config --quiet` → **`exit=0`** für alle 4 Modi (lokal, sim, external-ems, `--profile openems-ui`).
- **Bestanden:** Live-Docker-Smoke-Test (Simulation, 20.12.2026) — Build in `36 s`, Start `up -d --wait` in `7,5 s`, `nginx`-Fix in `web/nginx.conf.template` (`set` vor `rewrite ... break`). HTTP-Checks: `/` `200`, Chart.js `200`, `/api/mqtt` & `/api/status` `403`, `GET /api/settings` `405`, `POST /api/settings` `200`. Echte Kennzahlen: `openems-edge` `593 MB` / `443 MiB`, `ocpp-server` `186 MB` / `30,1 MiB`, `web` `103 MB` / `14,6 MiB`; `control_metrics_*.csv` erfasste `6 A` (`rtt_ms=2,7 ms`, `applied_ms=5310,5 ms`) und `10 A` (`rtt_ms=2,1 ms`, `applied_ms=381,2 ms`).
- **Noch offen:** Vor-Ort-Hardware-Test nach `Python_OCPP_Test/docs/HARDWARE_TEST_CHECKLIST.md`.

## Nächste Schritte nach dem Betreuermeeting (21.12.2026)
1. Falls gewünscht: 15-Minuten-Hardware-Test am Wattpilot Flex durchführen und `logs/echt/` extern sichern.
2. Nach erfolgreicher Prüfung `feature/docker-hardening` in `main` mergen.
3. Fehlende Open-Access-PDFs aus [[Quellenmatrix und Arbeitsplan]] laden und mit dem Schreiben in `Bachelorarbeit_1.docx` (inkl. Z-11-Seitenzahlen) starten.
