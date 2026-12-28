---
Originaltitel: "Central System"
Autoren: ["The Mobility House"]
Version: "ocpp 2.0.0"
Abrufdatum: "2026-12-26"
Quellentyp: "Technische Dokumentation"
Hauptthema: "Programmiersprachen und Bibliotheken"
WeitereThemen: ["OCPP"]
Sprache: "Englisch"
Recherche: "Passagen ausgewertet"
Lesestand: false
Verwendung: 
Favorit: true
QuellenID: "DOC-ocpp"
---
# ocpp – Nachrichten im zentralen System verarbeiten
[[Programmiersprachen und Bibliotheken - Literaturübersicht|Lesepfad]] · [Original](https://raw.githubusercontent.com/mobilityhouse/ocpp/2.0.0/docs/source/central_system.rst) · [ocpp lokal](../../../Quellenarchiv/Bachelorarbeit/Programmiersprachen%20und%20Bibliotheken/ocpp%202.0.0%20-%20Central%20System.txt)

## Leitfrage
Wie findet eine eingehende BootNotification die passende Funktion?

## Inhaltliche Zusammenfassung
Im Beispiel der Projektdokumentation erbt eine eigene Klasse von `ocpp.v16.ChargePoint`. Die Basisklasse ordnet eingehende Nachrichten den zuständigen Funktionen zu. Der Dekorator `@on()` kennzeichnet im Beispiel die Funktion für `BootNotification`.[5]

**Fundstelle:** Abschnitt „OCPP compliant handler“ · Suchanker: „routing of messages“.

## Bezug zum Prototyp
In `Python_OCPP_Test/OCPP.py` heißt die abgeleitete Klasse `WattpilotChargePoint`. Der Import `ocpp.v16` und `@on(Action.boot_notification)` zeigen die verwendete Protokollfamilie. Die Angabe `ocpp==2.0.0` in `requirements.txt` bezeichnet dagegen die Version des Python-Pakets.

[[OCPP-Server]] · [[Wahl der OCPP-Version]] · [[Open Charge Alliance (2017) - OCPP 1.6 – Rollen, Ladeprofile und Messwerte|OCPP 1.6 – Spezifikation]]

## Kritische Betrachtung
Das Beispiel erläutert die Bibliothek. Für die vorgeschriebenen Nachrichtenfelder ist die OCPP-Spezifikation maßgeblich.

## Eigene Gedanken

## Literaturangabe
The Mobility House (o. J.). *Central System*. ocpp 2.0.0. Abruf: 26.12.2026.

## Sources

[5] https://raw.githubusercontent.com/mobilityhouse/ocpp/2.0.0/docs/source/central_system.rst
