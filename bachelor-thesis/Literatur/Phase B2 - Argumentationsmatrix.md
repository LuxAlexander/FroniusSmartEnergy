# Argumentationsmatrix · Bachelorarbeit
[[Bachelor Thesis]] · [[Phase B - Belege und Lesereihenfolge]]
[Quellenstatus](../../Quellenarchiv/Bachelorarbeit/2026-12-20-B2/Quellen.csv) · [Methodenvergleich](../../Quellenarchiv/Bachelorarbeit/2026-12-20-B2/Methoden.csv)
**Leitfrage:** Wie weit lässt sich ein Ladekommando vom Regler bis zum Fahrzeug nachweisen? Für den Schreibstart zuerst 2.2, 2.4 und den Messplan lesen. Die Prüfaufträge sind Vorschläge, keine Ergebnisse.

## 2.1 · Lademanagement
Eigenverbrauch und Autarkie haben verschiedene Nenner.

**Eigenleistung:** Gleiche PV-, Last- und Abfahrtsprofile für ungesteuertes Laden und PV-Regelung. Netzbezug, Eigenverbrauch und fehlende Energie gemeinsam berichten.

- [[M01 - A126 - Lademanagement|M01 · A126]] (S. 9, PDF-Blatt 9) – Abb. 9 vergleicht den Haushaltsbezug einschließlich EV für drei Ladepläne. **Grenze:** Kein isolierter Ladestrom. Bei uns Grundlast und EV getrennt ausweisen.
- [[A068 - Beide Kennzahlen separat ausweisen|A068]] (S. 2, PDF-Blatt 2) – Eigenverbrauchsquote bezieht den lokal genutzten PV-Strom auf die Erzeugung, Autarkiegrad auf den Verbrauch. **Grenze:** Bilanzgrenzen und Zeitraum angleichen. Nicht aus dem einen Anteil auf den anderen schließen.
- [[B004 - Zeitsteuerung und Rückkopplung anhand von Messwerten vergleichen|B004]] (S. 1, PDF-Blatt 1) – Im Projekt Flexpower wurden zeitabhängige Profile an 432 öffentlichen Ladestationen in Amsterdam eingesetzt. **Grenze:** Feldversuch mit Zeitprofilen, nicht gleichbedeutend mit PV-Überschussregelung.
- [[B005 - Untersuchungsumfang und Stichprobeneinheit benennen|B005]] (S. 3, PDF-Blatt 3) – Für diesen Pilotversuch wurden 39 Stationen für flexible Ladeprofile vorbereitet. **Grenze:** Nicht mit der größeren Demonstration B004 zusammenzählen.

## 2.2 · OCPP
Bestätigung, Angebot und Bezug getrennt definieren.

**Eigenleistung:** Profil senden, Status und beide Stromarten mit Einheit, Phase und Zeitstempel erfassen.

- [[M02 - O16 - OCPP|M02 · O16]] (S. 70, PDF-Blatt 75) – § 6.44: Die Antwort beschreibt die Verarbeitung, nicht die genaue Einhaltung des Plans. **Grenze:** Keinen physischen Erfolg aus Accepted ableiten.
- [[M03 - O16 - OCPP|M03 · O16]] (S. 86, PDF-Blatt 91) – Current.Import bezeichnet den momentanen Strom zum Fahrzeug, Current.Offered den maximal angebotenen Strom. **Grenze:** Verfügbarkeit und Phasenbezug der Messwerte am Gerät prüfen.
- [[M04 - O16 - OCPP|M04 · O16]] (S. 102, PDF-Blatt 107) – MeterValueSampleInterval gibt das Abtastintervall in Sekunden an. Null unterdrückt periodische Stichproben. **Grenze:** Abtastung und Übertragungsverzögerung nicht als Stellzeit interpretieren.
- [[A011 - Welche Teile der Kommunikation bildet unser Simulator nach|A011]] (S. 144, PDF-Blatt 10) – Die Autoren untersuchen OCPP 1.6 und vergleichen SOAP mit JSON für ihre Simulation. **Grenze:** Simulationsentwurf, keine Messung an einem Wattpilot.
- [[A074 - Feldkontext für OCPP 1.6|A074]] (S. 2, PDF-Blatt 2) – Die beschriebene niederländische Infrastruktur umfasst Datenzugang zu über 1000 öffentlichen Ladegeräten mit OCPP 1.6. **Grenze:** Datenzugang ist nicht die Stichprobengröße des Versuchs. Keine Aussage über unser Gerät.
- [[A153 - Konfiguriertes und beobachtetes Messintervall vergleichen|A153]] (S. 2519, PDF-Blatt 6) – Die Studie beschreibt Messintervalle und die Auswahl der zu meldenden Messwerte über ChangeConfiguration. **Grenze:** Für normative Anforderungen die OCPP-Spezifikation verwenden.

