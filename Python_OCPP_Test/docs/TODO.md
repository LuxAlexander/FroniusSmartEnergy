# Offene Punkte

## Zugriff auf den OCPP-Server beschränken (vorgemerkt am 10.12.2026) — **umgesetzt auf `feature/docker-hardening`**

- Port `8081` wird im Standard- und Simulationsbetrieb nicht mehr nach außen publiziert.
- `web` (`nginx:alpine`) leitet unter `/api/` ausschließlich `wallbox`, `settings`, `history`, `sessions` und `dismiss` weiter; `/api/mqtt`, `/api/status` und alle übrigen Pfade werden mit `HTTP 403` abgewiesen.
- `/settings` und `/dismiss` verlangen `POST` mit JSON-Body (`405` bei `GET`), `Access-Control-Allow-Origin: *` wurde entfernt.
- Im Modus mit externem OpenEMS (`docker-compose.external-ems.yml`) schützt `ALLOW_GOE_IPS=${OPENEMS_IP}` die Endpunkte `/status` und `/mqtt`.
- `web/env.js` mit Klartext-Passwort wurde entfernt.

## Bewusst offene Punkte / nächste Schritte

- [ ] **Live-Docker-Smoke-Test & Kennzahlen (Kapitel 6.3):** Nach Start von Docker Desktop die Befehle aus `docs/DOCKER_AND_CHANGES.md` ausführen und Image-Größen, Startzeit, RAM/CPU sowie `rtt_ms`/`applied_ms` nachtragen.
- [ ] **Hardware-Verifikation:** 15-Minuten-Prüfliste (`docs/HARDWARE_TEST_CHECKLIST.md`) am realen Wattpilot Flex inkl. Pause/Wiederanlauf (Brinkel et al. 2024) und Verhalten bei Server-Ausfall durchführen.
- [ ] **Bewusste Sicherheitsgrenzen dokumentieren (Kapitel 5.7/6.4):** Keine TLS-/Basic-Auth-Absicherung auf OCPP-Port `9000` (Security Profile 2/3) und kein Login auf der Weboberfläche (`:8088`).
