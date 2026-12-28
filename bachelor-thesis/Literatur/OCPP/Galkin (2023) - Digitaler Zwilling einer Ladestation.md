---
Originaltitel: "Automatic Generation of Charging Point’s Digital Twin for Virtual Commissioning of Their Automation Systems"
Autoren: ["Nikolai Galkin", "Chen-Wei Yang", "Valeriy Vyatkin"]
Jahr: 2023
Quellentyp: "Zeitschriftenartikel"
Hauptthema: "OCPP"
WeitereThemen: ["Simulation und Testverfahren", "Modellierung"]
Sprache: "Englisch"
Recherche: "Passagen ausgewertet"
Lesestand: false
Verwendung: 
Favorit: false
DOI: "10.1109/ojies.2022.3230214"
QuellenID: "A024"
---
# Digitaler Zwilling einer Ladestation
[[OCPP - Literaturübersicht|OCPP]] · [Originaldokument](../../../Quellenarchiv/Bachelorarbeit/OCPP/Automatic%20Generation%20of%20Charging%20Point%E2%80%99s%20Digital%20Twin%20for%20Virtual%20Commissioning%20of%20Their%20Automation%20Systems.pdf) · [DOI](https://doi.org/10.1109/ojies.2022.3230214)

## Kurzbeschreibung und Relevanz
Zeigt, welche Ebenen ein digitaler Zwilling zusätzlich zur Nachrichtenverarbeitung abbilden kann.

## Inhaltliche Zusammenfassung
Die Arbeit beschreibt die Umwandlung einer IEC-61850-Konfiguration in OCPP-Anwendungen für Client und Server sowie ein physikalisches Modell in MATLAB/Simulink. Die Autoren implementieren die Transformationsregeln in C#. Für die eigene Abgrenzung ist entscheidend, ob nur der Nachrichtenaustausch oder auch das physikalische Verhalten modelliert wird.

## Zentrale Erkenntnis und Fundstelle
Kommunikationssoftware und physikalisches Modell lassen sich getrennt abbilden.

Abschnitt VIII, S. 25 (PDF 12).  
Suchanker im Original: „OCPP-based Python applications“

## Verwendungsmöglichkeiten
[[OCPP-Server]] · [[Funktionaler Test des Lademanagements]]

**Leitfrage:** Welche Messwerte werden im eigenen Simulator berechnet und welche lediglich vorgegeben?

## Kritische Betrachtung
Die Trennung der Ebenen ist übertragbar, nicht die Modellgüte. Zeitschriftenausgabe 2023, online seit 2022.

## Eigene Gedanken

## Literaturangabe
Nikolai Galkin; Chen-Wei Yang; Valeriy Vyatkin (2023). *Automatic Generation of Charging Point’s Digital Twin for Virtual Commissioning of Their Automation Systems*. IEEE Open Journal of the Industrial Electronics Society 4, S. 14–26. DOI: 10.1109/ojies.2022.3230214.

KI-gestützte Auswertung der genannten Stellen · [[Belegstellen#M11|M11 - A024 - Methodik und Oberfläche]]
