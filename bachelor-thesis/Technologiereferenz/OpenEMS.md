# OpenEMS
[[Schreibplan Alex]] · [[Technologie- und Versionsübersicht]]

## Schnittstelle zu Susis Kapiteln
Die Wallbox spricht OCPP mit dem Python-Server. OpenEMS Edge nutzt dessen HTTP-Schnittstelle im go-e-Format. Die OCPP-Verbindung endet damit am Python-Server, nicht an Edge. Der Regler liest seinerseits Messwerte von Edge über WebSocket.

| Funktion | Projektstelle |
|---|---|
| Profil an die Wallbox übertragen | `OCPP.py`, Port 9000 |
| Daten für Edge bereitstellen | go-e-Adapter, intern Port 8081 |
| Messwerte aus Edge beziehen | `regler.py`, WebSocket 8075 |

**Abstimmung:** Wer setzt je Modus das Limit? Für `openems` und `pv` getrennt aufzeichnen. Den nativen OpenEMS-Server nur als Alternative beschreiben.

[[Technische Grundlagen#OpenEMS|OpenEMS - Nativer Server oder Python-Brücke]] · [[Belegstellen#M05|M05 - A167 - OpenEMS]] (S. 19: industrieller Kontext, kein Nachweis für die Wattpilot) · [[Lademanagement und Regelung]].
