---
Originaltitel: "The WebSocket Protocol"
Autoren: ["I. Fette", "A. Melnikov"]
Jahr: 2011
Quellentyp: "Spezifikation"
Hauptthema: "OCPP"
WeitereThemen: ["HTTP", "WebSocket"]
Sprache: "Englisch"
Recherche: "Passagen ausgewertet"
Lesestand: false
Verwendung: "Geplant: HTTP-Polling und WebSocket vergleichen"
Favorit: true
DOI: "10.17487/RFC6455"
QuellenID: "RFC6455"
Abrufdatum: 2026-12-27
---
# WebSocket und bidirektionale Kommunikation
[[OCPP - Literaturübersicht|OCPP]] · [Lokaler Volltext](../../../Quellenarchiv/Bachelorarbeit/OCPP/The%20WebSocket%20Protocol.txt) · [RFC Editor](https://www.rfc-editor.org/rfc/rfc6455.txt) · [DOI](https://doi.org/10.17487/RFC6455)

## Leitfrage
Warum kann das zentrale System eine geänderte Stromvorgabe senden, ohne die nächste Abfrage der Station abzuwarten?

## Zusammenfassung und Belege
- **RFC6455-A · S. 4–5, Abschn. 1.1–1.2.** Nach dem Handshake können beide Seiten unabhängig voneinander Daten über dieselbe TCP-Verbindung senden. Suchanker: „independently from the other“.[2]
- **RFC6455-B · S. 11, Abschn. 1.7.** WebSocket ist ein eigenständiges Protokoll auf TCP-Basis. Beim beschriebenen Verbindungsaufbau wird der Handshake als HTTP-Upgrade interpretiert.[2]
- **RFC6455-C · S. 36–38, Abschn. 5.5–5.6.** Ping und Pong sind Kontrollframes. Anwendungsdaten werden mit Datenframes übertragen. Ein Pong belegt keine Änderung des Ladestroms.[2]

## Bezug zum Kapitel und Grenzen
Für [[Open Charge Point Protocol]] ist entscheidend, dass der Server eine neue Vorgabe über die bestehende Verbindung senden kann. WebSocket legt weder die OCPP-Nachrichten noch die Reaktionszeit der Ladestation fest. Messung, Regelentscheidung und physikalische Reaktion getrennt betrachten. Die Seitenangaben beziehen sich auf die Seitenmarken im offiziellen Text.

**Zum Vergleich:** [[Fielding (2022) - HTTP und das Anfrage-Antwort-Prinzip]] · [[Open Charge Alliance (2015) - OCPP-J – Nachrichten über WebSocket|OCPP-J 1.6, S. 9–10 und 15]]

## Eigene Gedanken

## Literaturangabe
Fette, I. & Melnikov, A. (2011). *The WebSocket Protocol*. RFC 6455. RFC Editor. https://doi.org/10.17487/RFC6455

## Sources

[2] https://www.rfc-editor.org/rfc/rfc6455.txt
