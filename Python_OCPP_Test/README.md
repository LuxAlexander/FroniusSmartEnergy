# Wattpilot-Simulator, OCPP-Server und OpenEMS

```
client.py ──OCPP 1.6──► OCPP.py ──HTTP (go-e-Format)──► OpenEMS Edge 2026.11.0 ──► OpenEMS-UI
(Wallbox)   Port 9000             Port 8081               Port 8075 / 8080          Port 4200
```

- `client.py` simuliert die Fronius Wattpilot Flex (später ersetzt durch die echte Box).
- `OCPP.py` ist der OCPP-Server. Er schreibt alles in `logs/` und gibt den Zustand an OpenEMS weiter. Ladelimits von OpenEMS schickt er als `SetChargingProfile` an die Wallbox.
- OpenEMS regelt das Laden. PV (500 W) ist simuliert, der Netzbezug wird als Wallbox − PV berechnet.

## Voraussetzungen

- Python 3 mit `pip install ocpp websockets`
- Java 21 oder neuer

## Starten

**Alles auf einmal** (im Ordner `Python_OCPP_Test`):

```powershell
.\start_all.ps1              # Ladevorgang 15 Minuten
.\start_all.ps1 -Minuten 60  # andere Ladedauer
.\start_all.ps1 -Echt        # echte Wattpilot statt Simulator
```

Mit der **echten Wattpilot** muss der Rechner im Netz der Box sein und die Adresse haben, die in der Box als `CentralSystemAddress` eingetragen ist (derzeit `ws://192.168.88.242:9000/api/91136223`). Port 9000 muss in der Windows-Firewall freigegeben sein. Simulator und echte Box nie gleichzeitig verbinden.

Das Skript öffnet je ein Fenster für Server, OpenEMS und Simulator, wartet jeweils, bis das Programm bereit ist, und öffnet zum Schluss die eigene Weboberfläche. Läuft schon eine Sitzung (Port 9000 oder 8075 belegt), bricht es ab. Beenden: die Fenster schließen oder darin `Strg+C`.

Falls PowerShell das Skript blockiert: `powershell -ExecutionPolicy Bypass -File .\start_all.ps1`

**Oder einzeln**, je ein Fenster, in dieser Reihenfolge:

```powershell
python OCPP.py                                        # 1. OCPP-Server
.\openems\start.ps1                                   # 2. OpenEMS + UI (Start dauert 1–3 Minuten)
python client.py ws://localhost:9000/TESTCP01 15      # 3. Wallbox-Simulator, 15 Minuten Ladevorgang
start web\index.html                                  # 4. Eigene Weboberfläche im Browser öffnen
```

Beim ersten Start lädt `start.ps1` OpenEMS (`openems-edge.jar`) und die UI herunter.

Die eigene Weboberfläche (Schritt 4) braucht keinen eigenen Server: `web\index.html` einfach im Browser öffnen (auch per Doppelklick). Sie verbindet sich selbst mit OpenEMS (`localhost:8075`) und meldet sich mit dem Passwort `owner` an. Oben rechts zeigt ein grüner Punkt die Verbindung an. Ist OpenEMS noch nicht fertig gestartet, versucht sie es alle 5 Sekunden erneut. Für das Diagramm im Verlauf braucht der Browser Internet (Chart.js wird nachgeladen).

## Ansehen

| Was | Adresse |
|---|---|
| **Eigene Weboberfläche** (Energiefluss, Ladestation steuern, Verlauf) | `web/index.html` im Browser öffnen, Passwort `owner` |
| OpenEMS-UI (Energiemonitor, Ladestation) | http://localhost:4200, Passwort `user` |
| OpenEMS-Konfiguration | http://localhost:8080/system/console/configMgr, `admin` / `admin` |
| Zustand der Wallbox, wie OpenEMS ihn liest | http://localhost:8081/status |
| Alles vom OCPP-Server für die Oberfläche (Gerät, Einstellungen, letzte Nachrichten) | http://localhost:8081/wallbox |
| Alle OCPP-Nachrichten | `logs/wattpilot_daten_<Datum>_<Uhrzeit>.csv` (je Serverstart eine Datei) |

### Ladevorgänge und PV-Aufteilung

Unter „Ladevorgänge“ zeigt `web/index.html` die letzten 50 OCPP-Transaktionen des lokalen Servers an. Neue Ladevorgänge werden in `logs/charging_sessions.sqlite3` gespeichert und bleiben nach einem Neustart erhalten. Alte CSV-Dateien werden nicht importiert. Die OpenEMS-Verlaufskurven und die Ladeeinstellungen bleiben unverändert.

- **Geladen** ist die Differenz zwischen Start- und Endzählerstand, sofern beide gültig sind. Ohne bestätigtes Ende bleibt ein unterbrochener Vorgang als solcher markiert.
- **PV/Netz geschätzt:** Der Python-Server liest den simulierten Zähler `meter1/ActivePower` von OpenEMS nur lesend aus. Zwischen zwei gültigen OCPP-Messpunkten wird das Zählerdelta anhand des PV-Anteils an der gemessenen Ladeleistung aufgeteilt. Die Berechnung setzt voraus, dass keine weiteren Lasten und kein Speicher beteiligt sind.
- **Abdeckung:** Zeitanteil mit gültigen Intervallen. PV-Werte müssen innerhalb von 5 s zum Wallbox-Zeitstempel liegen; Intervalle über 75 s werden nicht aufgeteilt. Nicht zuordenbare Energie wird separat ausgewiesen und nicht als Netzbezug gezählt.