## 2.3 · OpenEMS
Edge kann Geräte lokal anbinden; die Aufgabenverteilung hängt vom System ab.

**Eigenleistung:** Nativen OCPP-Server nicht mit der eigenen Python-Brücke gleichsetzen. Steuerpfad je Modus zeichnen.

- [[M05 - A167 - OpenEMS|M05 · A167]] (S. 19, PDF-Blatt 19) – § 11.1: Im industriellen Anwendungsfall bindet OpenEMS Edge Messnetze an. Verbrauchsdaten stammen von zwei Fertigungsbetrieben. **Grenze:** Keine EV-Interoperabilitätsprüfung. Zweispaltige Seite im Original lesen.
- [[A045 - Wo wird bei uns entschieden und wo ein Profil versandt|A045]] (S. 22, PDF-Blatt 22) – Im Prüfstand ist das Backend an Sollwertberechnung und Kommunikation beteiligt. Edge steuert die dezentralen Ressourcen vor Ort. **Grenze:** Versuchsarchitektur, keine universelle Aufgabenteilung oder OCPP-Implementierung.
- [[A168 - Geräteanbindung von konkretem Protokoll und Gerätetest trennen|A168]] (S. 21, PDF-Blatt 21) – Die beschriebene Architektur setzt OpenEMS Edge für lokale Geräteanbindung, Telemetrie und Steuerlogik ein. EV-Lader werden als Beispiel genannt. **Grenze:** Weder OCPP 1.6 noch eine getestete Wattpilot-Verbindung folgt daraus.
- [[B001 - Simulation der Geräte gegenüber Ausführung der EMS-Software abgrenzen|B001]] (S. 37, PDF-Blatt 7) – Für die OpenEMS-Demonstration wurden PV-Erzeugung, Verbrauch und Batteriespeicher simuliert. **Grenze:** Keine reale Wallbox und keine Messung der OCPP-Regellatenz aus dieser Passage ableiten.

## 2.4 · Wattpilot Flex
Herstellerangaben beschreiben die Konfiguration, nicht den Testerfolg.

**Eigenleistung:** Gerätevariante, Firmware, Verbindungszustand und tatsächlich gemeldete Messgrößen belegen.

- [[M06 - F01 - Wattpilot Flex|M06 · F01]] (S. 72, PDF-Blatt 72) – Die Anleitung beschreibt lokale OCPP-Einrichtung und unterscheidet verbunden von verbunden und akzeptiert. **Grenze:** Die Annahme der Verbindung ist keine Bestätigung eines Ladeprofils.
- [[M07 - F01 - Wattpilot Flex|M07 · F01]] (S. 82, PDF-Blatt 82) – Die technischen Daten zum Flex Home 11 C6 nennen OCPP 1.6J (Modellüberschrift S. 81). **Grenze:** Typenschild und Firmware des Prüfgeräts abgleichen. Keine pauschale Funktionszusage.

## 2.5 · Docker
Build-Anweisungen allein fixieren den Zustand externer Abhängigkeiten nicht.

**Eigenleistung:** Image-Digests, Abhängigkeiten, Compose-Version und Konfiguration ohne Geheimnisse protokollieren.

