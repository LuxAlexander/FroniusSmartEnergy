# Technologie- und Versionsübersicht
[[Schreibplan Alex]]

## Was ist im Projekt festgelegt?
Repository `e63d69a`, Pfade relativ zu `Python_OCPP_Test/`. Die Angaben beschreiben die Build-Vorgaben, nicht zwingend die laufenden Container. Die Dokumentationslinks sind Prüfstellen, keine ausgewerteten Literaturbelege.

| Werkzeug | Stand | Einsatz und Auswahlgrund | Nachweis · Dokumentation |
|---|---|---|---|
| [[OCPP]] | 1.6J | gemeinsames Nachrichtenformat für Server und Simulator | `OCPP.py` · [[Belegstellen#M07|M07 - F01 - Wattpilot Flex]] |
| [[OpenEMS]] Edge | 2026.11.0 | Messwerte und Energiemanagement | `openems/Dockerfile` · [Projekt](https://github.com/OpenEMS/openems) |
| Java | Temurin 21 JRE | Ausführung der Edge-JAR | `openems/Dockerfile` · [Adoptium](https://adoptium.net/) |
| [[Python und Bibliotheken]] | 3.12-slim | asynchroner Kommunikationsserver | `Dockerfile` · [Python](https://docs.python.org/3.12/) |
| ocpp | 2.0.0 | OCPP-Nachrichten verarbeiten | `requirements.txt` · [Paket](https://pypi.org/project/ocpp/2.0.0/) |
| websockets | 16.1.1 | WebSocket-Verbindungen | `requirements.txt` · [Paket](https://pypi.org/project/websockets/) |
| SQLite | Laufzeit offen | lokale Sitzungen ohne eigenen Datenbankdienst | `charging_sessions.py` · [SQLite](https://sqlite.org/docs.html) |
| [[Docker und Docker Compose]] | CLI 29.8.2, Compose v5.6.0 | Laufzeiten trennen und gemeinsam starten | lokale CLI-Abfrage vom 26.12.2026, keine Mindestversion · [Compose](https://docs.docker.com/compose/) |
| nginx | alpine, beweglicher Tag | statische Dateien und Reverse Proxy | `web/Dockerfile`, `web/nginx.conf.template` · [nginx](https://nginx.org/en/docs/) |
| Chart.js | 4.4.1 | Diagramme lokal bereitstellen | `web/Dockerfile` · [Projekt](https://github.com/chartjs/Chart.js) |
| HTML, CSS, JavaScript | Webstandards | Bedienoberfläche im Browser | `web/index.html` · [MDN](https://developer.mozilla.org/) |

## Vor der Übernahme
- [ ] Für jede Software die Lizenz der eingesetzten Fassung im Original prüfen. Für OCPP die Nutzungsbedingungen der Spezifikation gesondert erfassen. Webstandards sind keine installierten Pakete.
- [ ] Image-Digests, SQLite-Version, Docker-Engine und Browser beim Versuch festhalten. CLI und Engine nicht gleichsetzen.
- [ ] Auswahlgründe mit den Projektentscheidungen abgleichen. Frontend und Edge mit Susi abstimmen.
