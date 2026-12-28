# Bachelor Thesis | FroniusSmartEnergy

## Kapitelwerkstatt
[[Schreibplan Alex]] · [[Open Charge Point Protocol]] · [[Technologie- und Versionsübersicht]]

## Literatur und Schreibstart
[[Literaturübersicht]] · [[OCPP - Literaturübersicht|OCPP nach Fragestellung]]

> [!info]- Recherche und weitere Themen
> [[Rechercheverlauf]]
> [[Argumentationsmatrix]] · Kapitel 2.1–6.4, aktuelle PDF-Fassungen und Messplan; für B003 und A136 diese Fassung verwenden
> [[Lesereihenfolge und Belegprüfung]] · Einstiegsstellen, Aussagegrenzen und Metadatenkorrekturen
> [[Quellenauswahl]] · Vorauswahl, lokale PDF- und Webkopien, offene Volltexte
> [[Lesepfad OCPP und OpenEMS]] · [[Suchprotokoll und FH-Leseliste]] · [[Quellenmatrix und Arbeitsplan]]

## Umsetzung und Dokumentation
[[Roadmap und Änderungsprotokoll]] · [[KI-Nutzungsprotokoll (Kapitel 8)]]

### Trial73189 · 19.12.2026 — Prüfauftrag, keine zitierfähigen Belege
Leseliste mit DOI und Abstract-Auszügen (nur lokal: `Bachelor-Thesis-Screening.md`) · Aussagenprüfung (nur lokal: `Claim-check.md`). Acht gezielt ausgewählte Abstracts: fünf Kerntreffer, ein Methodentext, zwei Negativkontrollen. Keine neuen Volltextbelege. Suchanfragen, Kriterien und Rohantworten: `lokal: model-trial-73189.screen/`.

Zuerst R6/R7 im Volltext auf OCPP-Version, Nachrichten und Messwerte prüfen. R3 separat für die OpenEMS-Architektur lesen. Bei R5 eine vorgeschlagene Erweiterung nicht als Pflichtfunktion auslegen. Aus diesen Abstracts keine Aussage über eine getestete OpenEMS-Anbindung per OCPP 1.6 SetChargingProfile ableiten. Vor Übernahme DOI, Publikationsdaten und konkrete Fundstelle prüfen. Manuskript unverändert.

## Project map
`Bachelorarbeit_1.docx`, `ROADMAP.md` and `Theorie/` are in the repository root. `Python_OCPP_Test/` contains the Wattpilot simulator (`client.py`), OCPP server (`OCPP.py`), charging controller (`regler.py`), SQLite session store (`charging_sessions.py`), web UI (`web/index.html`), Docker Compose setup, and UML docs (`docs/ARCHITECTURE_UML.md`). The thesis `.docx` text was not modified. Verify research claims against the actual thesis and sources, not this engineering note.

## Charging architecture
`client.py` simulates a Fronius Wattpilot Flex (now supporting `ChangeConfiguration` for `MeterValueSampleInterval`). `OCPP.py` receives OCPP 1.6J messages on port `9000`, exposes the go-e HTTP format on port `8081` (internal Docker network or `ALLOW_GOE_IPS`), and sends charging limits back via `SetChargingProfile` with latency logging (`sent_at`, `ack_at`, `rtt_ms`, `applied_ms` → `control_metrics_*.csv`). `regler.py` owns four of the five charging modes (`pv`, `sofort`, `eco`, `trip`), schedule gating, and 60 s OpenEMS fallback; `ctrlEvcs0` acts only in mode `openems`. `web` (`nginx:alpine`, port `8088`) serves the UI with locally bundled Chart.js and reverse-proxies only `/api/{wallbox,settings,history,sessions,dismiss}` and `/ws` (blocking `/api/mqtt` and `/api/status` with `403`). Distinguish simulated behavior from hardware measurements.

## Evidence
Updated: 20.12.2026 for branch `feature/docker-hardening` (`main` stays at `5d20ac1` with `ROADMAP.md` and legacy PowerShell scripts). Verified: 32/32 Python unit/conformance tests pass, all 4 `docker compose config` variants validate, and live Docker simulation smoke test passed (build `36 s`, healthy in `7.5 s`, `/api/mqtt` & `/api/status` blocked with `403`, `control_metrics_*.csv` recorded `rtt_ms=2.1–2.7 ms`, `applied_ms=381.2–5310.5 ms`). Pending: real-hardware verification run (`Python_OCPP_Test/docs/HARDWARE_TEST_CHECKLIST.md`).
