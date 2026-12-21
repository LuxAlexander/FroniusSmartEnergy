# Fekih Hassen 2024 - OpenEMS und Python-Simulation

[[Lesepfad OCPP und OpenEMS]] · KI-Recherchenotiz · 15.12.2026

**Kernquelle für OpenEMS · Volltext, Abschnitte 4.1–4.2.** W. Fekih Hassen, L. Schoppik, S. Schiegg und A. Gerl, „Power Management Approach of Hybrid Energy Storage System for Electric Vehicle Charging Stations“, *Smart Cities*, Bd. 7, Nr. 6, S. 4025–4051, 2024. [DOI](https://doi.org/10.3390/smartcities7060156).[14]

**Was wurde tatsächlich umgesetzt?** Die Forschungsgruppe nutzte OpenEMS 2023.6.0 als Grundlage für eine hybride Speicherregelung an Ladestationen. Für beschleunigte Versuche mit festen Simulationsschritten von einer Sekunde entwickelte sie eine Python-Umgebung. Über `pyjnius` rief diese den vorhandenen Java-Code für Regler und Speichermodelle direkt auf.[14]

**Entscheidender Unterschied:** In der Studie führt Python den Java-Code der Regelung aus.[14] In unserem Aufbau simuliert `client.py` die Wallbox; `OCPP.py` verbindet sie über das go-e-HTTP-Format mit dem separat laufenden OpenEMS Edge (`Python_OCPP_Test/README.md:4–10`). Damit lassen sich im eigenen Aufbau zusätzlich Nachrichten und Zustandsübergänge zwischen Prozessen beobachten. Siehe [[OpenEMS - Nativer Server oder Python-Brücke]].

**Schreibfrage:** Welche Teile des späteren Systems bleiben im Test unverändert und welche werden ersetzt? Im Architekturdiagramm reale Software, simulierte Geräte und Kommunikationswege unterschiedlich kennzeichnen. Die simulierte Sekunde der Studie ist keine gemessene Antwortzeit. Die Publikation nicht als Nachweis für Wattpilot-Kompatibilität oder OCPP-Konformität verwenden.

## Sources

[14] https://www.mdpi.com/2624-6511/7/6/156
