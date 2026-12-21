# Brinkel 2024 - Ladepausen und verzögerter Start

[[Lesepfad OCPP und OpenEMS]] · KI-Recherchenotiz · 15.12.2026

**Kernquelle · Volltext, Ergebnisse zu Abb. 2.** N. Brinkel et al., *Enhancing smart charging in electric vehicles by addressing paused and delayed charging problems*, Nature Communications, 2024. [DOI](https://doi.org/10.1038/s41467-024-48477-w).[6]

Das ElaadNL-Testlabor untersuchte 52 Fahrzeugmodelle. Bei 20 Minuten Pause bestanden 86 % den Test zum Wiederanlaufen und 83 % den Test zum verzögerten Start. Bei sechs Stunden lagen die entsprechenden Anteile bei 71 % und 67 %.[6]

**Warum das für PV-Laden zählt:** Schon laufendes Laden zu unterbrechen und den allerersten Start zu verschieben sind verschiedene Testfälle. Bei einer Wolkenlücke kann der Regler die Freigabe zurückgeben, ohne dass das Fahrzeug erneut Strom aufnimmt. Deshalb Freigabe, gemessenen Strom und bis zur Abfahrt gelieferte Energie separat dokumentieren.

**Grenze:** Die Anteile betreffen getestete Modelle, nicht einzelne Ladevorgänge. Weder eine Fehlerwahrscheinlichkeit für den Wattpilot noch ein OCPP-Fehler lässt sich daraus ableiten. Im Simulator nur die modellierte Reaktion bewerten; eine reale Fahrzeugreaktion benötigt einen eigenen Versuch.

## Sources

[6] https://www.nature.com/articles/s41467-024-48477-w
