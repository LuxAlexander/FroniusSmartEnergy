# Studiennotizen
[[Rechercheverlauf]] · [[Literaturübersicht]]

## Brinkel 2024

**Brinkel 2024 - Ladepausen und verzögerter Start**

[[Lesepfad OCPP und OpenEMS]] · KI-Recherchenotiz · 15.12.2026

**Kernquelle · Volltext, Ergebnisse zu Abb. 2.** N. Brinkel et al., *Enhancing smart charging in electric vehicles by addressing paused and delayed charging problems*, Nature Communications, 2024. [DOI](https://doi.org/10.1038/s41467-024-48477-w).[6]

Das ElaadNL-Testlabor untersuchte 52 Fahrzeugmodelle. Bei 20 Minuten Pause bestanden 86 % den Test zum Wiederanlaufen und 83 % den Test zum verzögerten Start. Bei sechs Stunden lagen die entsprechenden Anteile bei 71 % und 67 %.[6]

**Warum das für PV-Laden zählt:** Schon laufendes Laden zu unterbrechen und den allerersten Start zu verschieben sind verschiedene Testfälle. Bei einer Wolkenlücke kann der Regler die Freigabe zurückgeben, ohne dass das Fahrzeug erneut Strom aufnimmt. Deshalb Freigabe, gemessenen Strom und bis zur Abfahrt gelieferte Energie separat dokumentieren.

**Grenze:** Die Anteile betreffen getestete Modelle, nicht einzelne Ladevorgänge. Weder eine Fehlerwahrscheinlichkeit für den Wattpilot noch ein OCPP-Fehler lässt sich daraus ableiten. Im Simulator nur die modellierte Reaktion bewerten; eine reale Fahrzeugreaktion benötigt einen eigenen Versuch.

### Sources

[6] https://www.nature.com/articles/s41467-024-48477-w


## Fekih Hassen 2024

**Fekih Hassen 2024 - OpenEMS und Python-Simulation**

[[Lesepfad OCPP und OpenEMS]] · KI-Recherchenotiz · 15.12.2026

**Kernquelle für OpenEMS · Volltext, Abschnitte 4.1–4.2.** W. Fekih Hassen, L. Schoppik, S. Schiegg und A. Gerl, „Power Management Approach of Hybrid Energy Storage System for Electric Vehicle Charging Stations“, *Smart Cities*, Bd. 7, Nr. 6, S. 4025–4051, 2024. [DOI](https://doi.org/10.3390/smartcities7060156).[14]

**Was wurde tatsächlich umgesetzt?** Die Forschungsgruppe nutzte OpenEMS 2023.6.0 als Grundlage für eine hybride Speicherregelung an Ladestationen. Für beschleunigte Versuche mit festen Simulationsschritten von einer Sekunde entwickelte sie eine Python-Umgebung. Über `pyjnius` rief diese den vorhandenen Java-Code für Regler und Speichermodelle direkt auf.[14]

**Entscheidender Unterschied:** In der Studie führt Python den Java-Code der Regelung aus.[14] In unserem Aufbau simuliert `client.py` die Wallbox; `OCPP.py` verbindet sie über das go-e-HTTP-Format mit dem separat laufenden OpenEMS Edge (`Python_OCPP_Test/README.md:4–10`). Damit lassen sich im eigenen Aufbau zusätzlich Nachrichten und Zustandsübergänge zwischen Prozessen beobachten. Siehe [[Technische Grundlagen#OpenEMS|OpenEMS - Nativer Server oder Python-Brücke]].

**Schreibfrage:** Welche Teile des späteren Systems bleiben im Test unverändert und welche werden ersetzt? Im Architekturdiagramm reale Software, simulierte Geräte und Kommunikationswege unterschiedlich kennzeichnen. Die simulierte Sekunde der Studie ist keine gemessene Antwortzeit. Die Publikation nicht als Nachweis für Wattpilot-Kompatibilität oder OCPP-Konformität verwenden.

### Sources

[14] https://www.mdpi.com/2624-6511/7/6/156


## Hsaini 2022

**Hsaini 2022 - Ladeplanung und OCPP**

[[Lesepfad OCPP und OpenEMS]] · KI-Recherchenotiz · 15.12.2026

**Bestand · Verlagsvolltext und Titelseite der lokalen PDF geprüft.** S. Hsaini, M. Ghogho und M. E. H. Charaf, *An OCPP-Based Approach for Electric Vehicle Charging Management*, Energies, Bd. 15, Nr. 18, Art. 6735, 2022. [DOI](https://doi.org/10.3390/en15186735).[5][11]

> [!warning] Literaturangabe korrigieren
> In `Theorie/Expose_light_BA1_2.docx`, Abschnitt „Theoretischer Hintergrund“, stehen Aksasse und Bensalah. Die Titelseite von `Theorie/OCPP_Quellen/energies-15-06735-with-cover.pdf` und Crossref nennen **Sara Hsaini, Mounir Ghogho und My El Hassan Charaf**.[11] Den Eintrag in der Literaturverwaltung prüfen; die Word-Datei wurde nicht geändert.

**Fundstelle:** Abstract und Abb. 10. Das System kombiniert Reservierungen, binäre ganzzahlige Ladeplanung und ein OCPP-Ausführungsmodul. Die Autor*innen untersuchen simulierte Nachfrageszenarien und stellen Verbrauch und Erzeugung gegenüber.[5]

**Für die Theorie:** Planung entscheidet, wann geladen werden soll. Die Kommunikation überträgt die Vorgabe. Ob tatsächlich Energie fließt, ist eine dritte Frage. Die Studie liefert einen Architekturvergleich, keinen Kompatibilitätsnachweis für die eigene Wallbox.

### Sources

[5] https://www.mdpi.com/1996-1073/15/18/6735
[11] https://api.crossref.org/works/10.3390/en15186735


## Priyasta 2023

**Priyasta 2023 - OCPP-Nachrichten testen**

[[Lesepfad OCPP und OpenEMS]] · KI-Recherchenotiz · 15.12.2026

**Kernquelle · Volltext, Abschnitt 4, Tabelle 2.** D. Priyasta et al., *Ensuring Compliance and Reliability in EV Charging Station Management Systems: A Novel Testing Tool for OCPP 1.6 Messages Conformance*, 2023. [DOI](https://doi.org/10.18280/jesa.560116).[1]

Die Studie prüft am zentralen System SteVe, wie es auf unterschiedlich belegte OCPP-1.6-Nachrichten reagiert. Bei `BootNotification` bestanden sowohl vollständige Nachrichten als auch solche mit ausschließlich den Pflichtfeldern. Bei unvollständigen Pflichtfeldern verfehlte das System die erwartete Reaktion. Insgesamt scheiterten 16 von 38 Testfällen.[1]

**Für die Methodik:** Warum ein erfolgreicher Verbindungsaufbau allein zu wenig aussagt, lässt sich an diesen drei Varianten derselben Nachricht zeigen. Für den eigenen Simulator vorab je Fall Eingabe, erwartete Antwort und erwarteten Zustand festlegen. Bei ungültigen Daten auch prüfen, ob der letzte gültige Zustand unverändert bleibt.

**Grenze:** Ein fehlgeschlagener Negativtest bedeutet, dass die erwartete Fehlerbehandlung ausblieb. Die Zahlen sind keine Ausfallrate von Ladevorgängen und kein Befund über OpenEMS. Ergänzen durch [[Technische Grundlagen#OCPP 1.6|OCPP 1.6 - Vom Profil zum Messwert]].

### Sources

[1] https://iieta.org/download/file/fid/92760


## Yu 2024

**Yu 2024 - Hardware im Regelkreis**

[[Lesepfad OCPP und OpenEMS]] · KI-Recherchenotiz · 15.12.2026

**Methodenquelle · nur Abstract und Metadaten geprüft.** Y. Yu et al., *EV Smart Charging in Distribution Grids – Experimental Evaluation Using Hardware in the Loop Setup*, IEEE Open Journal of the Industrial Electronics Society, S. 13–27, 2024. [DOI](https://doi.org/10.1109/OJIES.2024.3352265).[9]

Die Studie kombiniert einen Power-Hardware-in-the-Loop-Prüfstand mit Modellen realer Niederspannungsnetze. Unter acht Szenarien untersuchen vier unsichere Eingaben und zwei zusätzliche Netzrestriktionen.[9]

**Übertragbar:** Pro Versuch eine Tabelle führen: Welche Komponente ist real? Welche ist modelliert? Welche Eingabe wird variiert? Was wird gemessen? Zum Beispiel gleiche Ladeanforderung, einmal mit vollständigen und einmal mit verspäteten Messwerten.

**Vor Verwendung:** Im [Repositorium der TU Delft](https://repository.tudelft.nl/record/uuid:8ded61c8-bd00-49c9-ab6c-4dcb04206ae6) den Aufbau und die Messpunkte im Volltext nachsehen.[10] Bis dahin keine Aussage über OCPP-Version, Geräte, Latenzen oder die Überlegenheit eines Algorithmus übernehmen. Ein reiner Softwaretest ist kein Power-Hardware-in-the-Loop-Versuch.

### Sources

[9] https://research.tudelft.nl/en/publications/ev-smart-charging-in-distribution-grids-experimental-evaluation-u
[10] https://repository.tudelft.nl/record/uuid:8ded61c8-bd00-49c9-ab6c-4dcb04206ae6
