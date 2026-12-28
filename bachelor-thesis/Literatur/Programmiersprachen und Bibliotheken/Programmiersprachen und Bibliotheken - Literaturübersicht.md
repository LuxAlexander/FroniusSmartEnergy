# Programmiersprachen und Bibliotheken · Literaturübersicht
[[Literaturübersicht]] · [[Programmiersprache Python|Kapitelentwurf]] · [[Python und Bibliotheken|Technologiereferenz]] · [Lokale Dokumentation](../../../Quellenarchiv/Bachelorarbeit/Programmiersprachen%20und%20Bibliotheken)

## Der Weg einer Nachricht
- [[websockets (o. J.) - WebSocket-Verbindungen mit Python verwalten|websockets]] – Wer nimmt die Verbindung der Wallbox entgegen?
- [[The Mobility House (o. J.) - ocpp – Nachrichten im zentralen System verarbeiten|ocpp]] – Wie wird eine Nachricht der richtigen Funktion zugeordnet?
- [[Python Software Foundation (o. J.) - Python – asynchrone Ein- und Ausgabe mit asyncio|Python und asyncio]] – Welche anderen Aufgaben können während der Wartezeit laufen?
- [[SQLite (o. J.) - Transaktionen und parallele Datenbankzugriffe|SQLite und sqlite3]] – Wie werden Sitzungen und Messpunkte gespeichert?

## Quellen
```base
filters:
  and:
    - 'file.inFolder("bachelor-thesis/Literatur/Programmiersprachen und Bibliotheken")'
    - 'file.ext == "md"'
    - 'note.QuellenID != null'
properties:
  file.name:
    displayName: Quelle
views:
  - type: table
    name: Quellen
    order:
      - file.name
      - Favorit
      - Recherche
      - Lesestand
      - Verwendung
    sort:
      - property: Favorit
        direction: DESC
      - property: file.name
        direction: ASC
```

**Versionsabgleich:** `Python_OCPP_Test/Dockerfile` verwendet `python:3.12-slim`. `requirements.txt` legt `ocpp==2.0.0` und `websockets==16.1.1` fest. Die SQLite-Version ist erst an der Laufzeitumgebung zu prüfen. Die Protokollversion ist separat in [[Wahl der OCPP-Version]] beschrieben.
