# 15-Minuten Hardware-Prüfliste (Wattpilot Flex + Fahrzeug)

Ziel: Reale Messwerte für Kapitel 6.2 sauber von Simulationsdaten trennen und die wichtigsten offenen Fragen aus den Literaturquellen (OCPP-Latenz, Pause/Wiederanlauf nach Brinkel et al. 2024, Verbindungsverlust) belegen.

> **Vorab:** Bestehende Mitschnitte in `Python_OCPP_Test/logs/` sichern. Neue reale Tests laufen in Docker automatisch getrennt in `logs/echt/`.

## 1. Vorbereitung (ca. 3 min)
- [ ] Docker Desktop läuft; Branch `feature/docker-hardening` ausgecheckt.
- [ ] Rechner ist im selben LAN/WLAN wie die Wattpilot Flex; IP stimmt mit `CentralSystemAddress` in der Wallbox-App überein.
- [ ] Windows-Firewall erlaubt eingehenden TCP-Verkehr auf Port `9000` (und nur bei externem FH-OpenEMS zusätzlich Port `8081`).
- [ ] In der Solar.wattpilot-App ist der eigene **Eco Mode / PV-Überschuss deaktiviert** (damit nur ein Regler steuert).
- [ ] Simulator läuft **nicht** gleichzeitig.
- [ ] Stack starten:
  - Lokales OpenEMS: `docker compose up -d --build`
  - Externes FH-OpenEMS (`.env` ausgefüllt): `docker compose -f docker-compose.yml -f docker-compose.external-ems.yml up -d --build`
- [ ] In `http://localhost:8088` prüfen: OpenEMS = grün, OCPP-Server = grün, Wallbox = grün, `Messwert-Alter` ≤ 15 s.
- [ ] `GetConfiguration` im Reiter **Wallbox** dokumentieren (insbesondere `MeterValueSampleInterval`, `ConnectorSwitch3to1PhaseSupported`, `SupportedFeatureProfiles`).

## 2. Latenztest `SetChargingProfile` (ca. 4 min)
- [ ] Fahrzeug lädt stabil (Reiter **Laden** → `Sofortladen`, `16 A`, „Übernehmen“). Mindestens 30 s warten.
- [ ] Grenze unterhalb des aktuellen Fahrzeugstroms setzen: `10 A`, dann `6 A`, dann zurück auf `12 A` (jeweils warten, bis `Current.Import` stabil ist).
- [ ] Im Reiter **Übersicht** prüfen, ob `Messwert-Alter` und `Letztes Ladeprofil` (`RTT`, `wirksam nach … s`) plausibel angezeigt werden.
- [ ] Prüfen, dass `logs/echt/control_metrics_*.csv` sowohl `ProfileSent` als auch `ProfileApplied` enthält (`rtt_ms`, `applied_ms`, `offered_a`, `import_l1_a`).

## 3. Pause und Wiederanlauf (Brinkel et al. 2024) (ca. 5 min)
- [ ] Während aktiver Ladung auf **Pause** (`0 A`) stellen.
- [ ] Dokumentieren: Welche `StatusNotification` sendet die Wattpilot (`SuspendedEVSE` oder `SuspendedEV`)? Fällt `Current.Import` auf ≈ 0 A? Bleibt die Transaktion offen?
- [ ] Pause **mindestens 3–5 Minuten** halten (wenn Zeit ist: separater Kurztest mit 20 Minuten Pause).
- [ ] Pause aufheben (`6 A` oder `10 A`).
- [ ] Getrennt notieren: (a) Antwort auf `SetChargingProfile` (`Accepted`), (b) gemeldetes `Current.Offered`, (c) **tatsächlicher Wiederanlauf von `Current.Import`**. (Falls das Fahrzeug nicht automatisch wieder anläuft, genau das als empirischen Befund festhalten!)

## 4. Verhalten bei Server-Ausfall (ca. 2 min)
- [ ] Während aktiver Ladung (z. B. `10 A`) kurz `docker compose stop ocpp-server` ausführen.
- [ ] 60 Sekunden beobachten (Wallbox-LED / Fahrzeug-Display / App): Behält die Wattpilot das letzte Profil (`10 A`), fällt sie auf `16 A` zurück oder stoppt sie?
- [ ] `docker compose start ocpp-server` ausführen und prüfen, ob sich die Wallbox neu verbindet und den laufenden Ladevorgang (`resume`) in `charging_sessions.sqlite3` fortsetzt.

## 5. Abschluss & Sicherung (ca. 1 min)
- [ ] `logs/echt/` mit Datum/Szenario kopieren und außerhalb von Git sichern (z. B. `wattpilot_echt_2026-12-XX`).
- [ ] Screenshot von **Übersicht**, **Laden**, **Verlauf** und **Wallbox** für Kapitel 5.6 speichern.
- [ ] Ergebnis in `docs/DOCKER_AND_CHANGES.md` oder im Obsidian-Protokoll nachtragen — reale Messung klar als solche kennzeichnen.
