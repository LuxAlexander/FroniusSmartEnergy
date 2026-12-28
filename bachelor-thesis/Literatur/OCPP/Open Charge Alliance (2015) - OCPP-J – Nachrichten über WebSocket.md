---
Originaltitel: "Open Charge Point Protocol JSON 1.6, OCPP-J 1.6 Specification"
Autoren: ["Open Charge Alliance"]
Jahr: 2015
Quellentyp: "Spezifikation"
Hauptthema: "OCPP"
WeitereThemen: ["WebSocket", "JSON"]
Sprache: "Englisch"
Recherche: "Passagen ausgewertet"
Lesestand: false
Verwendung: 
Favorit: true
DOI: 
QuellenID: "OCPP-J"
---
# OCPP-J – Nachrichten über WebSocket
[[OCPP - Literaturübersicht|OCPP]] · [Originaldokument](../../../Quellenarchiv/Bachelorarbeit/OCPP/Open%20Charge%20Point%20Protocol%20JSON%201.6%2C%20OCPP-J%201.6%20Specification.pdf) · [OCA-Protokollseite](https://openchargealliance.org/protocols/open-charge-point-protocol)

## Kurzbeschreibung und Relevanz
Damit lässt sich ein echter Nachrichtenausschnitt erklären, ohne Transport und Ladeentscheidung zu vermischen.

## Inhaltliche Zusammenfassung
Ein `CALL` enthält Nachrichtentyp, Kennung, Aktion und Nutzdaten. Im `CALLRESULT` stehen Nachrichtentyp, dieselbe Kennung und die Antwortdaten. Ein `CALLERROR` ergänzt stattdessen Fehlercode, Beschreibung und Details.

Die Kennung ordnet auch bei mehreren offenen Anfragen eine Antwort der richtigen Anfrage zu. Für eine Sequenzgrafik lohnt es sich, die Kennung auf beiden Pfeilen zu zeigen. Ob die Ladestation ein Profil annimmt, ergibt sich erst aus dem Inhalt der Antwort.

## Zentrale Erkenntnis und Fundstelle
Die Nachrichtenkennung verbindet Anfrage und Antwort.

S. 11–13 (PDF 13–15), Tabellen zu Call, CallResult und CallError.  
Suchanker im Original: „This must be the exact same ID that is in the call request“

## Verwendungsmöglichkeiten
[[Open Charge Point Protocol]] · [[OCPP-Server]] · [[Wahl der OCPP-Version]]

**Leitfrage:** Woran unterscheidet man einen Fehler im Nachrichtenaustausch von einem fachlich abgelehnten Ladeprofil?

## Kritische Betrachtung
Die Nachrichtenhülle erklärt weder die Regelstrategie noch das Verhalten eines bestimmten Geräts.

## Eigene Gedanken

## Literaturangabe
Open Charge Alliance (2015). *Open Charge Point Protocol JSON 1.6, OCPP-J 1.6 Specification*. Version 1.6 FINAL, 08.10.2015. Open Charge Alliance.

KI-gestützte Auswertung der genannten Stellen
