# OCPP
[[Schreibplan Alex]] · [[Technologie- und Versionsübersicht]]

## Was bedeutet eine erfolgreiche Begrenzung?
| Frage | Beobachtung | Lesestelle |
|---|---|---|
| Wurde das Profil angenommen? | Antwort auf `SetChargingProfile` | [[Belegstellen#M02|M02 - O16 - OCPP]], S. 70 |
| Was bietet die Station an? | `Current.Offered` | [[Belegstellen#M03|M03 - O16 - OCPP]], S. 86 |
| Was bezieht das Fahrzeug? | `Current.Import` | dieselbe Fundstelle |
| Wann ist ein Messwert zu erwarten? | `MeterValueSampleInterval` und tatsächliche Zeitstempel | [[Belegstellen#M04|M04 - O16 - OCPP]], S. 102 |

**Gedankenexperiment:** Das Fahrzeug bezieht schon vor der Begrenzung weniger Strom als der neue Grenzwert. Auch wenn der Bezug unverändert bleibt, kann die Station das Angebot reduziert haben. Ohne Messung des Angebots bleibt die Wirkung in diesem Fall offen.

## Schreibweg
[[Open Charge Point Protocol]] → [[Wahl der OCPP-Version]] → [[OCPP-Server]] → [[Funktionaler Test des Lademanagements]]. Original: `Theorie/OCPP_Quellen/ocpp-1.6 edition 2.pdf`.
