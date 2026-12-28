---
Originaltitel: "asyncio — Asynchronous I/O"
Autoren: ["Python Software Foundation"]
Version: "Python 3.12.16"
Abrufdatum: "2026-12-26"
Quellentyp: "Technische Dokumentation"
Hauptthema: "Programmiersprachen und Bibliotheken"
WeitereThemen: ["Python"]
Sprache: "Englisch"
Recherche: "Passagen ausgewertet"
Lesestand: false
Verwendung: 
Favorit: true
QuellenID: "DOC-Python"
---
# Python – asynchrone Ein- und Ausgabe mit asyncio
[[Programmiersprachen und Bibliotheken - Literaturübersicht|Lesepfad]] · [Original](https://docs.python.org/3.12/library/asyncio.html) · [Python lokal](../../../Quellenarchiv/Bachelorarbeit/Programmiersprachen%20und%20Bibliotheken/Python%203.12%20-%20asyncio.txt)

## Leitfrage
Wie kann der Server auf neue Messwerte warten und gleichzeitig weitere Verbindungen bedienen?

## Inhaltliche Zusammenfassung
Die Python-Dokumentation stellt `asyncio` als Bibliothek für nebenläufigen Code mit `async` und `await` vor.[1] Für das Lademanagement ist dabei die Wartezeit auf Daten interessant. Während eine Aufgabe auf eine Netzwerknachricht wartet, kann die Ereignisschleife andere ausführbare Aufgaben bearbeiten.[1]

**Fundstelle:** Einleitung und Liste der High-Level-APIs · Suchanker: „concurrent code“.

## Bezug zum Prototyp
`Python_OCPP_Test/OCPP.py` startet `main()` mit `asyncio.run()`. Im Regelbetrieb führt `asyncio.gather()` das Lesen von OpenEMS-Daten und die Regelschleife zusammen. An diesen beiden Aufgaben lässt sich die Wahl der Programmiersprache erklären.

[[Programmiersprache Python]] · [[OCPP-Server]]

## Kritische Betrachtung
Die Beschreibung der Nebenläufigkeit ist kein Nachweis einer garantierten Reaktionszeit. Dafür wären eigene Zeitmessungen nötig.

## Eigene Gedanken

## Literaturangabe
Python Software Foundation (o. J.). *asyncio — Asynchronous I/O*. Python 3.12.16. Abruf: 26.12.2026.

## Sources

[1] https://docs.python.org/3.12/library/asyncio.html
