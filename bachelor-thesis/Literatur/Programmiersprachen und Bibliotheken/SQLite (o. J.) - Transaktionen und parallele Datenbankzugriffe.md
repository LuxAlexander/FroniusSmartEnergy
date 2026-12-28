---
Originaltitel: "Transaction"
Autoren: ["SQLite"]
Version: "SQLite · ergänzend Python 3.12 sqlite3"
Abrufdatum: "2026-12-26"
Quellentyp: "Technische Dokumentation"
Hauptthema: "Programmiersprachen und Bibliotheken"
WeitereThemen: ["Datenhaltung"]
Sprache: "Englisch"
Recherche: "Passagen ausgewertet"
Lesestand: false
Verwendung: 
Favorit: false
QuellenID: "DOC-SQLite"
---
# Transaktionen und parallele Datenbankzugriffe
[[Programmiersprachen und Bibliotheken - Literaturübersicht|Lesepfad]] · [Original](https://www.sqlite.org/lang_transaction.html) · [SQLite lokal](../../../Quellenarchiv/Bachelorarbeit/Programmiersprachen%20und%20Bibliotheken/SQLite%20-%20Transaction.txt) · [sqlite3 lokal](../../../Quellenarchiv/Bachelorarbeit/Programmiersprachen%20und%20Bibliotheken/Python%203.12%20-%20sqlite3.txt)

## Leitfrage
Was passiert, wenn während der Aufzeichnung einer Ladesitzung die Historie abgefragt wird?

## Inhaltliche Zusammenfassung
SQLite erlaubt mehrere gleichzeitige Lesetransaktionen über getrennte Verbindungen, aber jeweils nur eine Schreibtransaktion.[2] Davon zu unterscheiden ist die Python-Schnittstelle: `with connection:` kann eine offene Transaktion beim Verlassen des Blocks bestätigen oder bei einem Fehler zurückrollen. Der Kontextmanager schließt die Verbindung dabei nicht.[7]

**Fundstelle:** SQLite § 2.1 „Read transactions versus write transactions“ · Python: „How to use the connection context manager“.

## Bezug zum Prototyp
`Python_OCPP_Test/charging_sessions.py` öffnet die Datenbank mit `sqlite3.connect(path)`. Die Tabellen `charging_sessions` und `charging_samples` trennen Sitzungen von einzelnen Messpunkten. Für die Untersuchung der Schreibvorgänge sind die Blöcke mit `with self.db:` relevant.

[[Programmiersprache Python]] · [[OCPP-Server]]

## Kritische Betrachtung
Lokale Prüfung am 27.12.2026: Im isoliert gestarteten Image `python_ocpp_test-ocpp-server:latest` (Image-ID `6f2e4394fc3d`) lief Python 3.12.16 mit SQLite 3.46.1. `sqlite3.sqlite_version` und `SELECT sqlite_version()` lieferten denselben Wert. Aus der Version oder der allgemeinen Transaktionsregel folgt keine Aussage über die Verzögerung einer konkreten Abfrage.

## Eigene Gedanken

## Literaturangabe
SQLite (o. J.). *Transaction*. SQLite · ergänzend Python 3.12 sqlite3. Ergänzend: Python Software Foundation, *sqlite3 — DB-API 2.0 interface for SQLite databases*, Python 3.12.16. Abruf: 26.12.2026.

## Sources

[2] https://www.sqlite.org/lang_transaction.html
[7] https://docs.python.org/3.12/library/sqlite3.html
