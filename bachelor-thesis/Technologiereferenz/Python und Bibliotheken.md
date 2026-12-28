# Python und Bibliotheken
[[Schreibplan Alex]] · [[Technologie- und Versionsübersicht]]

## Vom Messwert zur Entscheidung
`OCPP.py` verarbeitet Nachrichten der Ladestation. `regler.py` bezieht Daten von Edge und ermittelt je nach Betriebsart eine Vorgabe. `charging_sessions.py` speichert Ladevorgänge in SQLite. Den Weg einer einzelnen Nachricht anhand der tatsächlichen Funktionsaufrufe dokumentieren.

**Versionsfalle:** `ocpp==2.0.0` ist die Paketversion. Der Import `ocpp.v16` und das Subprotokoll `ocpp1.6` zeigen, welche Protokollfamilie der Server nutzt. Aus der Paketversion folgt keine Verwendung von OCPP 2.0.

[[Programmiersprache Python]] · [[OCPP-Server]] · [[Lademanagement und Regelung]]
