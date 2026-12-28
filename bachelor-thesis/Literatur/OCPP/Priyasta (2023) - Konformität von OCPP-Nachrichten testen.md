---
Originaltitel: "Ensuring Compliance and Reliability in EV Charging Station Management Systems: A Novel Testing Tool for OCPP 1.6 Messages Conformance"
Autoren: ["Dwidharma Priyasta", "Hadiyanto", "Reza Septiawan", "Fito Herminawan", "Himawan Bayu"]
Jahr: 2023
Quellentyp: "Zeitschriftenartikel"
Hauptthema: "OCPP"
WeitereThemen: ["Simulation und Testverfahren", "Server"]
Sprache: "Englisch"
Recherche: "Passagen ausgewertet"
Lesestand: false
Verwendung: 
Favorit: true
DOI: "10.18280/jesa.560116"
QuellenID: "Priyasta"
---
# Konformität von OCPP-Nachrichten testen
[[OCPP - Literaturübersicht|OCPP]] · [Originaldokument](../../../Quellenarchiv/Bachelorarbeit/OCPP/Ensuring%20Compliance%20and%20Reliability%20in%20EV%20Charging%20Station%20Management%20Systems%20A%20Novel%20Testing%20Tool%20for%20OCPP%201.6%20Messages%20Conformance.pdf) · [DOI](https://doi.org/10.18280/jesa.560116)

## Kurzbeschreibung und Relevanz
Liefert eine Vorlage für Negativtests des Servers.

## Inhaltliche Zusammenfassung
Die Autoren wenden ihr Testwerkzeug auf das zentrale System SteVe an und vergleichen dessen Reaktionen mit den Erwartungen der Testfälle. Für die untersuchte Konfiguration berichten sie 16 fehlgeschlagene Fälle unter 38 Tests. Die Fallzahl bezieht sich auf Testfälle, nicht auf 38 Ladestationen.

Für die eigene Prüfung kann jede Tabellenzeile eine Eingabe, die erwartete Antwort und die beobachtete Reaktion enthalten. Ein gültiger Normalfall dient als Vergleich zum gezielt veränderten Fall.

## Zentrale Erkenntnis und Fundstelle
Die Testergebnisse beziehen sich auf das untersuchte System SteVe.

Abschnitt 4, Tabelle 2 und Begleittext, S. 126 (PDF 6).  
Suchanker im Original: „16 out of 38“

## Verwendungsmöglichkeiten
[[OCPP-Server]] · [[Funktionaler Test des Lademanagements]]

**Leitfrage:** Welche Eingabe darf der Server ablehnen, ohne den laufenden Ladevorgang zu verlieren?

## Kritische Betrachtung
Keine Fehlerquote für OCPP insgesamt oder für den eigenen Python-Server.

## Eigene Gedanken

## Literaturangabe
Dwidharma Priyasta; Hadiyanto; Reza Septiawan; Fito Herminawan; Himawan Bayu (2023). *Ensuring Compliance and Reliability in EV Charging Station Management Systems: A Novel Testing Tool for OCPP 1.6 Messages Conformance*. Journal Européen des Systèmes Automatisés 56 (1), S. 121–129. DOI: 10.18280/jesa.560116.

KI-gestützte Auswertung der genannten Stellen · [[Studiennotizen#Priyasta 2023|Priyasta 2023 - OCPP-Nachrichten testen]]
