---
Originaltitel: Evaluation of Various Home Charging Systems for Electrical Protection and Data Communications
Autoren:
  - Prasetyo Aji
  - Dio R. Damara
  - Arief Kurniawan
  - Muhammad V. Nugroho
  - Prima T. Wijaya
  - Panca Kurniawan
  - Supriono A. Wibowo
  - Riza
  - Fajar Sastrowijoyo
Jahr: 2024
Quellentyp: Zeitschriftenartikel
Hauptthema: OCPP
WeitereThemen:
  - Ladeinfrastruktur
  - Simulation und Testverfahren
Sprache: Englisch
Recherche: Passagen ausgewertet
Lesestand: true
Verwendung:
Favorit: true
DOI: 10.5109/7236892
QuellenID: A153
---
# Heimladestationen – Messintervalle und Kommunikation
[[OCPP - Literaturübersicht|OCPP]] · [Originaldokument](../../../Quellenarchiv/Bachelorarbeit/OCPP/Evaluation%20of%20Various%20Home%20Charging%20Systems%20for%20Electrical%20Protection%20and%20Data%20Communications.pdf) · [DOI](https://doi.org/10.5109/7236892)

## Kurzbeschreibung und Relevanz
Zeigt, warum ein später Messwert nicht automatisch auf eine langsame Regelung schließen lässt.

## Inhaltliche Zusammenfassung
Die Autoren beschreiben, wie Messwerte in Intervallen erfasst und über `MeterValues` gemeldet werden. Sie ordnen die Einstellung der Intervalle und die Auswahl der zu meldenden Daten `ChangeConfiguration` zu. Für die Auswertung bietet es sich an, das konfigurierte Intervall neben den tatsächlich beobachteten Abständen auszuweisen.

## Zentrale Erkenntnis und Fundstelle
Die Messkonfiguration ist für die Interpretation von Zeitabständen entscheidend.

Abschnitt 2.2.2, S. 2519 (PDF 6).  
Suchanker im Original: „Meter values are set to data acquisition intervals“

## Verwendungsmöglichkeiten
[[Funktionaler Test des Lademanagements]] · [[OCPP-Server]]

**Leitfrage:** Welche Zeit verstreicht bis zur Profilantwort und welche bis zur nächsten Stichprobe?

## Kritische Betrachtung
Lokale FH-Kopie · nicht weitergeben. Gerätestudie, keine normative Festlegung. Das konkrete Intervall am Prüfgerät separat überprüfen.

## Eigene Gedanken

## Literaturangabe
Prasetyo Aji; Dio R. Damara; Arief Kurniawan; Muhammad V. Nugroho; Prima T. Wijaya; Panca Kurniawan; Supriono A. Wibowo; Riza; Fajar Sastrowijoyo (2024). *Evaluation of Various Home Charging Systems for Electrical Protection and Data Communications*. Evergreen 11 (3), S. 2515–2525. DOI: 10.5109/7236892.

KI-gestützte Auswertung der genannten Stellen · [[Belegstellen#A153|A153 - Konfiguriertes und beobachtetes Messintervall vergleichen]]
