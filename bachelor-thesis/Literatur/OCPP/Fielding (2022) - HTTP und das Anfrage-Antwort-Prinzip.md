---
Originaltitel: "HTTP Semantics"
Autoren: ["R. Fielding", "M. Nottingham", "J. Reschke"]
Jahr: 2022
Quellentyp: "Spezifikation"
Hauptthema: "OCPP"
WeitereThemen: ["HTTP", "WebSocket"]
Sprache: "Englisch"
Recherche: "Passagen ausgewertet"
Lesestand: false
Verwendung: "Geplant: HTTP-Polling und WebSocket vergleichen"
Favorit: false
DOI: "10.17487/RFC9110"
QuellenID: "RFC9110"
Abrufdatum: 2026-12-27
---
# HTTP und das Anfrage-Antwort-Prinzip
[[OCPP - Literaturübersicht|OCPP]] · [Lokaler Volltext](../../../Quellenarchiv/Bachelorarbeit/OCPP/HTTP%20Semantics.pdf) · [RFC Editor](https://www.rfc-editor.org/rfc/rfc9110.pdf) · [DOI](https://doi.org/10.17487/RFC9110)

## Leitfrage
Wann erhält eine Ladestation beim periodischen HTTP-Polling eine geänderte Stromvorgabe?

## Zusammenfassung und Belege
**RFC9110-A · S. 19 (PDF-Blatt 19), Abschn. 3.3–3.4.** Der Client sendet Anfragen, der Server antwortet darauf. Die Bedeutung einer Anfrage lässt sich unabhängig von vorherigen Anfragen verstehen. Zustandslosigkeit bedeutet nicht, dass für jede Anfrage eine neue Verbindung nötig ist. Suchanker: „stateless request/response protocol“.[3]

## Bezug zum Kapitel und Grenzen
Im Vergleichsfall für [[Open Charge Point Protocol]] fragt die Station in festen Abständen nach dem aktuellen Sollwert. Entsteht eine neue Vorgabe direkt nach einer abgeschlossenen Abfrage, bleibt sie bis zur nächsten Abfrage unberücksichtigt. Das ist eine Folge des gewählten Polling-Verfahrens, keine allgemeine Eigenschaft jeder HTTP-Anwendung. Der RFC legt weder das Intervall noch eine Belastungsgrenze für den Server fest.

**Zum Vergleich:** [[Fette (2011) - WebSocket und bidirektionale Kommunikation]] · [[Open Charge Alliance (2015) - OCPP-J – Nachrichten über WebSocket|OCPP-J 1.6, S. 9–10 und 15]]

## Eigene Gedanken

## Literaturangabe
Fielding, R., Nottingham, M. & Reschke, J. (Hrsg.). (2022). *HTTP Semantics*. RFC 9110. RFC Editor. https://doi.org/10.17487/RFC9110

## Sources

[3] https://www.rfc-editor.org/rfc/rfc9110.pdf