Die Session-API `GET http://127.0.0.1:8081/sessions` ist nur lokal verfügbar. Falls OpenEMS anders erreichbar konfiguriert ist, können `OPENEMS_PV_WS` (Standard `ws://127.0.0.1:8075`) und `OPENEMS_PV_PASSWORD` (standardmäßig der OpenEMS-Gastzugang `user`) gesetzt werden. Tests im Ordner `Python_OCPP_Test`: `python -m unittest discover -v`.

## Einstellen

Unter **Ladung steuern** in der eigenen Oberfläche stehen zwei OpenEMS-Modi zur Verfügung:

- **Sofortladen (`FORCE_CHARGE`):** lädt bei Freigabe mit der gewählten Leistung pro aktiver Phase, soweit Fahrzeug und Wallbox sie zulassen. Der Standardwert ist 2.300 W je Phase (10 A bei 230 V).
- **PV-unterstützt (`EXCESS_POWER`):** richtet sich nach dem verfügbaren PV-Überschuss, lädt bei Freigabe aber mindestens mit der eingestellten Gesamtleistung (für diesen einphasigen Aufbau mindestens 1.380 W). Das Netz ergänzt die fehlende Leistung – auch bei 0 W PV. Das ist kein reines Überschussladen.

**Übernehmen** ändert die Konfiguration in OpenEMS. Ob die Wallbox ein daraufhin gesendetes Profil annimmt und was das Fahrzeug tatsächlich zieht, steht separat im Bereich **Wallbox (OCPP)**. Ein manueller Grenzwert oder eine manuelle Pause hat Vorrang, bis **Automatik (OpenEMS)** gewählt wird. Die UI-Logik lässt sich mit `node --test test_charging_modes.cjs` prüfen (Node.js nur für diesen Test erforderlich).

### Zielladen bis Abfahrt (Simulationsmodus)

1. Nach Beginn einer Simulatorladung **Zusätzlich laden [kWh]** und die Abfahrtszeit eingeben. Das Ziel zählt ab Start des Plans; zuvor geladene Energie zählt nicht dazu.
2. Eine Testprognose eingeben, etwa `0:0, 30:800, 60:0`: ab Start 0 W, ab Minute 30 800 W, ab Minute 60 wieder 0 W. Die Prognose ist ein Planungsinput, keine Änderung der aktuellen PV-Simulation.
3. **Plan starten**. Der Plan kann auf bessere PV-Fenster warten, solange die Zeit bei der konfigurierten Sofortladeleistung noch ausreicht. Sonst lädt er jetzt, bei Bedarf aus dem Netz. Die Zielerreichung basiert auf OCPP-Zählerwerten; die erreichbare Energiemenge bleibt eine Schätzung.
4. Nach Erreichen des Mindestziels bleibt das Laden freigegeben, solange das Fahrzeug Strom annimmt. Ein manuelles OCPP-Limit hat weiterhin Vorrang. **Plan aufheben** stellt die vorherigen Einstellungen des OpenEMS-Controllers wieder her.

Der Prototyp braucht eine geöffnete, aktive Dashboard-Seite und speichert den Plan nicht. Steht die letzte Vorgabe auf Pause, wird sie beim Schließen oder Neuladen **nicht** automatisch aufgehoben. Vorher **Plan aufheben** wählen; nach einem unbeabsichtigten Abbruch kann **Laden erlaubt → ja → Übernehmen** die Freigabe wiederherstellen. Kein Einsatz mit der physischen Wattpilot. Der reproduzierbare A/B-Test vergleicht Netzenergie bei Erreichen desselben Mindestziels: `node --test test_departure_planner.cjs`.

| Was | Wo |
|---|---|
| Ladestrom direkt begrenzen (hat Vorrang vor OpenEMS) | Weboberfläche, Bereich „Wallbox (OCPP)“: Schieberegler 6–16 A, „Pause“, „Automatik (OpenEMS)“ |
| Ladeleistung, die OpenEMS vorgibt | `openems/config/Controller/Evcs/ctrlEvcs0.config`: `forceChargeMinPower` (W pro Phase, 2300 = 10 A) |
| PV-Leistung | `openems/config/Simulator/Datasource/Single/Direct/datasource0.config`: `values` |
| Messintervall der Wallbox (`MeterValueSampleInterval`) | `METER_VALUE_SAMPLE_INTERVAL` oben in `OCPP.py` (derzeit 10 s); wird bei jeder Anmeldung per `ChangeConfiguration` gesetzt |
| Ladedauer | zweites Argument von `client.py` (Minuten) |
| Fahrzeug, Spannung, Takt | Konstanten oben in `client.py` |

OpenEMS liest `openems/config` nur beim Start. Nach Änderungen OpenEMS neu starten. Alternativ in der OpenEMS-Konfiguration (Port 8080) ändern, das wirkt sofort.

## Beenden

In jedem Fenster `Strg+C`. Der Client sendet dabei noch `StopTransaction`.

## Zeitverhalten

- Die Wallbox sendet Messwerte alle 60 s, Statusänderungen sofort.
- OpenEMS fragt den Server alle 10 s ab.
- Ein neues Limit wirkt in der Wallbox nach höchstens 30 s.
