---
status: Textentwurf
autor: Alex
seitenziel: 1
---
# Docker als Werkzeug
[[Schreibplan Alex]] · [[Docker und Docker Compose]] · [[Technologie- und Versionsübersicht]]

## Ziel und Abgrenzung
Die Werkzeugwahl begründen, ohne die Containergrundlagen oder Susis Betriebsanleitung zu wiederholen.

## Gliederung und Stichpunkte
- Python und Java getrennt bereitstellen
- Abhängigkeiten über Compose beschreiben
- Alternative lokale Einzelinstallation hinsichtlich Einrichtung und Wartung vergleichen

## Quellen und Projektbezug
`docker-compose.yml`, `docker-compose.sim.yml` und [[Belegstellen#M09|M09 - A129 - Docker]].

## Abbildung oder Tabelle
Dienst → Laufzeit → persistente Daten.

## Textentwurf
Der Prototyp verbindet einen Python-Server mit einer Java-Laufzeit für OpenEMS Edge. Separate Dockerfiles beschreiben die beiden Umgebungen. Docker Compose legt fest, welche Dienste gemeinsam gestartet werden. Für den Simulationsbetrieb ergänzt eine weitere Compose-Datei die Konfiguration.

## Offene Fragen
- [ ] Welche Vorteile wurden gemessen, welche nur erwartet?
