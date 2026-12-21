# OCPP 1.6 - Vom Profil zum Messwert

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

Weiter: [[Priyasta 2023 - OCPP-Nachrichten testen]] · [[Brinkel 2024 - Ladepausen und verzögerter Start]]

## Sources

[4] https://openchargealliance.org/protocols/open-charge-point-protocol
