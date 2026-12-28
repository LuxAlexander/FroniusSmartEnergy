---
Originaltitel: "Server (asyncio)"
Autoren: ["websockets"]
Version: "websockets 16.1.1"
Abrufdatum: "2026-12-26"
Quellentyp: "Technische Dokumentation"
Hauptthema: "Programmiersprachen und Bibliotheken"
WeitereThemen: ["OCPP"]
Sprache: "Englisch"
Recherche: "Passagen ausgewertet"
Lesestand: false
Verwendung: 
Favorit: true
QuellenID: "DOC-websockets"
---
# WebSocket-Verbindungen mit Python verwalten
[[Programmiersprachen und Bibliotheken - Literaturübersicht|Lesepfad]] · [Original](https://raw.githubusercontent.com/python-websockets/websockets/16.1.1/docs/reference/asyncio/server.rst) · [websockets lokal](../../../Quellenarchiv/Bachelorarbeit/Programmiersprachen%20und%20Bibliotheken/websockets%2016.1.1%20-%20Server.txt) · [serve lokal](../../../Quellenarchiv/Bachelorarbeit/Programmiersprachen%20und%20Bibliotheken/websockets%2016.1.1%20-%20serve.txt)

## Leitfrage
Welche Aufgaben übernimmt der WebSocket-Server, bevor der OCPP-Code eine Nachricht auswertet?

## Inhaltliche Zusammenfassung
Die API-Referenz nennt `serve` als Einstieg zum Erstellen eines Servers.[6] Die zugehörige Funktionsdokumentation beschreibt den Ablauf: Für eine neue Verbindung führt der Server den WebSocket-Handshake aus und übergibt die Verbindung an die zuständige Coroutine. Nach deren Ende schließt er die Verbindung.[9]

**Fundstelle:** „Creating a server“ und API-Dokumentation zu `serve` · Suchanker: „opening handshake“.

## Bezug zum Prototyp
`Python_OCPP_Test/OCPP.py` startet den Server mit `websockets.serve()` und gibt `ocpp1.6` als Subprotokoll an. Die fachliche Zuordnung einer Nachricht erfolgt anschließend in der OCPP-Bibliothek.

[[OCPP-Server]] · [[Open Charge Alliance (2015) - OCPP-J – Nachrichten über WebSocket|OCPP-J – Nachrichtenformat]]

## Kritische Betrachtung
Eine aufgebaute Verbindung sagt noch nichts darüber aus, ob die Ladestation registriert oder ein Ladeprofil angenommen wurde.

## Eigene Gedanken

## Literaturangabe
websockets (o. J.). *Server (asyncio)*. websockets 16.1.1. Abruf: 26.12.2026.

## Sources

[6] https://raw.githubusercontent.com/python-websockets/websockets/16.1.1/docs/reference/asyncio/server.rst
[9] https://raw.githubusercontent.com/python-websockets/websockets/16.1.1/src/websockets/asyncio/server.py
