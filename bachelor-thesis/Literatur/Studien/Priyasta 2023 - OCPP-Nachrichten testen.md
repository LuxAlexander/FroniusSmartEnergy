# Priyasta 2023 - OCPP-Nachrichten testen

[[Lesepfad OCPP und OpenEMS]] · KI-Recherchenotiz · 15.12.2026

**Kernquelle · Volltext, Abschnitt 4, Tabelle 2.** D. Priyasta et al., *Ensuring Compliance and Reliability in EV Charging Station Management Systems: A Novel Testing Tool for OCPP 1.6 Messages Conformance*, 2023. [DOI](https://doi.org/10.18280/jesa.560116).[1]

Die Studie prüft am zentralen System SteVe, wie es auf unterschiedlich belegte OCPP-1.6-Nachrichten reagiert. Bei `BootNotification` bestanden sowohl vollständige Nachrichten als auch solche mit ausschließlich den Pflichtfeldern. Bei unvollständigen Pflichtfeldern verfehlte das System die erwartete Reaktion. Insgesamt scheiterten 16 von 38 Testfällen.[1]

**Für die Methodik:** Warum ein erfolgreicher Verbindungsaufbau allein zu wenig aussagt, lässt sich an diesen drei Varianten derselben Nachricht zeigen. Für den eigenen Simulator vorab je Fall Eingabe, erwartete Antwort und erwarteten Zustand festlegen. Bei ungültigen Daten auch prüfen, ob der letzte gültige Zustand unverändert bleibt.

**Grenze:** Ein fehlgeschlagener Negativtest bedeutet, dass die erwartete Fehlerbehandlung ausblieb. Die Zahlen sind keine Ausfallrate von Ladevorgängen und kein Befund über OpenEMS. Ergänzen durch [[OCPP 1.6 - Vom Profil zum Messwert]].

## Sources

[1] https://iieta.org/download/file/fid/92760
