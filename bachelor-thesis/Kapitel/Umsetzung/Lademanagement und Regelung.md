---
status: Gliederung
autor: Alex
seitenziel: 5
---
# Lademanagement und Regelung
[[Schreibplan Alex]] · [[OpenEMS]] · [[OCPP]]

## Ziel und Abgrenzung
Wer bestimmt den Sollwert, wer übermittelt ihn und wann wechselt die Zuständigkeit?

## Gliederung und Stichpunkte
- Eingangsgrößen und Vorzeichen festlegen
- Modi pv, sofort, eco, trip und openems vergleichen
- Zeitplan und Grenzen einordnen
- Veraltete Werte und Rückkehr in den Normalbetrieb beschreiben

## Quellen und Projektbezug
`regler.py` · `STALE_S`, `OCPP.py` · Profilausgabe. [[Belegstellen#M01|M01 - A126 - Lademanagement]] als Vergleich für die Auswertung.

## Abbildung oder Tabelle
Entscheidungstabelle mit Modus, Datenquelle, Sollwertgeber und Ausfallverhalten.

## Textentwurf
<!-- Hier beginnt der eigenständige Kapiteltext. -->

## Offene Fragen
- [ ] Was passiert bei gleichzeitigem Zeitplanende und Messwertausfall?
