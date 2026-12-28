# Belegstellen
[[Rechercheverlauf]] · [[Literaturübersicht]]

## A011

**A011 · The simulation of interconnection of the vehicle model and the charging station on the basis of realization open charge point protocol**

[[Lesereihenfolge und Belegprüfung]] · [DOI](https://doi.org/10.32703/2617-9040-2020-35-14) · [lokales PDF](../../Quellenarchiv/Bachelorarbeit/OCPP/%D0%9C%D0%9E%D0%94%D0%95%D0%9B%D0%AE%D0%92%D0%90%D0%9D%D0%9D%D0%AF%20%D0%92%D0%97%D0%90%D0%84%D0%9C%D0%9E%D0%94%D0%86%D0%87%20%D0%95%D0%9B%D0%95%D0%9A%D0%A2%D0%A0%D0%9E%D0%9C%D0%9E%D0%91%D0%86%D0%9B%D0%AF%20%D0%86%D0%97%20%D0%97%D0%90%D0%A0%D0%AF%D0%94%D0%9D%D0%9E%D0%AE%20%D0%A1%D0%A2%D0%90%D0%9D%D0%A6%D0%86%D0%84%D0%AE%20%D0%9D%D0%90%20%D0%9E%D0%A1%D0%9D%D0%9E%D0%92%D0%86%20%D0%A0%D0%95%D0%90%D0%9B%D0%86%D0%97%D0%90%D0%A6%D0%86%D0%87%20OPEN%20CHARGE%20POINT%20PROTOCOL.pdf) · S. 144 (PDF-Blatt 10)

**Aussage:** Die Autoren untersuchen OCPP 1.6 und vergleichen SOAP mit JSON für ihre Simulation.

**Suchanker:** „Documentation of the OCPP protocol version 1.6 was investigated.“

**Grenze:** Simulationsentwurf, keine Messung an einem Wattpilot.

**Einsatz:** 2.2 / 3 · Welche Teile der Kommunikation bildet unser Simulator nach?

Zugang: öffentliche PDF-Kopie. KI-gestützte Arbeitsnotiz, kein fertiger Text.


## A045

**A045 · An ICT architecture for enabling ancillary services in Distributed Renewable Energy Sources based on the SGAM framework**

[[Lesereihenfolge und Belegprüfung]] · [DOI](https://doi.org/10.1186/s42162-022-00189-5) · [lokales PDF](../../Quellenarchiv/Bachelorarbeit/OpenEMS/An%20ICT%20architecture%20for%20enabling%20ancillary%20services%20in%20Distributed%20Renewable%20Energy%20Sources%20based%20on%20the%20SGAM%20framework.pdf) · S. 22 (PDF-Blatt 22)

**Aussage:** Im Prüfstand ist das Backend an Sollwertberechnung und Kommunikation beteiligt. Edge steuert die dezentralen Ressourcen vor Ort.

**Suchanker:** „OpenEMS edge takes the responsibility of controlling the DRES locally“

**Grenze:** Versuchsarchitektur, keine universelle Aufgabenteilung oder OCPP-Implementierung.

**Einsatz:** 2.3 / 5 · Wo wird bei uns entschieden und wo ein Profil versandt?

Zugang: öffentliche PDF-Kopie. KI-gestützte Arbeitsnotiz, kein fertiger Text.


## A068

**A068 · Optimal PV-EV sizing at solar powered workplace charging stations with smart charging schemes considering self-consumption and self-sufficiency balance**

[[Lesereihenfolge und Belegprüfung]] · [DOI](https://doi.org/10.1016/j.apenergy.2021.118139) · [lokales PDF](../../Quellenarchiv/Bachelorarbeit/Photovoltaik/Optimal%20PV-EV%20sizing%20at%20solar%20powered%20workplace%20charging%20stations%20with%20smart%20charging%20schemes%20considering%20self-consumption%20and%20self-sufficiency%20balance.pdf) · S. 2 (PDF-Blatt 2)

**Aussage:** Eigenverbrauchsquote bezieht den lokal genutzten PV-Strom auf die Erzeugung, Autarkiegrad auf den Verbrauch.

**Suchanker:** „a high share of the load covered by the local generation“

**Grenze:** Bilanzgrenzen und Zeitraum angleichen. Nicht aus dem einen Anteil auf den anderen schließen.

**Einsatz:** 2.1 / 6 · Beide Kennzahlen separat ausweisen.

Zugang: öffentliche PDF-Kopie. KI-gestützte Arbeitsnotiz, kein fertiger Text.


## A074

**A074 · Large Scale Smart Charging of Electric Vehicles in Practice**

[[Lesereihenfolge und Belegprüfung]] · [DOI](https://doi.org/10.3390/en13020298) · [lokales PDF](../../Quellenarchiv/Bachelorarbeit/Lademanagement/Large%20Scale%20Smart%20Charging%20of%20Electric%20Vehicles%20in%20Practice.pdf) · S. 2 (PDF-Blatt 2)

**Aussage:** Die beschriebene niederländische Infrastruktur umfasst Datenzugang zu über 1000 öffentlichen Ladegeräten mit OCPP 1.6.

**Suchanker:** „over 1000 public chargers spread throughout the Netherlands“

**Grenze:** Datenzugang ist nicht die Stichprobengröße des Versuchs. Keine Aussage über unser Gerät.

**Einsatz:** 2.2 · Feldkontext für OCPP 1.6.

Zugang: öffentliche PDF-Kopie. KI-gestützte Arbeitsnotiz, kein fertiger Text.


## A076

**A076 · Development of a Hardware-in-The-Loop Testbed for a Decentralized, Data-Driven Electric Vehicle Charging Control Algorithm**

[[Lesereihenfolge und Belegprüfung]] · [DOI](https://doi.org/10.1109/tia.2024.3384480) · [lokales PDF](../../Quellenarchiv/Bachelorarbeit/Simulation%20und%20Testverfahren/Development%20of%20a%20Hardware-in-The-Loop%20Testbed%20for%20a%20Decentralized%2C%20Data-Driven%20Electric%20Vehicle%20Charging%20Control%20Algorithm.pdf) · S. 6626 (PDF-Blatt 5)

**Aussage:** Ein simuliertes Verteilnetz liefert Spannungsreferenzen. Ein Netzsimulator versorgt reale Lasten einschließlich eines Nissan Leaf.

**Suchanker:** „The output of the grid simulator supplies power to the EV and other building loads.“

**Grenze:** Physischer Leistungsfluss im Prüfstand unterscheidet sich von reiner Softwaresimulation.

**Einsatz:** 3 / 6 · Für jedes Szenario reale, simulierte und gemessene Größen ausweisen.

Zugang: manuelle lokale Kopie. KI-gestützte Arbeitsnotiz, kein fertiger Text.


## A123

**A123 · How to integrate users into smart charging – A critical and systematic review**

[[Lesereihenfolge und Belegprüfung]] · [DOI](https://doi.org/10.1016/j.erss.2023.103113) · [lokales PDF](../../Quellenarchiv/Bachelorarbeit/Visualisierung%20und%20Benutzeroberfl%C3%A4chen/How%20to%20integrate%20users%20into%20smart%20charging%20%E2%80%93%20A%20critical%20and%20systematic%20review.pdf) · S. 1 (PDF-Blatt 1)

**Aussage:** Die systematische Übersicht untersucht die Berücksichtigung von Nutzenden in 183 Zeitschriftenbeiträgen zum intelligenten Laden.

**Suchanker:** „183 peer-reviewed journal articles“

**Grenze:** Keine Usability-Prüfung unserer Oberfläche.

**Einsatz:** 3 · Nutzerannahmen begründen, Bedienaufgaben separat testen.

Zugang: manuelle lokale Kopie. KI-gestützte Arbeitsnotiz, kein fertiger Text.


## A153

**A153 · Evaluation of Various Home Charging Systems for Electrical Protection and Data Communications**

[[Lesereihenfolge und Belegprüfung]] · [DOI](https://doi.org/10.5109/7236892) · [lokales PDF](../../Quellenarchiv/Bachelorarbeit/OCPP/Evaluation%20of%20Various%20Home%20Charging%20Systems%20for%20Electrical%20Protection%20and%20Data%20Communications.pdf) · S. 2519 (PDF-Blatt 6)

**Aussage:** Die Studie beschreibt Messintervalle und die Auswahl der zu meldenden Messwerte über ChangeConfiguration.

**Suchanker:** „Meter values are set to data acquisition intervals“

**Grenze:** Für normative Anforderungen die OCPP-Spezifikation verwenden.

**Einsatz:** 2.2 / 6 · Konfiguriertes und beobachtetes Messintervall vergleichen.

Zugang: manuelle lokale Kopie. KI-gestützte Arbeitsnotiz, kein fertiger Text.


## A164

**A164 · A System for the Efficient Charging of EV Fleets**

[[Lesereihenfolge und Belegprüfung]] · [DOI](https://doi.org/10.3390/wevj14120335) · [lokales PDF](../../Quellenarchiv/Bachelorarbeit/Lademanagement/A%20System%20for%20the%20Efficient%20Charging%20of%20EV%20Fleets.pdf) · S. 11 (PDF-Blatt 11)

**Aussage:** Im Flottenmanagement wird die Leistungszuweisung über eine Aktualisierung des Ladeprofils übermittelt.

**Suchanker:** „using the message SetChargingProfile.req“

**Grenze:** Keine Latenzzahl aus dieser Passage ableiten. Die Nachricht belegt keine physische Leistungsänderung.

**Einsatz:** 5 / 6 · Sendezeit, Antwort und ersten passenden Messwert getrennt protokollieren.

Zugang: öffentliche PDF-Kopie. KI-gestützte Arbeitsnotiz, kein fertiger Text.


## A168

**A168 · Open innovation in industrial demand response: A computing continuum approach to overcoming technological barriers**

[[Lesereihenfolge und Belegprüfung]] · [DOI](https://doi.org/10.1016/j.joitmc.2025.100678) · [lokales PDF](../../Quellenarchiv/Bachelorarbeit/OpenEMS/Open%20innovation%20in%20industrial%20demand%20response%20A%20computing%20continuum%20approach%20to%20overcoming%20technological%20barriers.pdf) · S. 21 (PDF-Blatt 21)

**Aussage:** Die beschriebene Architektur setzt OpenEMS Edge für lokale Geräteanbindung, Telemetrie und Steuerlogik ein. EV-Lader werden als Beispiel genannt.

**Suchanker:** „directly interface with industrial devices (e.g., energy storage, EV chargers)“

**Grenze:** Weder OCPP 1.6 noch eine getestete Wattpilot-Verbindung folgt daraus.

**Einsatz:** 2.3 · Geräteanbindung von konkretem Protokoll und Gerätetest trennen.

Zugang: manuelle lokale Kopie. KI-gestützte Arbeitsnotiz, kein fertiger Text.


## B001

**B001 · Integrating OpenEMS Edge into smart home energy systems**

[[Lesereihenfolge und Belegprüfung]] · [DOI](https://doi.org/10.25019/p7m8qk48) · [lokales PDF](../../Quellenarchiv/Bachelorarbeit/OpenEMS/Integrating%20OpenEMS%20Edge%20into%20smart%20home%20energy%20systems.pdf) · S. 37 (PDF-Blatt 7)

**Aussage:** Für die OpenEMS-Demonstration wurden PV-Erzeugung, Verbrauch und Batteriespeicher simuliert.

**Suchanker:** „simulated photovoltaic production, energy consumption, and battery storage services“

**Grenze:** Keine reale Wallbox und keine Messung der OCPP-Regellatenz aus dieser Passage ableiten.

**Einsatz:** 3 · Simulation der Geräte gegenüber Ausführung der EMS-Software abgrenzen.

Zugang: öffentliche PDF-Kopie. KI-gestützte Arbeitsnotiz, kein fertiger Text.


## B004

**B004 · Flexible Charging of Electric Vehicles: Results of a Large-Scale Smart Charging Demonstration**

[[Lesereihenfolge und Belegprüfung]] · [DOI](https://doi.org/10.3390/wevj12020082) · [lokales PDF](../../Quellenarchiv/Bachelorarbeit/Lademanagement/Flexible%20Charging%20of%20Electric%20Vehicles%20Results%20of%20a%20Large-Scale%20Smart%20Charging%20Demonstration.pdf) · S. 1 (PDF-Blatt 1)

**Aussage:** Im Projekt Flexpower wurden zeitabhängige Profile an 432 öffentlichen Ladestationen in Amsterdam eingesetzt.

**Suchanker:** „432 public charging stations in the city of Amsterdam“

**Grenze:** Feldversuch mit Zeitprofilen, nicht gleichbedeutend mit PV-Überschussregelung.

**Einsatz:** 2.1 · Zeitsteuerung und Rückkopplung anhand von Messwerten vergleichen.

Zugang: öffentliche PDF-Kopie. KI-gestützte Arbeitsnotiz, kein fertiger Text.


## B005

**B005 · Impact of Smart Charging for Consumers in a Real World Pilot**

[[Lesereihenfolge und Belegprüfung]] · [DOI](https://doi.org/10.3390/wevj11010021) · [lokales PDF](../../Quellenarchiv/Bachelorarbeit/Lademanagement/Impact%20of%20Smart%20Charging%20for%20Consumers%20in%20a%20Real%20World%20Pilot.pdf) · S. 3 (PDF-Blatt 3)

**Aussage:** Für diesen Pilotversuch wurden 39 Stationen für flexible Ladeprofile vorbereitet.

**Suchanker:** „39 charging stations which were prepared and equipped with software“

**Grenze:** Nicht mit der größeren Demonstration B004 zusammenzählen.

**Einsatz:** 6 · Untersuchungsumfang und Stichprobeneinheit benennen.

Zugang: öffentliche PDF-Kopie. KI-gestützte Arbeitsnotiz, kein fertiger Text.


## B006

**B006 · Power Management Approach of Hybrid Energy Storage System for Electric Vehicle Charging Stations**

[[Lesereihenfolge und Belegprüfung]] · [DOI](https://doi.org/10.3390/smartcities7060156) · [lokales PDF](../../Quellenarchiv/Bachelorarbeit/OpenEMS/Power%20Management%20Approach%20of%20Hybrid%20Energy%20Storage%20System%20for%20Electric%20Vehicle%20Charging%20Stations.pdf) · S. 4036 (PDF-Blatt 12)

**Aussage:** Die Autoren verwenden OpenEMS 2023.6.0 als Grundlage für ihre Speicherregelung (§ 4.1).

**Suchanker:** „Open Source Energy Management System (OpenEMS) (Release 2023.6.0)“

**Grenze:** Andere Softwareversion und Speicher statt Wallbox als Regelobjekt.

**Einsatz:** 2.3 / 3 · Versionsstand und unveränderte Komponenten dokumentieren.

Zugang: öffentliche PDF-Kopie. KI-gestützte Arbeitsnotiz, kein fertiger Text.


## M01

**M01 · Smart home charging of electric vehicles using a digital platform**

[[Argumentationsmatrix]] · Kap. 2.1 · Manueller Download · [Quelle](https://doi.org/10.1016/j.segy.2023.100118) · [PDF](../../Quellenarchiv/Bachelorarbeit/Lademanagement/Smart%20home%20charging%20of%20electric%20vehicles%20using%20a%20digital%20platform.pdf) · S. 9, PDF-Blatt 9

**Aussage:** Abb. 9 vergleicht den Haushaltsbezug einschließlich EV für drei Ladepläne.

**Suchanker:** „optimal, realized, and plug-and-start schedules“

**Grenze:** Kein isolierter Ladestrom. Bei uns Grundlast und EV getrennt ausweisen.

KI-gestützte Arbeitsnotiz. Elisabet Kjerstad Bøe; zusammengesetzten Nachnamen beibehalten.

## M02

**M02 · OCPP 1.6 Edition 2, 28.09.2017**

[[Argumentationsmatrix]] · Kap. 2.2 · Technische Primärquelle · [PDF](../../Theorie/OCPP_Quellen/ocpp-1.6%20edition%202.pdf) · S. 70, PDF-Blatt 75

**Aussage:** § 6.44: Die Antwort beschreibt die Verarbeitung, nicht die genaue Einhaltung des Plans.

**Suchanker:** „This does not guarantee the schedule will be followed to the letter.“

**Grenze:** Keinen physischen Erfolg aus Accepted ableiten.

KI-gestützte Arbeitsnotiz. OCPP 1.6 Edition 2, 28.09.2017

## M03

**M03 · OCPP 1.6 Edition 2, 28.09.2017**

[[Argumentationsmatrix]] · Kap. 2.2 · Technische Primärquelle · [PDF](../../Theorie/OCPP_Quellen/ocpp-1.6%20edition%202.pdf) · S. 86, PDF-Blatt 91

**Aussage:** Current.Import bezeichnet den momentanen Strom zum Fahrzeug, Current.Offered den maximal angebotenen Strom.

**Suchanker:** „Current.Import Instantaneous current flow to EV Current.Offered Maximum current offered to EV“

**Grenze:** Verfügbarkeit und Phasenbezug der Messwerte am Gerät prüfen.

KI-gestützte Arbeitsnotiz. OCPP 1.6 Edition 2, 28.09.2017

## M04

**M04 · OCPP 1.6 Edition 2, 28.09.2017**

[[Argumentationsmatrix]] · Kap. 2.2 · Technische Primärquelle · [PDF](../../Theorie/OCPP_Quellen/ocpp-1.6%20edition%202.pdf) · S. 102, PDF-Blatt 107

**Aussage:** MeterValueSampleInterval gibt das Abtastintervall in Sekunden an. Null unterdrückt periodische Stichproben.

**Suchanker:** „Interval between sampling of metering (or other) data“

**Grenze:** Abtastung und Übertragungsverzögerung nicht als Stellzeit interpretieren.

KI-gestützte Arbeitsnotiz. OCPP 1.6 Edition 2, 28.09.2017

## M05

**M05 · Semantic middleware for demand response systems: Enhancing data interoperability in green electricity management for manufacturing**

[[Argumentationsmatrix]] · Kap. 2.3 · Manueller Download · [Quelle](https://doi.org/10.1016/j.compind.2025.104354) · [PDF](../../Quellenarchiv/Bachelorarbeit/OpenEMS/Semantic%20middleware%20for%20demand%20response%20systems%20Enhancing%20data%20interoperability%20in%20green%20electricity%20management%20for%20manufacturing.pdf) · S. 19, PDF-Blatt 19

**Aussage:** § 11.1: Im industriellen Anwendungsfall bindet OpenEMS Edge Messnetze an. Verbrauchsdaten stammen von zwei Fertigungsbetrieben.

**Suchanker:** „On the demand side, OpenEMS Edge communicates directly with“

**Grenze:** Keine EV-Interoperabilitätsprüfung. Zweispaltige Seite im Original lesen.

KI-gestützte Arbeitsnotiz. 

## M06

**M06 · Fronius Wattpilot Flex, 42,0426,0546,DE 008-18082026**

[[Argumentationsmatrix]] · Kap. 2.4 · Technische Primärquelle · [Quelle](https://www.fronius.com/de/~/downloads/Solar%20Energy/Operating%20Instructions/42%2C0426%2C0546%2CDE.pdf) · [PDF](../../Quellenarchiv/Bachelorarbeit/Fronius%20Wattpilot/Fronius%20Wattpilot%20Flex%20%E2%80%93%20Bedienungsanleitung.pdf) · S. 72, PDF-Blatt 72

**Aussage:** Die Anleitung beschreibt lokale OCPP-Einrichtung und unterscheidet verbunden von verbunden und akzeptiert.

**Suchanker:** „Die Einrichtung erfolgt über einen Remote-Server-Anbieter oder lokal.“

**Grenze:** Die Annahme der Verbindung ist keine Bestätigung eines Ladeprofils.

KI-gestützte Arbeitsnotiz. Fronius Wattpilot Flex, 42,0426,0546,DE 008-18082026

## M07

**M07 · Fronius Wattpilot Flex, 42,0426,0546,DE 008-18082026**

[[Argumentationsmatrix]] · Kap. 2.4 · Technische Primärquelle · [Quelle](https://www.fronius.com/de/~/downloads/Solar%20Energy/Operating%20Instructions/42%2C0426%2C0546%2CDE.pdf) · [PDF](../../Quellenarchiv/Bachelorarbeit/Fronius%20Wattpilot/Fronius%20Wattpilot%20Flex%20%E2%80%93%20Bedienungsanleitung.pdf) · S. 82, PDF-Blatt 82

**Aussage:** Die technischen Daten zum Flex Home 11 C6 nennen OCPP 1.6J (Modellüberschrift S. 81).

**Suchanker:** „Kommunikationsprotokoll OCPP 1,6J“

**Grenze:** Typenschild und Firmware des Prüfgeräts abgleichen. Keine pauschale Funktionszusage.

KI-gestützte Arbeitsnotiz. Fronius Wattpilot Flex, 42,0426,0546,DE 008-18082026

## M08

**M08 · A Framework for the Preservation of a Docker Container**

[[Argumentationsmatrix]] · Kap. 2.5 · Öffentliche Kopie · [Quelle](https://doi.org/10.2218/ijdc.v12i2.509) · [PDF](../../Quellenarchiv/Bachelorarbeit/Docker%20und%20Containerisierung/A%20Framework%20for%20the%20Preservation%20of%20a%20Docker%20Container.pdf) · S. 132, PDF-Blatt 8

**Aussage:** Im SKA-Prototyp werden Werkzeuge und Umgebung für die Rekonstruktion des Builds erfasst.

**Suchanker:** „recipe for rebuilding the container and its components“

**Grenze:** Kleine Datenbasis laut S. 134. Kein Nachweis identischer Builds und kein Leistungsvergleich.

KI-gestützte Arbeitsnotiz. Emsley und De Roure. IJDC 12(2), Heft 2017, online 02.04.2018. Verlagsfassung verwenden, nicht Oxford-Kopie mit v12i1.

## M09

**M09 · An introduction to Docker for reproducible research**

[[Argumentationsmatrix]] · Kap. 2.5 · Öffentliche Kopie · [Quelle](https://doi.org/10.1145/2723872.2723882) · [PDF](../../Quellenarchiv/Bachelorarbeit/Docker%20und%20Containerisierung/An%20introduction%20to%20Docker%20for%20reproducible%20research%2C%20with%20examples%20from%20the%20R%20environment.pdf) · nur PDF-Blatt 4

**Aussage:** Boettiger stellt die skriptbasierte Build-Beschreibung einer interaktiven Installation gegenüber.

**Suchanker:** „Dockerfiles provide a simple script“

**Grenze:** Konzeptbeitrag, kein Experiment. Nur PDF-Blatt der arXiv-Fassung; ACM-Seite vor Zitat prüfen.

KI-gestützte Arbeitsnotiz. Nur arXiv:1410.0846v1 (2014) lokal, keine ACM-Seiten übernehmen.

## M10

**M10 · Power Management Approach of Hybrid Energy Storage System for Electric Vehicle Charging Stations**

[[Argumentationsmatrix]] · Kap. 3 · Öffentliche Kopie · [Quelle](https://doi.org/10.3390/smartcities7060156) · [PDF](../../Quellenarchiv/Bachelorarbeit/OpenEMS/Power%20Management%20Approach%20of%20Hybrid%20Energy%20Storage%20System%20for%20Electric%20Vehicle%20Charging%20Stations.pdf) · S. 4036, PDF-Blatt 12

**Aussage:** Die beschleunigte Python-Simulation nutzt Java-Regler und Speichermodelle unverändert; der Simulationszyklus beträgt eine Sekunde.

**Suchanker:** „the Hybrid Controller and the BSS models implemented in Java are usable in the Python simulation without any further changes“

**Grenze:** Simulationszeit ist keine gemessene reale Reaktionszeit. Keine Aussage über unseren Python-Server.

KI-gestützte Arbeitsnotiz. 

## M11

**M11 · Automatic Generation of Charging Point's Digital Twin for Virtual Commissioning of Their Automation Systems**

[[Argumentationsmatrix]] · Kap. 3 · Öffentliche Kopie · [Quelle](https://doi.org/10.1109/ojies.2022.3230214) · [PDF](../../Quellenarchiv/Bachelorarbeit/OCPP/Automatic%20Generation%20of%20Charging%20Point%E2%80%99s%20Digital%20Twin%20for%20Virtual%20Commissioning%20of%20Their%20Automation%20Systems.pdf) · S. 25, PDF-Blatt 12

**Aussage:** Abschnitt VIII trennt OCPP-Software und physikalisches Modell bei der Transformation einer IEC-61850-Konfiguration.

**Suchanker:** „OCPP-based Python applications (client/server) and MATLAB/Simulink physical model“

**Grenze:** Eine funktionierende Nachrichtensequenz validiert kein elektrisches Modell.

KI-gestützte Arbeitsnotiz. Band 4 (2023), S. 14; online 19.12.2022.

## M12

**M12 · Power System Hardware in the Loop (PSHIL): A Holistic Testing Approach for Smart Grid Technologies**

[[Argumentationsmatrix]] · Kap. 3 · Öffentliche Kopie · [Quelle](https://doi.org/10.3390/en13153858) · [PDF](../../Quellenarchiv/Bachelorarbeit/Simulation%20und%20Testverfahren/Power%20System%20Hardware%20in%20the%20Loop%20%28PSHIL%29%20A%20Holistic%20Testing%20Approach%20for%20Smart%20Grid%20Technologies.pdf) · S. 13, PDF-Blatt 13

**Aussage:** PSHIL-1 untersucht Wirk- und Blindleistungsverläufe über 24 Stunden für eine emulierte Industrielast.

**Suchanker:** „24-h active and reactive power profiles“

**Grenze:** Übertragbar ist die Definition des Lastfalls, nicht das Lastprofil selbst.

KI-gestützte Arbeitsnotiz. 

## M13

**M13 · EV Smart-Charging Strategy for Power Management in Distribution Grid with High Penetration of Distributed Generation**

[[Argumentationsmatrix]] · Kap. 5 · Öffentliche Kopie · [Quelle](https://doi.org/10.3390/en17215394) · [PDF](../../Quellenarchiv/Bachelorarbeit/Photovoltaik/EV%20Smart-Charging%20Strategy%20for%20Power%20Management%20in%20Distribution%20Grid%20with%20High%20Penetration%20of%20Distributed%20Generation.pdf) · S. 22, PDF-Blatt 22

**Aussage:** Ein ESP32 übernimmt über Micro-OCPP die Kommunikation mit einem Server.

**Suchanker:** „the second ESP32 was implemented with the Micro-OCPP library“

**Grenze:** Andere Plattform; kein Beleg für die eigene OpenEMS-Brücke.

KI-gestützte Arbeitsnotiz. 

## M14

**M14 · EV Smart Charging in Distribution Grids–Experimental Evaluation Using Hardware in the Loop Setup**

[[Argumentationsmatrix]] · Kap. 6 · Öffentliche Kopie · [Quelle](https://doi.org/10.1109/ojies.2024.3352265) · [PDF](../../Quellenarchiv/Bachelorarbeit/Simulation%20und%20Testverfahren/EV%20Smart%20Charging%20in%20Distribution%20Grids%E2%80%93Experimental%20Evaluation%20Using%20Hardware%20in%20the%20Loop%20Setup.pdf) · S. 19, PDF-Blatt 7

**Aussage:** Der Prüfstand trennt Sollwert und Rückmessung. Eine reale Ladestation kommuniziert mit einem Echtzeitsimulator; ein Emulator ersetzt das Fahrzeug.

**Suchanker:** „the computed optimal current setpoint is sent to the EVSE from the DRTS via Modbus TCP/IP“

**Grenze:** Modbus TCP/IP statt OCPP. Nur die Prüfmethode übertragen, keine Zeitwerte.

KI-gestützte Arbeitsnotiz. IEEE Band 5 (2024), S. 13–27. Verlagsfassung statt Autorenmanuskript.

## M15

**M15 · Electric Vehicle Charging Sessions Generator Based on Clustered Driver Behaviors**

[[Argumentationsmatrix]] · Kap. 6 · Öffentliche Kopie · [Quelle](https://doi.org/10.3390/wevj14020037) · [PDF](../../Quellenarchiv/Bachelorarbeit/Simulation%20und%20Testverfahren/Electric%20Vehicle%20Charging%20Sessions%20Generator%20Based%20on%20Clustered%20Driver%20Behaviors.pdf) · S. 10, PDF-Blatt 10

**Aussage:** Der Generator unterschätzt die Energie im Validierungsbeispiel um 19,2 %, obwohl die Sitzungszahlen vergleichsweise ähnlich sind.

**Suchanker:** „19.2% lower than the real validation total energy demand“

**Grenze:** Abweichung gilt für diesen Datensatz, nicht als Fehlerschranke für unsere Simulation.

KI-gestützte Arbeitsnotiz. Zitierblock: Van Kriekinge; De Cauwer; Sapountzoglou; Coosemans; Messagie.