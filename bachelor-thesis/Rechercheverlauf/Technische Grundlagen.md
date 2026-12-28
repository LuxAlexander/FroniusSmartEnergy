# Technische Grundlagen
[[Rechercheverlauf]] · [[Literaturübersicht]]

## OCPP 1.6

**OCPP 1.6 - Vom Profil zum Messwert**

[[Lesepfad OCPP und OpenEMS]] · KI-Recherchenotiz · 15.12.2026

**Leitfrage:** Woran erkennt man, ob eine Strombegrenzung tatsächlich gewirkt hat?

Die Open Charge Alliance führt Ladeprofile als Teil von Smart Charging in OCPP 1.6 auf.[4] Für konkrete Nachrichtenfelder ist die lokale Spezifikation maßgeblich: *Open Charge Point Protocol 1.6*, Edition 2 FINAL, 28.09.2017, `Theorie/OCPP_Quellen/ocpp-1.6 edition 2.pdf`.

| Schritt | Fundstelle in der Spezifikation | Im Projekt nachverfolgen (`feature/docker-hardening`, `dbde05b`) |
|---|---|---|
| Profil übertragen | § 5.16 und § 6.43, `SetChargingProfile.req` | `Python_OCPP_Test/OCPP.py:221–245`: `TxDefaultProfile`, absolut, Ampere, Connector 1 |
| Antwort prüfen | §§ 6.44 und 7.11: `Accepted`, `Rejected`, `NotSupported` | `OCPP.py:240–270`: `sent_at` vor Aufruf, `ack_at` & `rtt_ms` nach Antwort/Fehler → `control_metrics_*.csv` (`ProfileSent`). Ein Timeout ist keine Ablehnung. |
| Wirkung beobachten | § 6.31, `MeterValues.req` | `OCPP.py:155–192,735–794`: Validierung in `update_state()`, `last_meter_time`, und `applied_ms` bei neuem `Current.Offered` → `control_metrics_*.csv` (`ProfileApplied`). |

**Messinstrumentierung (umgesetzt auf `feature/docker-hardening`, 20.12.2026):** `OCPP.py` protokolliert jetzt `sent_at`, `ack_at`, `rtt_ms`, `applied_at` und `applied_ms` getrennt in `control_metrics_*.csv`, sobald `MeterValues` den neuen `Current.Offered`-Wert bestätigt. Die Oberfläche (`web/index.html`) zeigt auf dem Reiter „Übersicht“ sowohl das `Messwert-Alter` (`last_meter_time`, warnrot ab > 30 s) als auch `Letztes Ladeprofil` inkl. RTT und Wirkzeit. **Noch offen:** Reale Messwerte am Wattpilot Flex erheben (siehe `Python_OCPP_Test/docs/HARDWARE_TEST_CHECKLIST.md`).

Ein Stromlimit ist eine Obergrenze. Ein kleinerer Messwert ist zulässig, beweist aber keine Regelwirkung, wenn der Strom schon vorher darunter lag. Fehlende Messwerte als **nicht bewertbar**, nicht als Nullstrom werten. Im Simulator ist das ein Test der Softwarekette. Für eine Aussage über den realen Strom eine unabhängige Messung vorsehen.

Weiter: [[Studiennotizen#Priyasta 2023|Priyasta 2023 - OCPP-Nachrichten testen]] · [[Studiennotizen#Brinkel 2024|Brinkel 2024 - Ladepausen und verzögerter Start]]

### Sources

[4] https://openchargealliance.org/protocols/open-charge-point-protocol


## OpenEMS

**OpenEMS - Nativer Server oder Python-Brücke**

[[Lesepfad OCPP und OpenEMS]] · KI-Recherchenotiz · 15.12.2026

**Die Architekturentscheidung:** Wo endet OCPP und welche Komponente übersetzt die Messwerte für OpenEMS Edge?

| Variante | Datenweg | Was ist belegt? |
|---|---|---|
| Nativer Weg | Ladestation ↔ OCPP-Server in OpenEMS ↔ EVCS-Komponente | Laut Projektdokumentation verwaltet der Server Verbindungen, verteilt Informationen an EVCS-Komponenten und sendet Befehle.[2] |
| Prototyp (`feature/docker-hardening`) | Wattpilot/Simulator ↔ OCPP 1.6J (`:9000`) ↔ `ocpp-server` (`OCPP.py` + `regler.py` + `charging_sessions.py`) ↔ HTTP go-e-Format (`:8081` intern) ↔ `openems-edge` (`2026.11.0`); Weboberfläche über `web` (`nginx:alpine`, `:8088`) | `Python_OCPP_Test/README.md`, `docs/ARCHITECTURE_UML.md` (`dbde05b`). Der Python-Server übernimmt sowohl die Protokollübersetzung als auch vier der fünf Lademodi (`pv`, `sofort`, `eco`, `trip`). `ctrlEvcs0` wirkt nur im Modus `openems`. |

Der EVCS-Controller beschreibt unter anderem erzwungenes Laden und Überschussladen.[3] Damit lassen sich die Aufgaben **Anbindung** und **Regelentscheidung** getrennt erklären. Die Dokumentation unter `latest` belegt weder die exakte Version im Versuch noch die Kompatibilität der konkreten Wattpilot-Firmware.

### Zwei wissenschaftliche Beispiele aus dem Bestand

- **N. Reiners und L. Millet Biosca (2019):** *Application of the Open Source Energy Management System OpenEMS in Hybrid Power Systems*, 4th International Hybrid Power Systems Workshop. Im Text vor Abb. 2 wird beschrieben, wie Komponenten als Bundles eingebunden werden. Für den Architekturabschnitt verwenden; die simulierte Generatorregelung ist keine Wallbox-Evaluierung. Lokal: `Theorie/OpenEMS/2019_Reiners_Millet_Biosca_OpenEMS_Hybrid_Power_Systems.pdf`.
- **Reiners / Schüftan (2021):** *Development of an AI based Load Prediction Algorithm and its Implementation into an Open Source Energy Management System*, 5th International Hybrid Power Systems Workshop. Fundstelle: Absatz mit „built-in simulation entities“ vor der Ergebnisdarstellung. Die Autoren beschreiben Batterie- und PV-Simulation sowie externe Zeitreihen. Als Beispiel für den Aufbau eines Tests nutzen, nicht als Nachweis der eigenen Prognosequalität. Lokal: `Theorie/OpenEMS/2021_Schueftan_Reiners_AI_Load_Prediction_OpenEMS.pdf`.

### Offener Vergleich für die Diskussion

Vor einer Begründung der Brücke dieselbe Prüfliste auf beide Wege anwenden: unterstützte Gerätekomponente und Version, Zuordnung von `Current.Import` und `Power.Active.Import` zu Kanal und Einheit, Weitergabe des Limits, Verhalten bei Neustart und Verlust der Verbindung. Was nicht getestet wurde, bleibt offen. Der implementierte Weg beweist nicht, dass die Brücke notwendig war.

Weiter: [[Technische Grundlagen#OCPP 1.6|OCPP 1.6 - Vom Profil zum Messwert]]

### Sources

[2] https://openems.github.io/openems.io/openems/latest/edge/core.d/io.openems.edge.evcs.ocpp.server.html
[3] https://openems.github.io/openems.io/openems/latest/edge/controller.d/io.openems.edge.controller.evcs.html
