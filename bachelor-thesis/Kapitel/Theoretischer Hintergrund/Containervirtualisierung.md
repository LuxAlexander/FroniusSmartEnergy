---
status: Textentwurf
autor: Alex
seitenziel: 3
---
# Containervirtualisierung
[[Schreibplan Alex]] · [[Docker und Docker Compose]]

## Ziel und Abgrenzung
Welche Teile einer Laufzeitumgebung lassen sich beschreiben und wiederherstellen? Die konkrete Dienstaufteilung bleibt bei Susi.

## Gliederung und Stichpunkte
- Image und laufenden Container unterscheiden
- Prozessisolation und gemeinsam genutzten Kernel einer virtuellen Maschine gegenüberstellen
- Netzwerk und persistente Daten erklären
- Grenzen: veränderliche Tags, externe Dienste und Geräte

## Quellen und Projektbezug
[[Belegstellen#M09|M09 - A129 - Docker]] · Boettiger, PDF-Blatt 4: skriptbasierter Aufbau. [[Belegstellen#M08|M08 - A136 - Docker]] · S. 132: Anwendungsbeispiel, kein Leistungsbeleg für unseren Aufbau.

## Abbildung oder Tabelle
Image, Container und externes Datenverzeichnis an einem Beispiel.

## Textentwurf
Ein Ladevorgang kann länger dauern als die Laufzeit eines einzelnen Serverprozesses. Für die Bereitstellung stellt sich deshalb neben der Frage nach der Softwareumgebung auch die Frage, welche Daten nach einem Neustart noch verfügbar sein müssen.

## Offene Fragen
- [ ] Welche Zustände müssen einen Austausch des Containers überstehen?
