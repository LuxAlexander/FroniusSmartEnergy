# Lesepfad OCPP und OpenEMS

[[Bachelor Thesis]] · KI-Recherchenotiz · 15.12.2026

**Einstieg für „Lademanagement für Elektrofahrzeuge mittels OCPP und OpenEMS“** · Grundlage: `Theorie/Expose_light_BA1_2.docx`, Forschungsfrage und Unterfragen. Die Notizen sind Lesehilfen, keine fertigen Textpassagen. Quellenzahlen sind interne Verweise, nicht die endgültige IEEE-Reihenfolge.

## Erste Schreibsitzung

1. [[Technische Grundlagen#OCPP 1.6|OCPP 1.6 - Vom Profil zum Messwert]] – Zeichne eine Sequenz mit drei getrennten Ereignissen: Vorgabe, Antwort, Messung. Welche davon darf die Oberfläche als „Laden aktiv“ anzeigen?
2. [[Technische Grundlagen#OpenEMS|OpenEMS - Nativer Server oder Python-Brücke]] – Zeichne daneben den tatsächlichen Datenweg. Beschreibe explizit, wer das Profil versendet und wer die Ladeentscheidung trifft.
3. [[Studiennotizen#Hsaini 2022|Hsaini 2022 - Ladeplanung und OCPP]] – Vergleiche die Aufgabenverteilung mit der Literatur. **Vor dem Zitieren den fehlerhaften Autoreneintrag im Exposé prüfen.**

4. [[Studiennotizen#Fekih Hassen 2024|Fekih Hassen 2024 - OpenEMS und Python-Simulation]] – Vergleiche, welche Software im Versuch unverändert läuft und welche Geräte simuliert werden. Abschnitt 4.2 eignet sich besonders für die Abgrenzung.

## Welche Evidenz braucht die Arbeit?

| Frage | Zuerst lesen | Eigenes Ergebnis, das noch fehlt |
|---|---|---|
| Erkennt der Server ungültige Nachrichten? | [[Studiennotizen#Priyasta 2023|Priyasta 2023 - OCPP-Nachrichten testen]] | Testmatrix mit erwarteten und beobachteten Antworten |
| Beginnt das Fahrzeug nach einer Pause wieder zu laden? | [[Studiennotizen#Brinkel 2024|Brinkel 2024 - Ladepausen und verzögerter Start]] | Freigabe und tatsächlichen Wiederanlauf getrennt messen |
| Welche Teile des Versuchs sind real? | [[Studiennotizen#Yu 2024|Yu 2024 - Hardware im Regelkreis]] | Systemgrenze je Szenario, reale und simulierte Größen markieren |

**Container und Bedienung anschließen:** Für die Bereitstellung einen sauberen Start und einen Neustart getrennt protokollieren. Für die GUI eine Aufgabe mit veralteten Messdaten formulieren und prüfen, ob Nutzende den Zustand richtig erkennen. Das sind Vorschläge, keine nachgewiesenen Eigenschaften.

[[Suchprotokoll und FH-Leseliste]] · nächste Volltexte und Auswahlkriterien


