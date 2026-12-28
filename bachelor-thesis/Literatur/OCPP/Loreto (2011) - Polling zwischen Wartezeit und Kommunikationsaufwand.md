---
Originaltitel: "Known Issues and Best Practices for the Use of Long Polling and Streaming in Bidirectional HTTP"
Autoren: ["S. Loreto", "P. Saint-Andre", "S. Salsano", "G. Wilkins"]
Jahr: 2011
Quellentyp: "RFC"
Hauptthema: "OCPP"
WeitereThemen: ["HTTP", "WebSocket"]
Sprache: "Englisch"
Recherche: "Passagen ausgewertet"
Lesestand: false
Verwendung: "Geplant: Polling-Vergleich"
Favorit: false
DOI: "10.17487/RFC6202"
QuellenID: "RFC6202"
Zugang: "RFC-Volltext"
Abrufdatum: "2026-12-27"
---
# Polling zwischen Wartezeit und Kommunikationsaufwand
[[OCPP - Literaturübersicht|OCPP]] · [RFC-Volltext](../../../Quellenarchiv/Bachelorarbeit/OCPP/Known%20Issues%20and%20Best%20Practices%20for%20the%20Use%20of%20Long%20Polling%20and%20Streaming%20in%20Bidirectional%20HTTP.txt) · [Online](https://doi.org/10.17487/RFC6202)

## Leitfrage
Wie wirkt sich das Polling-Intervall auf die Aktualität einer Stromvorgabe und den Aufwand für den Server aus?

## Zusammenfassung und Belege
**RFC6202-A · S. 4, Abschn. 2.1, Definition.** Als Vergleich zum Long Polling beschreibt der RFC regelmäßige Einzelabfragen (Short Polling). Auch wenn kein neuer Wert vorliegt, erfolgen weitere Anfragen. Je kürzer die tolerierbare Wartezeit, desto häufiger muss der Client abfragen. Die zusätzliche Last betrifft Server und Netzwerk.[7]

> “The polling frequency depends on the latency that the client can tolerate in retrieving updated information from the server.”

Loreto et al. (2011, S. 4). Seitenmarke im Originaltext.[7]

## Bezug und Grenzen
[[Open Charge Point Protocol]] · [[Fette (2011) - WebSocket und bidirektionale Kommunikation|WebSocket]]

Der RFC erläutert den Mechanismus, misst aber weder die Serverlast unseres Prototyps noch die Reaktionszeit einer Ladestation. Periodisches Polling nicht mit HTTP allgemein gleichsetzen.

## Eigene Gedanken

## Literaturangabe
Loreto, S., Saint-Andre, P., Salsano, S. & Wilkins, G. (2011). *Known Issues and Best Practices for the Use of Long Polling and Streaming in Bidirectional HTTP*. RFC 6202, Informational. https://doi.org/10.17487/RFC6202

## Sources

[7] https://www.rfc-editor.org/rfc/rfc6202.txt
