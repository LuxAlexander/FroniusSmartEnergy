# KI-Nutzungsprotokoll (Kapitel 8 – FH Salzburg ITS)

[[Bachelor Thesis]] · Vorlage gemäß `Theorie/Wissenschaftliches Arbeiten/REGELN_WISSENSCHAFTLICHES_SCHREIBEN.md` (Regeln K-01 bis K-05)

> **Wichtig:** Jede tatsächlich in die Arbeit übernommene Passage kennzeichnen, eingesetzte KI-Werkzeuge im Anhang aufführen und relevante Prompts/Chatverläufe für die Betreuung aufbewahren. Reine Rechtschreibkorrektoren ohne generative Funktion müssen laut Unterlage nicht zitiert werden.

## Eingesetzte Werkzeuge

| Datum | Werkzeug / Modell | Bereich / betroffenes Kapitel | Art der Unterstützung | Eigenprüfung / Nachweis |
|---|---|---|---|---|
| 15.12.2026 | KI-Recherche (siehe `Literatur/`) | Kap. 2 & 6 (Literatursuche) | Themenabgleich, Zusammenfassungsnotizen, Aufdecken des Hsaini-2022-Autorenfehlers | Original-PDFs & Crossref/Verlagsseiten gegenprüfen |
| 19.12.2026 | Antigravity Neon Low / Qwen4 (Trial 73189) | Literatur-Vorauswahl | Screening von 8 Crossref-Abstracts (`Bachelor-Thesis-Screening.md`) | Nur Abstracts geprüft; Volltextprüfung vor Zitat erforderlich |
| 20.12.2026 | Antigravity (Gemini) | `feature/docker-hardening`, Kap. 5.7, 6.2, Doku | Code-Review, `OCPP.py`/`regler.py`/`client.py`/`web/index.html` Härtung & Latenzmessung, Dockerfiles/Compose, 15 neue Tests, Mermaid-UML, Obsidian-Synchronisation | 32/32 Unit-Tests ausgeführt; `docker compose config` validiert; Live-Docker- & Hardware-Test stehen noch zur Eigenprüfung aus |
| *TT.MM.JJJJ* | *…* | *…* | *…* | *…* |

## Checkliste vor Abgabe (K-01–K-05)
- [ ] Umfang und betroffene Teile in Kapitel 8 („Verwendete KI“) transparent deklariert.
- [ ] Alle übernommenen Textpassagen gemäß ITS-Vorgabe (Anführungszeichen / Einrückung / Fußnote) gekennzeichnet bzw. eigenständig fachlich geprüft und neu formuliert.
- [ ] KI-generierte oder -unterstützte Abbildungen (`KI-Bild`) entsprechend markiert (selbst gerenderte Mermaid-Diagramme auf Basis des eigenen Codes sind keine KI-Bilder, sollten aber bei Bedarf im Tool-Nachweis erwähnt werden).
- [ ] Relevante Prompts / Chatverläufe außerhalb von `Theorie/` archiviert (falls von der Betreuung angefordert).
- [ ] Jede zitierte Quelle im Volltext gegen DOI, Autor*innen, Jahr, Version und Seitenzahl (Z-11) geprüft — keine KI-Vorschläge ungeprüft übernommen.
