---
status: Textentwurf
autor: Alex
seitenziel: 1
---
# Wahl der OCPP-Version
[[Schreibplan Alex]] · [[OCPP]] · [[Fronius Wattpilot Flex]]

## Ziel und Abgrenzung
Warum passt die gewählte Variante zur Testumgebung? Keine allgemeine Rangliste der Protokollversionen.

## Gliederung und Stichpunkte
- Gerätemodell und Firmware feststellen
- OCPP 1.6J und benötigte Smart-Charging-Funktionen gegenüberstellen
- Neuere Versionen nur anhand nachgewiesener Unterstützung vergleichen

## Quellen und Projektbezug
[[Belegstellen#M07|M07 - F01 - Wattpilot Flex]] · Anleitung S. 81–82, nur Flex Home 11 C6. `OCPP.py`: `ocpp.v16` und `ocpp1.6`.

## Abbildung oder Tabelle
Gerät, Server und Simulator: dokumentiert, konfiguriert, getestet.

## Textentwurf
Der Python-Server verwendet OCPP 1.6J. Für die Auswahl ist entscheidend, welche Protokollvariante beide Kommunikationspartner unterstützen. Ob sich damit die gewünschte Strombegrenzung umsetzen lässt, muss zusätzlich anhand der unterstützten Ladeprofile geprüft werden.

## Offene Fragen
- [ ] Typenschild und unterstützte Profile am Prüfgerät verifizieren.
