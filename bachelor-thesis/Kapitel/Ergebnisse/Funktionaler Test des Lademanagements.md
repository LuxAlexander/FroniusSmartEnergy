---
status: Gliederung
autor: Alex
seitenziel: 4
---
# Funktionaler Test des Lademanagements
[[Schreibplan Alex]] · [[OCPP]] · [[Fronius Wattpilot Flex]]

## Ziel und Abgrenzung
Die Wirkung eines Ladeprofils prüfen. Eine Bestätigung allein genügt nicht.

## Gliederung und Stichpunkte
- Ausgangszustand und Sollwertwechsel dokumentieren
- Sendezeit, Antwort und Messung getrennt erfassen
- Angebot und Bezug pro Phase vergleichen
- Fehlende Daten und verzögerten Wiederanlauf ausweisen

## Quellen und Projektbezug
[[Belegstellen#M04|M04 - O16 - OCPP]] · S. 102 und [[Studiennotizen#Brinkel 2024|Brinkel 2024 - Ladepausen und verzögerter Start]]. `control_metrics_*.csv` mit Messprotokoll abgleichen.

## Abbildung oder Tabelle
Zeitreihe mit Grenzwert, Current.Offered und Current.Import in A.

## Textentwurf
<!-- Hier beginnt der eigenständige Kapiteltext. -->

## Offene Fragen
- [ ] Abtastintervall, Beobachtungsfenster und Toleranz vor dem Versuch festlegen.
