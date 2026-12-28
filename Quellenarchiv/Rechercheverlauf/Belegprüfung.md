# Phase B – Belege und Lesereihenfolge
[Bachelor Thesis](../../bachelor-thesis/Bachelor%20Thesis.md) · [Phase A - Quellenarchiv 2026-12-20](../../bachelor-thesis/Rechercheverlauf/Quellenauswahl.md)
[Lesematrix mit Metadatenkorrekturen](Lesematrix.csv)

## Schreibstart
1. **OCPP:** A011 → A153 → A164. Das Profil ist die Vorgabe. Ob und wann sich der Strom ändert, muss die eigene Messung zeigen.
2. **OpenEMS:** A045 und A168 erklären die Aufgabenverteilung. B001 und B006 helfen bei der Abgrenzung von Software und simulierten Geräten.
3. **Evaluation:** A076 für die Systemgrenze, A068 für die Energiebilanz, A123 für die Nutzerperspektive.

## Einzelbelege
Seitenangaben beziehen sich auf die abgelegte Fassung. Auszüge sind kurze Suchanker mit vereinheitlichten Leerzeichen. Vor Abgabe IEEE-Reihenfolge und vorgeschriebene Seitenangaben prüfen.
- [A011 · S. 144](../../bachelor-thesis/Rechercheverlauf/Belegstellen.md) – Die Autoren untersuchen OCPP 1.6 und vergleichen SOAP mit JSON für ihre Simulation.
- [A153 · S. 2519](../../bachelor-thesis/Rechercheverlauf/Belegstellen.md) – Die Studie beschreibt Messintervalle und die Auswahl der zu meldenden Messwerte über ChangeConfiguration.
- [A164 · S. 11](../../bachelor-thesis/Rechercheverlauf/Belegstellen.md) – Im Flottenmanagement wird die Leistungszuweisung über eine Aktualisierung des Ladeprofils übermittelt.
- [A074 · S. 2](../../bachelor-thesis/Rechercheverlauf/Belegstellen.md) – Die beschriebene niederländische Infrastruktur umfasst Datenzugang zu über 1000 öffentlichen Ladegeräten mit OCPP 1.6.
- [A045 · S. 22](../../bachelor-thesis/Rechercheverlauf/Belegstellen.md) – Im Prüfstand ist das Backend an Sollwertberechnung und Kommunikation beteiligt. Edge steuert die dezentralen Ressourcen vor Ort.
- [A168 · S. 21](../../bachelor-thesis/Rechercheverlauf/Belegstellen.md) – Die beschriebene Architektur setzt OpenEMS Edge für lokale Geräteanbindung, Telemetrie und Steuerlogik ein. EV-Lader werden als Beispiel genannt.
- [A076 · S. 6626](../../bachelor-thesis/Rechercheverlauf/Belegstellen.md) – Ein simuliertes Verteilnetz liefert Spannungsreferenzen. Ein Netzsimulator versorgt reale Lasten einschließlich eines Nissan Leaf.
- [A068 · S. 2](../../bachelor-thesis/Rechercheverlauf/Belegstellen.md) – Eigenverbrauchsquote bezieht den lokal genutzten PV-Strom auf die Erzeugung, Autarkiegrad auf den Verbrauch.
- [A123 · S. 1](../../bachelor-thesis/Rechercheverlauf/Belegstellen.md) – Die systematische Übersicht untersucht die Berücksichtigung von Nutzenden in 183 Zeitschriftenbeiträgen zum intelligenten Laden.
- [B001 · S. 37](../../bachelor-thesis/Rechercheverlauf/Belegstellen.md) – Für die OpenEMS-Demonstration wurden PV-Erzeugung, Verbrauch und Batteriespeicher simuliert.
- [B006 · S. 4036](../../bachelor-thesis/Rechercheverlauf/Belegstellen.md) – Die Autoren verwenden OpenEMS 2023.6.0 als Grundlage für ihre Speicherregelung (§ 4.1).
- [B004 · S. 1](../../bachelor-thesis/Rechercheverlauf/Belegstellen.md) – Im Projekt Flexpower wurden zeitabhängige Profile an 432 öffentlichen Ladestationen in Amsterdam eingesetzt.
- [B005 · S. 3](../../bachelor-thesis/Rechercheverlauf/Belegstellen.md) – Für diesen Pilotversuch wurden 39 Stationen für flexible Ladeprofile vorbereitet.

## Zusätzliche Volltexte
B001/B006: OpenEMS-Suche, B003–B005: zitieren A074, B007: Literaturverzeichnis A045. B003 ist eine akzeptierte Autorenfassung. B006 war bereits als Lesetipp bekannt. B002 wegen fehlender Crossref-Bestätigung zurückgestellt.
- [B001 · Integrating OpenEMS Edge into smart home energy systems](https://doi.org/10.25019/p7m8qk48) · [PDF](../Bachelorarbeit/OpenEMS/Integrating%20OpenEMS%20Edge%20into%20smart%20home%20energy%20systems.pdf)
- [B003 · EV Smart Charging in Distribution Grids–Experimental Evaluation Using Hardware in the Loop Setup](https://doi.org/10.1109/ojies.2024.3352265) · [PDF](../Bachelorarbeit/Simulation%20und%20Testverfahren/Weitere%20Fassungen/B003.pdf)
- [B004 · Flexible Charging of Electric Vehicles: Results of a Large-Scale Smart Charging Demonstration](https://doi.org/10.3390/wevj12020082) · [PDF](../Bachelorarbeit/Lademanagement/Flexible%20Charging%20of%20Electric%20Vehicles%20Results%20of%20a%20Large-Scale%20Smart%20Charging%20Demonstration.pdf)
- [B005 · Impact of Smart Charging for Consumers in a Real World Pilot](https://doi.org/10.3390/wevj11010021) · [PDF](../Bachelorarbeit/Lademanagement/Impact%20of%20Smart%20Charging%20for%20Consumers%20in%20a%20Real%20World%20Pilot.pdf)
- [B006 · Power Management Approach of Hybrid Energy Storage System for Electric Vehicle Charging Stations](https://doi.org/10.3390/smartcities7060156) · [PDF](../Bachelorarbeit/OpenEMS/Power%20Management%20Approach%20of%20Hybrid%20Energy%20Storage%20System%20for%20Electric%20Vehicle%20Charging%20Stations.pdf)
- [B007 · Power System Hardware in the Loop (PSHIL): A Holistic Testing Approach for Smart Grid Technologies](https://doi.org/10.3390/en13153858) · [PDF](../Bachelorarbeit/Simulation%20und%20Testverfahren/Power%20System%20Hardware%20in%20the%20Loop%20%28PSHIL%29%20A%20Holistic%20Testing%20Approach%20for%20Smart%20Grid%20Technologies.pdf)

## Einordnung
Leserang = Passung zur Forschungsfrage, kein Gütesiegel. Kern: unmittelbarer Bezug zu einer Fragestellung. Stütze: übertragbare Methode oder Vergleich. Ergänzung: Randthema oder begrenzte Übertragbarkeit. Keine pauschale Zitierfreigabe. Die übrigen Texte sind noch nicht vollständig methodisch bewertet.
Gezielte OpenAlex-Suche am 20.12.2026: Referenzen und zitierende Arbeiten von A045, A074 und A164 sowie zwei OpenEMS-Abfragen. Rohdaten und DOI-Abgleich im Archiv. Keine systematische Vollerhebung.