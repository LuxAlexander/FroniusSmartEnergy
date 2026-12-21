# Suchprotokoll und FH-Leseliste

[[Lesepfad OCPP und OpenEMS]] · KI-Recherchenotiz · 15.12.2026

**Gezielte Suche, kein systematisches Review.** Ausgangspunkt: Forschungsfrage im Exposé, Unterfragen und Quellenbestand unter `Theorie/`. Suche im offenen Web, Prüfung über Verlagsseiten, TU Delft, Crossref, Open Charge Alliance und OpenEMS. Gemini Desktop lieferte öffentliche Titelvorschläge; keine Übernahme seiner Befunde als Beleg. Kein institutioneller Login. KI-Einsatz vor Abgabe entsprechend den Studiengangsvorgaben dokumentieren.

**Auswahlregel:** Eine Quelle muss eine konkrete Entscheidung zur Anbindung, Messung, Simulation oder Darstellung stützen. Titel und DOI gegen den Bestand prüfen. Normative Details in der Spezifikation, Komponenten in versionsbezogener Dokumentation und empirische Aussagen in Studien nachschlagen. Reine Produktwerbung, elektromagnetisches `openEMS` und allgemeine Netzoptimierung ohne übertragbaren Versuchsaufbau aussortieren.

| Suchbegriffe für die nächste Runde | Entscheidung |
|---|---|
| `OCPP 1.6 conformance testing central system negative test cases` | Priyasta: Testmethodik aufnehmen.[1] |
| `OpenEMS Edge EVCS OCPP Server` | Server und Regler als technische Quellen getrennt führen.[2][3] |
| `EV paused delayed charging ElaadNL` | Brinkel: reale Fahrzeugreaktion gegen simuliertes Verhalten abgrenzen.[6] |
| `EV smart charging hardware in the loop distribution grids` | Yu: Abstract für die Vorauswahl, Aufbau im Volltext prüfen.[9] |

## IEEE Xplore über die FH – noch nicht als Ergebnis zitieren

- [ ] **Ferretti et al. (2024), Reference Power Tracking for AC Charging of Electric Vehicles** – [DOI](https://doi.org/10.1109/ACCESS.2024.3501474).[12] Welche Referenzgröße wird vorgegeben, wo wird gemessen und wie wird Abweichung definiert? Nur übernehmen, wenn sich Leistungsnachführung und reine Strombegrenzung klar trennen lassen.
- [ ] **Heinekamp et al. (2026), Flexibility and Non-Proprietary Communication Architecture for Public Smart Charging of Electric Vehicles: From Theory to Real-World Application** – [DOI](https://doi.org/10.1109/OJIES.2026.3733264).[13] Welche Schnittstellen und realen Geräte sind tatsächlich Teil der Evaluation? Öffentliche Ladeinfrastruktur nicht ungeprüft auf eine einzelne Wallbox übertragen.

Bei beiden Titeln wurden nur die bibliografischen Angaben abgeglichen. Nächste Suche für die noch dünne OpenEMS-Evidenz: `"OpenEMS" AND (EVCS OR "charging station") AND (implementation OR evaluation)` in IEEE Xplore und Springer Nature Link. Für GUI-Aufgaben getrennt in der ACM Digital Library suchen: `EV charging interface usability feedback charging status`. Je Treffer Fundstelle, Aufbau, Grenze und passende Unterfrage erfassen.

## Sources

[1] https://iieta.org/download/file/fid/92760
[2] https://openems.github.io/openems.io/openems/latest/edge/core.d/io.openems.edge.evcs.ocpp.server.html
[3] https://openems.github.io/openems.io/openems/latest/edge/controller.d/io.openems.edge.controller.evcs.html
[6] https://www.nature.com/articles/s41467-024-48477-w
[9] https://research.tudelft.nl/en/publications/ev-smart-charging-in-distribution-grids-experimental-evaluation-u
[12] https://doi.org/10.1109/ACCESS.2024.3501474
[13] https://doi.org/10.1109/OJIES.2026.3733264