- [[M08 - A136 - Docker|M08 · A136]] (S. 132, PDF-Blatt 8) – Im SKA-Prototyp werden Werkzeuge und Umgebung für die Rekonstruktion des Builds erfasst. **Grenze:** Kleine Datenbasis laut S. 134. Kein Nachweis identischer Builds und kein Leistungsvergleich.
- [[M09 - A129 - Docker|M09 · A129]] (nur PDF-Blatt 4) – Boettiger stellt die skriptbasierte Build-Beschreibung einer interaktiven Installation gegenüber. **Grenze:** Konzeptbeitrag, kein Experiment. Nur PDF-Blatt der arXiv-Fassung; ACM-Seite vor Zitat prüfen.

## 3 · Methodik und Oberfläche
Simulierte Geräte, reale Software und physische Lasten getrennt ausweisen.

**Eigenleistung:** Tests mit Sollzustand und Gegenprobe definieren. Oberfläche bei veralteten Messwerten, Ladepause und Verbindungsabbruch prüfen.

- [[M10 - B006 - Methodik und Oberfläche|M10 · B006]] (S. 4036, PDF-Blatt 12) – Die beschleunigte Python-Simulation nutzt Java-Regler und Speichermodelle unverändert; der Simulationszyklus beträgt eine Sekunde. **Grenze:** Simulationszeit ist keine gemessene reale Reaktionszeit. Keine Aussage über unseren Python-Server.
- [[M11 - A024 - Methodik und Oberfläche|M11 · A024]] (S. 25, PDF-Blatt 12) – Abschnitt VIII trennt OCPP-Software und physikalisches Modell bei der Transformation einer IEC-61850-Konfiguration. **Grenze:** Eine funktionierende Nachrichtensequenz validiert kein elektrisches Modell.
- [[M12 - B007 - Methodik und Oberfläche|M12 · B007]] (S. 13, PDF-Blatt 13) – PSHIL-1 untersucht Wirk- und Blindleistungsverläufe über 24 Stunden für eine emulierte Industrielast. **Grenze:** Übertragbar ist die Definition des Lastfalls, nicht das Lastprofil selbst.
- [[A123 - Nutzerannahmen begründen, Bedienaufgaben separat testen|A123]] (S. 1, PDF-Blatt 1) – Die systematische Übersicht untersucht die Berücksichtigung von Nutzenden in 183 Zeitschriftenbeiträgen zum intelligenten Laden. **Grenze:** Keine Usability-Prüfung unserer Oberfläche.
- [[B006 - Versionsstand und unveränderte Komponenten dokumentieren|B006]] (S. 4036, PDF-Blatt 12) – Die Autoren verwenden OpenEMS 2023.6.0 als Grundlage für ihre Speicherregelung (§ 4.1). **Grenze:** Andere Softwareversion und Speicher statt Wallbox als Regelobjekt.

## 4 · Werkzeuge
Für verwendete Versionen zählt der getestete Stand, nicht eine fremde Fallstudie.

**Eigenleistung:** Abhängigkeitsliste, Commit und Image-IDs sichern. Compose-Dokumentation erklärt service_healthy, belegt aber nicht dessen Einsatz.

- [Docker Compose: Startreihenfolge](../../Quellenarchiv/Bachelorarbeit/2026-12-20-A/Docker/Compose.txt) · Abschnitt `service_healthy`. Das Warten auf konfigurierte Healthchecks ersetzt keinen fachlichen Kommunikationstest.

## 5 · Umsetzung
Den Weg vom Regler über die Profilnachricht bis zur Messung am eigenen Code nachweisen.

**Eigenleistung:** Zuständigkeiten je Modus, Protokollmitschnitt und Fehlerpfad dokumentieren.

- [[M13 - A010 - Umsetzung|M13 · A010]] (S. 22, PDF-Blatt 22) – Ein ESP32 übernimmt über Micro-OCPP die Kommunikation mit einem Server. **Grenze:** Andere Plattform; kein Beleg für die eigene OpenEMS-Brücke.
- [[A164 - Sendezeit, Antwort und ersten passenden Messwert getrennt protokollieren|A164]] (S. 11, PDF-Blatt 11) – Im Flottenmanagement wird die Leistungszuweisung über eine Aktualisierung des Ladeprofils übermittelt. **Grenze:** Keine Latenzzahl aus dieser Passage ableiten. Die Nachricht belegt keine physische Leistungsänderung.

