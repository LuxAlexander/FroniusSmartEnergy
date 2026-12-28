# Docker und Docker Compose
[[Schreibplan Alex]] · [[Technologie- und Versionsübersicht]]

## Welche Datei beantwortet welche Frage?
- `Dockerfile` und `openems/Dockerfile`: Wie werden die Laufzeiten bereitgestellt?
- `docker-compose.yml`: Wie arbeiten `ocpp-server`, `openems-edge` und `web` zusammen? `openems-ui` ist ein optionales Profil.
- `docker-compose.sim.yml`: Welche Komponente ersetzt die reale Wallbox?
- `docker-compose.external-ems.yml`: Welche Einstellungen ändern sich bei externem EMS?

**Prüfidee:** Nach einem Neustart nicht nur den Containerstatus erfassen. Prüfen, wann wieder ein aktueller Messwert ankommt und ob die letzte Sitzung verfügbar bleibt.

[[Containervirtualisierung]] erklärt das Prinzip, [[Docker als Werkzeug]] die Auswahl und [[Bewertung der Containerisierung und Deployment]] das Ergebnis. [[Belegstellen#M09|M09 - A129 - Docker]] für den methodischen Hintergrund.
