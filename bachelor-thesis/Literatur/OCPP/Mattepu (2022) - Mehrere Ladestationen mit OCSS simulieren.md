---
Originaltitel: "OCSS: An application to simulate multiple charging stations which uses an Open charge point protocol for communication"
Autoren: ["Sandeep Yadav Mattepu", "Marc Richter", "Stephan Balischewski"]
Jahr: 2022
Quellentyp: "Konferenzbeitrag"
Hauptthema: "OCPP"
WeitereThemen: ["Simulation und Testverfahren"]
Sprache: "Englisch"
Recherche: "Passagen ausgewertet"
Lesestand: false
Verwendung: 
Favorit: true
DOI: "10.1109/PEDG54999.2022.9923317"
QuellenID: "OCSS"
---
# Mehrere Ladestationen mit OCSS simulieren
[[OCPP - Literaturübersicht|OCPP]] · [Originaldokument](../../../Quellenarchiv/Bachelorarbeit/OCPP/OCSS%20An%20application%20to%20simulate%20multiple%20charging%20stations%20which%20uses%20an%20Open%20charge%20point%20protocol%20for%20communication.pdf) · [DOI](https://doi.org/10.1109/PEDG54999.2022.9923317)

## Kurzbeschreibung und Relevanz
Hilft, den Umfang eines Simulationstests präzise zu beschreiben.

## Inhaltliche Zusammenfassung
OCSS bildet mehrere Ladestationen parallel nach. Die Autoren koppeln sie an ein zentrales Managementsystem und zeigen die Überwachung einer virtuellen Station. Das Beispiel verdeutlicht, dass die Serverseite mit simulierten Kommunikationspartnern betrieben werden kann. Für einen Mehrstationentest wäre insbesondere die Zuordnung von Zuständen zu den einzelnen Verbindungen zu prüfen.

## Zentrale Erkenntnis und Fundstelle
Mehrere virtuelle Stationen können gleichzeitig mit einem zentralen System kommunizieren.

S. 3 (PDF 3), Beschreibung zu Abb. 2.  
Suchanker im Original: „simulated multiple charging stations simultaneously“

## Verwendungsmöglichkeiten
[[OCPP-Server]] · [[Funktionaler Test des Lademanagements]]

**Leitfrage:** Welche Teile der Testkette bleiben beim Wechsel vom Simulator zur Wattpilot unverändert?

## Kritische Betrachtung
Ein angezeigter Stationsstatus belegt keine physische Stromänderung.

## Eigene Gedanken

## Literaturangabe
Sandeep Yadav Mattepu; Marc Richter; Stephan Balischewski (2022). *OCSS: An application to simulate multiple charging stations which uses an Open charge point protocol for communication*. 2022 IEEE 13th International Symposium on Power Electronics for Distributed Generation Systems (PEDG), S. 1–5. DOI: 10.1109/PEDG54999.2022.9923317.

KI-gestützte Auswertung der genannten Stellen