## 6 · Evaluation
Signalweg, Rückmeldung und physikalische Wirkung erfordern verschiedene Messgrößen.

**Eigenleistung:** Messplan unten; mit und ohne Hardware separat auswerten. Keine Zahlen aus fremden Prüfständen als eigene Zielwerte übernehmen.

- [[M14 - B003 - Evaluation|M14 · B003]] (S. 19, PDF-Blatt 7) – Der Prüfstand trennt Sollwert und Rückmessung. Eine reale Ladestation kommuniziert mit einem Echtzeitsimulator; ein Emulator ersetzt das Fahrzeug. **Grenze:** Modbus TCP/IP statt OCPP. Nur die Prüfmethode übertragen, keine Zeitwerte.
- [[M15 - A157 - Evaluation|M15 · A157]] (S. 10, PDF-Blatt 10) – Der Generator unterschätzt die Energie im Validierungsbeispiel um 19,2 %, obwohl die Sitzungszahlen vergleichsweise ähnlich sind. **Grenze:** Abweichung gilt für diesen Datensatz, nicht als Fehlerschranke für unsere Simulation.
- [[A076 - Für jedes Szenario reale, simulierte und gemessene Größen ausweisen|A076]] (S. 6626, PDF-Blatt 5) – Ein simuliertes Verteilnetz liefert Spannungsreferenzen. Ein Netzsimulator versorgt reale Lasten einschließlich eines Nissan Leaf. **Grenze:** Physischer Leistungsfluss im Prüfstand unterscheidet sich von reiner Softwaresimulation.

## Messplan für Kapitel 6

**Arbeitsdefinition, keine Messresultate.** In `Python_OCPP_Test/OCPP.py:232–258` misst `rtt_ms` die Laufzeit des Aufrufs bis zur Antwort oder Ausnahme. Nur erfolgreiche Antworten als solche auswerten. `Accepted` eröffnet die Beobachtung; es ist keine Lastmessung (M02).

| Größe | Was beobachtet wird | Auswertung |
|---|---|---|
| Antwortzeit | Senden bis zum Abschluss des Aufrufs | Accepted, Ablehnung, Ausnahme und Timeout getrennt zählen. |
| Angebotsrückmeldung | `applied_ms`: ab Sendebeginn bis zur Verarbeitung eines passenden `Current.Offered` nach Accepted | Gleicher Ladepunkt, ±0,1 A, bei Vorgabe unter 6 A erwartet der Code 0 A (`OCPP.py:753–780`). Weder Strombezug noch garantierter Zeitpunkt einer Änderung. |
| Physische Reaktion | `Current.Import` oder unabhängiges Messgerät, sofern verfügbar | Je Phase, Einheit und Zeitbasis prüfen. Bei gleicher Ausgangslage keine Änderung unterstellen. Ein Limit ist keine Mindestabnahme. |

**Versuchsfolge:** Ausgangsstrom und Angebot erfassen → eindeutig geändertes Limit senden → Antwort zuordnen → Angebot und Bezug getrennt beobachten → Freigabe und Wiederanlauf separat prüfen. Unverändertes Limit als Gegenprobe. Abtastintervall und Beobachtungsfenster vorab festlegen. Pro Durchlauf nur eine offene Vorgabe: der Server hat einen einzelnen ausstehenden Messdatensatz. Fehlende Rückmeldung als unbeobachtet, nicht als 0 ms erfassen. Simulation und Hardware separat berichten; Fallzahl, Ausfälle, Median und Streuung angeben.

## Schreibgrenzen

A136: Verlagsfassung 12(2), S. 125–135; Heftjahr 2017, Veröffentlichung 02.04.2018. Die ältere Oxford-Kopie nennt einen abweichenden DOI. B003: ausschließlich IEEE-Verlagsfassung für die Seitenangaben dieser Matrix. A129: lokaler Preprint, keine Übernahme der Seitenzahlen aus dem Verlagsdatensatz. Herstellerangaben sind keine Messungen. Auszüge sind Suchhilfen mit vereinheitlichten Leerzeichen, keine fertigen Zitate.
