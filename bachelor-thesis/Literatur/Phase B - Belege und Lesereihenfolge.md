# Phase B – Belege und Lesereihenfolge
[[Bachelor Thesis]] · [[Phase A - Quellenarchiv 2026-12-20]]
[Lesematrix mit Metadatenkorrekturen](../../Quellenarchiv/Bachelorarbeit/2026-12-20-B/Lesematrix.csv)

## Schreibstart
1. **OCPP:** A011 → A153 → A164. Das Profil ist die Vorgabe. Ob und wann sich der Strom ändert, muss die eigene Messung zeigen.
2. **OpenEMS:** A045 und A168 erklären die Aufgabenverteilung. B001 und B006 helfen bei der Abgrenzung von Software und simulierten Geräten.
3. **Evaluation:** A076 für die Systemgrenze, A068 für die Energiebilanz, A123 für die Nutzerperspektive.

## Einzelbelege
Seitenangaben beziehen sich auf die abgelegte Fassung. Auszüge sind kurze Suchanker mit vereinheitlichten Leerzeichen. Vor Abgabe IEEE-Reihenfolge und vorgeschriebene Seitenangaben prüfen.
- [[A011 - Welche Teile der Kommunikation bildet unser Simulator nach|A011 · S. 144]] – Die Autoren untersuchen OCPP 1.6 und vergleichen SOAP mit JSON für ihre Simulation.
- [[A153 - Konfiguriertes und beobachtetes Messintervall vergleichen|A153 · S. 2519]] – Die Studie beschreibt Messintervalle und die Auswahl der zu meldenden Messwerte über ChangeConfiguration.
- [[A164 - Sendezeit, Antwort und ersten passenden Messwert getrennt protokollieren|A164 · S. 11]] – Im Flottenmanagement wird die Leistungszuweisung über eine Aktualisierung des Ladeprofils übermittelt.
- [[A074 - Feldkontext für OCPP 1.6|A074 · S. 2]] – Die beschriebene niederländische Infrastruktur umfasst Datenzugang zu über 1000 öffentlichen Ladegeräten mit OCPP 1.6.
- [[A045 - Wo wird bei uns entschieden und wo ein Profil versandt|A045 · S. 22]] – Im Prüfstand ist das Backend an Sollwertberechnung und Kommunikation beteiligt. Edge steuert die dezentralen Ressourcen vor Ort.
- [[A168 - Geräteanbindung von konkretem Protokoll und Gerätetest trennen|A168 · S. 21]] – Die beschriebene Architektur setzt OpenEMS Edge für lokale Geräteanbindung, Telemetrie und Steuerlogik ein. EV-Lader werden als Beispiel genannt.
- [[A076 - Für jedes Szenario reale, simulierte und gemessene Größen ausweisen|A076 · S. 6626]] – Ein simuliertes Verteilnetz liefert Spannungsreferenzen. Ein Netzsimulator versorgt reale Lasten einschließlich eines Nissan Leaf.
- [[A068 - Beide Kennzahlen separat ausweisen|A068 · S. 2]] – Eigenverbrauchsquote bezieht den lokal genutzten PV-Strom auf die Erzeugung, Autarkiegrad auf den Verbrauch.
- [[A123 - Nutzerannahmen begründen, Bedienaufgaben separat testen|A123 · S. 1]] – Die systematische Übersicht untersucht die Berücksichtigung von Nutzenden in 183 Zeitschriftenbeiträgen zum intelligenten Laden.
- [[B001 - Simulation der Geräte gegenüber Ausführung der EMS-Software abgrenzen|B001 · S. 37]] – Für die OpenEMS-Demonstration wurden PV-Erzeugung, Verbrauch und Batteriespeicher simuliert.
- [[B006 - Versionsstand und unveränderte Komponenten dokumentieren|B006 · S. 4036]] – Die Autoren verwenden OpenEMS 2023.6.0 als Grundlage für ihre Speicherregelung (§ 4.1).
- [[B004 - Zeitsteuerung und Rückkopplung anhand von Messwerten vergleichen|B004 · S. 1]] – Im Projekt Flexpower wurden zeitabhängige Profile an 432 öffentlichen Ladestationen in Amsterdam eingesetzt.
- [[B005 - Untersuchungsumfang und Stichprobeneinheit benennen|B005 · S. 3]] – Für diesen Pilotversuch wurden 39 Stationen für flexible Ladeprofile vorbereitet.

## Zusätzliche Volltexte
B001/B006: OpenEMS-Suche, B003–B005: zitieren A074, B007: Literaturverzeichnis A045. B003 ist eine akzeptierte Autorenfassung. B006 war bereits als Lesetipp bekannt. B002 wegen fehlender Crossref-Bestätigung zurückgestellt.
- [B001 · Integrating OpenEMS Edge into smart home energy systems](https://doi.org/10.25019/p7m8qk48) · [PDF](../../Quellenarchiv/Bachelorarbeit/2026-12-20-B/B001.pdf)
- [B003 · EV Smart Charging in Distribution Grids–Experimental Evaluation Using Hardware in the Loop Setup](https://doi.org/10.1109/ojies.2024.3352265) · [PDF](../../Quellenarchiv/Bachelorarbeit/2026-12-20-B/B003.pdf)
- [B004 · Flexible Charging of Electric Vehicles: Results of a Large-Scale Smart Charging Demonstration](https://doi.org/10.3390/wevj12020082) · [PDF](../../Quellenarchiv/Bachelorarbeit/2026-12-20-B/B004.pdf)
- [B005 · Impact of Smart Charging for Consumers in a Real World Pilot](https://doi.org/10.3390/wevj11010021) · [PDF](../../Quellenarchiv/Bachelorarbeit/2026-12-20-B/B005.pdf)
- [B006 · Power Management Approach of Hybrid Energy Storage System for Electric Vehicle Charging Stations](https://doi.org/10.3390/smartcities7060156) · [PDF](../../Quellenarchiv/Bachelorarbeit/2026-12-20-B/B006.pdf)
- [B007 · Power System Hardware in the Loop (PSHIL): A Holistic Testing Approach for Smart Grid Technologies](https://doi.org/10.3390/en13153858) · [PDF](../../Quellenarchiv/Bachelorarbeit/2026-12-20-B/B007.pdf)

## Einordnung
Leserang = Passung zur Forschungsfrage, kein Gütesiegel. Kern: unmittelbarer Bezug zu einer Fragestellung. Stütze: übertragbare Methode oder Vergleich. Ergänzung: Randthema oder begrenzte Übertragbarkeit. Keine pauschale Zitierfreigabe. Die übrigen Texte sind noch nicht vollständig methodisch bewertet.
Gezielte OpenAlex-Suche am 20.12.2026: Referenzen und zitierende Arbeiten von A045, A074 und A164 sowie zwei OpenEMS-Abfragen. Rohdaten und DOI-Abgleich im Archiv. Keine systematische Vollerhebung.