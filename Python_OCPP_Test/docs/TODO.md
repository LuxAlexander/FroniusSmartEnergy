# Offene Punkte

## Zugriff auf den OCPP-Server beschränken (vorgemerkt am 10.12.2026)

Jede Person im selben Netz kann über Port 8081 die Ladeeinstellungen ändern (`/settings`) und Daten lesen (`/wallbox`, `/sessions`, `/history`). Der Branch `feature/charging-sessions` beschränkt nur `/sessions` auf den lokalen Rechner.

Zu beachten:
- `/status` und `/mqtt` braucht OpenEMS, auch wenn es auf einem anderen Rechner läuft.
- Die Oberfläche darf sich von einem anderen Rechner verbinden, wenn das gewünscht ist (Reiter „Verbindung“).
- `/mqtt` steuert ebenfalls das Laden (im Modus „OpenEMS“) und sollte nur von OpenEMS erreichbar sein.
