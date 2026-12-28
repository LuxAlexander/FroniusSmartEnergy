---
status: Textentwurf
autor: Alex
seitenziel: 1
---
# Programmiersprache Python
[[Schreibplan Alex]] · [[Python und Bibliotheken]] · [[Technologie- und Versionsübersicht]]

## Ziel und Abgrenzung
Warum eignet sich Python für den Kommunikationsserver? Keine pauschale Aussage zur Echtzeitfähigkeit.

## Gliederung und Stichpunkte
- Asynchrone Verarbeitung mehrerer Nachrichten
- Aufgaben von ocpp und websockets trennen
- SQLite für lokale Sitzungsdaten einordnen

## Quellen und Projektbezug
`OCPP.py`, `charging_sessions.py`, `requirements.txt`. Vergleich mit [[Technische Grundlagen#OpenEMS|OpenEMS - Nativer Server oder Python-Brücke]].

## Abbildung oder Tabelle
Bibliothek → Aufgabe → verwendete Schnittstelle.

## Textentwurf
Der Prototyp verarbeitet die Nachrichten der Ladestation in einem Python-Prozess. Die Bibliothek `websockets` übernimmt die WebSocket-Kommunikation. Für die OCPP-Nachrichten verwendet der Server die Bibliothek `ocpp`. Die Entscheidung über den zulässigen Ladestrom ist davon getrennt in `regler.py` implementiert.

## Offene Fragen
- [ ] Entscheidungsgrund für einen eigenen Prozess statt einer Java-Erweiterung dokumentieren.
