# Offene Punkte

## Zugriff auf den OCPP-Server beschränken (vorgemerkt am 10.12.2026) — **umgesetzt auf `feature/docker-hardening`**

- Port `8081` wird im Standard- und Simulationsbetrieb nicht mehr nach außen publiziert.
- `web` (`nginx:alpine`) leitet unter `/api/` ausschließlich `wallbox`, `settings`, `history`, `sessions` und `dismiss` weiter; `/api/mqtt`, `/api/status` und alle übrigen Pfade werden mit `HTTP 403` abgewiesen.
- `/settings` und `/dismiss` verlangen `POST` mit JSON-Body (`405` bei `GET`), `Access-Control-Allow-Origin: *` wurde entfernt.
- Im Modus mit externem OpenEMS (`docker-compose.external-ems.yml`) schützt `ALLOW_GOE_IPS=${OPENEMS_IP}` die Endpunkte `/status` und `/mqtt`.
- `web/env.js` mit Klartext-Passwort wurde entfernt.

## Bewusst offene Punkte / nächste Schritte

- [x] **Live-Docker-Smoke-Test & Kennzahlen (Kapitel 6.3):** Am 20.12.2026 im Simulationsbetrieb ausgeführt; `nginx`-Proxy-Reihenfolge behoben und echte Werte in `docs/DOCKER_AND_CHANGES.md` protokolliert (`openems-edge` `593 MB` / `443 MiB`, Startzeit `7,5 s`, `rtt_ms` `2,1–2,7 ms`).
- [ ] **Hardware-Verifikation:** 15-Minuten-Prüfliste (`docs/HARDWARE_TEST_CHECKLIST.md`) am realen Wattpilot Flex inkl. Pause/Wiederanlauf (Brinkel et al. 2024) und Verhalten bei Server-Ausfall durchführen.
- [ ] **Bewusste Sicherheitsgrenzen dokumentieren (Kapitel 5.7/6.4):** Keine TLS-/Basic-Auth-Absicherung auf OCPP-Port `9000` (Security Profile 2/3) und kein Login auf der Weboberfläche (`:8088`).
