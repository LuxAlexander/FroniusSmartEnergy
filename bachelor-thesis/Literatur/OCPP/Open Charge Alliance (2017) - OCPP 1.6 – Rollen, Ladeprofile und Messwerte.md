---
Originaltitel: "Open Charge Point Protocol 1.6"
Autoren: ["Open Charge Alliance"]
Jahr: 2017
Quellentyp: "Spezifikation"
Hauptthema: "OCPP"
WeitereThemen: ["Lademanagement", "Regelung"]
Sprache: "Englisch"
Recherche: "Passagen ausgewertet"
Lesestand: false
Verwendung: 
Favorit: true
DOI: 
QuellenID: "O16"
---
# OCPP 1.6 – Rollen, Ladeprofile und Messwerte
[[OCPP - Literaturübersicht|OCPP]] · [Originaldokument](../../../Quellenarchiv/Bachelorarbeit/OCPP/Open%20Charge%20Point%20Protocol%201.6.pdf) · [OCA-Protokollseite](https://openchargealliance.org/protocols/open-charge-point-protocol)

## Kurzbeschreibung und Relevanz
Erste Anlaufstelle für die Frage, was eine positive Profilantwort tatsächlich belegt.

## Inhaltliche Zusammenfassung
Die Spezifikation grenzt die Kommunikation zwischen Ladestation und zentralem System von der Fahrzeugseite ab. Das zentrale System übermittelt ein Ladeprofil. Die Antwort der Station bewertet die Verarbeitung dieser Nachricht. Weitere Einschränkungen können verhindern, dass die Station dem Zeitplan exakt folgt.

Für einen Versuch sind deshalb drei Beobachtungen zu trennen: die Profilantwort, der maximal angebotene Strom (`Current.Offered`) und der tatsächliche Strom zum Fahrzeug (`Current.Import`). Ein Fahrzeug kann schon vor dem Profilwechsel weniger Strom beziehen als anschließend zulässig ist.

## Zentrale Erkenntnis und Fundstelle
Eine Profilantwort ist kein Nachweis für eine bestimmte Stromaufnahme.

Rollen: S. 4–5 und 8 (PDF 9–10, 13). `SetChargingProfile.conf`: § 6.44, S. 70 (PDF 75). Stromgrößen: S. 86 (PDF 91).  
Suchanker im Original: „This does not guarantee the schedule will be followed to the letter.“

## Verwendungsmöglichkeiten
[[Open Charge Point Protocol]] · [[Lademanagement und Regelung]] · [[Funktionaler Test des Lademanagements]]

**Leitfrage:** Welcher Messwert müsste sich ändern, wenn die Station das Angebot begrenzt, das Fahrzeug aber bereits weniger Strom bezieht?

## Kritische Betrachtung
Die Definition eines Messwerts garantiert nicht, dass die verwendete Wallbox ihn meldet.

## Eigene Gedanken

## Literaturangabe
Open Charge Alliance (2017). *Open Charge Point Protocol 1.6*. Edition 2 FINAL, 28.09.2017. Open Charge Alliance.

KI-gestützte Auswertung der genannten Stellen · [[Technische Grundlagen#OCPP 1.6|OCPP 1.6 - Vom Profil zum Messwert]]
