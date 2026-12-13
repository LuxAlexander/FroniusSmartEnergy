# Wattpilot-Simulator, OCPP-Server und OpenEMS

```
client.py ──OCPP 1.6──► OCPP.py ──HTTP (go-e-Format)──► OpenEMS Edge 2026.11.0 ──► OpenEMS-UI
(Wallbox)   Port 9000             Port 8081               Port 8075 / 8080          Port 4200
```

- `client.py` simuliert die Fronius Wattpilot Flex (später ersetzt durch die echte Box).
- `OCPP.py` ist der OCPP-Server. Er schreibt alles in `logs/`, gibt den Zustand an OpenEMS weiter und schickt den Ladestrom als `SetChargingProfile` an die Wallbox.
- `regler.py` bestimmt den Ladestrom (Lademodi, Zeitplan, Fallback) und speichert den Verlauf. PV und Netz liest er aus OpenEMS.
- `charging_sessions.py` speichert die Ladevorgänge in `logs/charging_sessions.sqlite3` (aus dem Branch `feature/charging-sessions`).
- In der Simulation ist die PV fest 500 W, der Netzbezug wird als Wallbox − PV berechnet.

## Voraussetzungen

- Python 3 mit `pip install ocpp websockets`
- Java 21 oder neuer

## Starten

### Echtbetrieb (echte Wallbox, keine Simulatoren)

```powershell
.\start.ps1                                          # noch ohne PV-Messung
.\start.ps1 -Pv fronius -PvIp <IP>                   # oder: opendtu, shelly (Plus Plug S)
.\start.ps1 -Netz fronius -NetzIp <IP>               # oder: shelly (Pro 3EM), berechnet
```

`start.ps1` startet OCPP-Server, OpenEMS und Weboberfläche. OpenEMS bekommt eine eigene Konfiguration ohne Simulator (`openems/config-echt`). Angegebene Geräte bleiben darin gespeichert. Die Daten liegen getrennt von der Simulation in `logs/echt`. Andere Messgeräte lassen sich in der OpenEMS-Konfiguration (Port 8080) anlegen. Für Fronius muss Modbus TCP am Wechselrichter aktiviert sein. Die Geräteanbindung ist noch nicht an echter Hardware getestet.

### Simulation

**Alles auf einmal** (im Ordner `Python_OCPP_Test`):

```powershell
.\start_all.ps1              # Ladevorgang 15 Minuten
.\start_all.ps1 -Minuten 60  # andere Ladedauer
.\start_all.ps1 -Echt        # echte Wattpilot, aber mit simulierter PV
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

Beim ersten Start lädt `openems/start.ps1` OpenEMS (`openems-edge.jar`) und die UI herunter.

Die eigene Weboberfläche (Schritt 4) braucht keinen eigenen Server: `web\index.html` einfach im Browser öffnen. Sie verbindet sich mit OpenEMS (`localhost:8075`, Passwort `owner`) und mit dem OCPP-Server (`localhost:8081`). Beide Adressen sind im Reiter „Verbindung“ änderbar. Für die Diagramme braucht der Browser Internet (Chart.js wird nachgeladen).

## Strompreis und PV-Prognose (aus OpenEMS)

Beides wird nur angezeigt (Reiter „Übersicht“), die Regelung ändert sich dadurch nicht. Fehlt ein Wert, steht dort „nicht verfügbar“.

- **Strompreis:** OpenEMS holt den stündlichen Börsenpreis von aWATTar Österreich (`TimeOfUseTariff.Awattar`). Braucht Internet.
- **PV-Prognose:** In der Weboberfläche unter „Verbindung“ → „Meinen Standort verwenden“ klicken und den Zugriff erlauben (Passwort `owner`). Die auf etwa 1 km gerundeten Koordinaten gehen an Open-Meteo. Die Prognose braucht eine PV-Messung; Werte erscheinen erst, wenn OpenEMS genug Messdaten zum Trainieren gesammelt hat.

## Anderes OpenEMS anbinden (noch nicht getestet)

1. Im anderen OpenEMS die Komponente `Evcs.Goe.ChargerHome` anlegen, `ip` = `<IP des Rechners mit OCPP.py>:8081`. Port 8081 in der Firewall freigeben.
2. In `.env` (Vorlage `.env.example`) `OPENEMS_IP`, `OPENEMS_PORT` und `OPENEMS_PASSWORD` eintragen, bei abweichenden IDs auch `OPENEMS_EVCS` und `OPENEMS_EDGE`.
3. `.\start.ps1` starten. Server und Oberfläche verwenden die Werte aus `.env`, das lokale OpenEMS startet nicht. Ist `OPENEMS_IP` leer, läuft alles lokal. `start_all.ps1` (Simulation) ignoriert die Datei.

Gedacht für den direkten Zugriff auf eine OpenEMS Edge, nicht über ein OpenEMS Backend. Der OCPP-Server hat keine Anmeldung: Wer ihn im Netz erreicht, kann die Ladeeinstellungen ändern.

## Ansehen

| Was | Adresse |
|---|---|
| **Eigene Weboberfläche** (Übersicht, Laden, Verlauf, Wallbox, Verbindung) | `web/index.html` im Browser öffnen |
| OpenEMS-UI (Energiemonitor, Ladestation) | http://localhost:4200, Passwort `user` |
| OpenEMS-Konfiguration | http://localhost:8080/system/console/configMgr, `admin` / `admin` |
| Zustand der Wallbox, wie OpenEMS ihn liest | http://localhost:8081/status |
| Alles vom OCPP-Server für die Oberfläche (Gerät, Einstellungen, letzte Nachrichten) | http://localhost:8081/wallbox |
| Alle OCPP-Nachrichten | `logs/wattpilot_daten_<Datum>_<Uhrzeit>.csv` (je Serverstart eine Datei) |

## Einstellen

| Was | Wo |
|---|---|
| Lademodus, Strom, Zeitplan, Regelparameter | Weboberfläche, Reiter „Laden“ (gespeichert in `logs/einstellungen.json`) |
| Start / Pause | Weboberfläche, Reiter „Übersicht“ (Pause = 0 A, Ladevorgang bleibt offen) |
| Ladeleistung, die OpenEMS vorgibt (nur Modus „OpenEMS“) | Weboberfläche, Modus „OpenEMS“, bzw. `ctrlEvcs0.config` |
| PV-Leistung | `openems/config/Simulator/Datasource/Single/Direct/datasource0.config`: `values` |
| Messintervall der Wallbox (`MeterValueSampleInterval`) | `METER_VALUE_SAMPLE_INTERVAL` oben in `OCPP.py` (derzeit 10 s); wird bei jeder Anmeldung per `ChangeConfiguration` gesetzt |
| Ladedauer | zweites Argument von `client.py` (Minuten) |
| Fahrzeug, Spannung, Takt | Konstanten oben in `client.py` |

OpenEMS liest `openems/config` nur beim Start. Nach Änderungen OpenEMS neu starten. Alternativ in der OpenEMS-Konfiguration (Port 8080) ändern, das wirkt sofort.

## Beenden

In jedem Fenster `Strg+C`. Der Client sendet dabei noch `StopTransaction`.

## Lademodi

| Modus | Verhalten |
|---|---|
| PV-optimiert (Standard) | mindestens 6 A, mehr sobald die PV reicht |
| Sofortladen | fester Strom |
| Eco | nur bei PV-Überschuss über der Startschwelle. Die Voreinstellung 1400 W liegt über den 800 W der Anlage; zum Testen senken |
| Zielladen | spätestens so früh mit Maximalstrom, dass das Ziel bis zur Abfahrt erreicht ist, davor wie Eco. Mit PV-Prognose lädt es schon früher, sobald später nicht mehr genug sonnigere Zeit bleibt |
| OpenEMS | Vorgabe des OpenEMS-Controllers |

Pause und Zeitplan gelten in allen Modi. Kommen 60 s lang keine Daten von OpenEMS, gilt der Fallback-Strom (nicht bei Sofortladen). Fällt der OCPP-Server selbst aus, behält die Wallbox voraussichtlich das letzte Profil (an der echten Box noch zu prüfen).

Noch nicht umgesetzt: Preisgrenze im Eco-Modus (braucht eine Preis-API) und Phasenumschaltung (mit einphasigem Fahrzeug nicht testbar).

Mit „danach weiterladen“ wird nach verpasster Abfahrtszeit voll bis zum Ziel geladen, sonst pausiert die Wallbox. Meldungen lassen sich wegklicken, verschwinden nach 2 Minuten und stehen als `Meldung` im CSV-Log. Dort landen auch alle Änderungen an der OpenEMS-Konfiguration (`OpenEMS geändert: …`), egal ob aus der eigenen Oberfläche, der OpenEMS-UI oder der Konfigurationsseite. Änderungen, während der OCPP-Server nicht läuft, werden nicht erfasst. Geht die Uhr der Wallbox vor, korrigiert der Server die Zeiten.

Eine rote Meldung erscheint, wenn das Ladeziel nicht mehr erreichbar ist, bei der Abfahrt nicht erreicht war oder der Ladevorgang vorher endet. Die PV-Prognose wird von Hand eingegeben (`Uhrzeit=Watt`, gilt jeden Tag bis zum nächsten Eintrag).

## Ladevorgänge

Ein laufender Ladevorgang wird nach einem Neustart des Servers mit dem nächsten Messwert fortgesetzt. Wiederholte oder verspätete Start- und Stopp-Meldungen ändern nichts. Die Aufteilung in PV und Netz ist eine Schätzung zwischen zwei Messpunkten; Energie ohne passenden PV- und Messwert (innerhalb von 5 s) steht unter „ohne Zuordnung“.

## Tests

```powershell
python -m unittest discover -v
```

Die Tests brauchen keine laufenden Server und schreiben nicht in `logs/`.

## Zeitverhalten

- Der Server regelt alle 5 s.
- Die echte Wallbox sendet Messwerte alle 10 s (Simulator: 60 s), Statusänderungen sofort.
- OpenEMS fragt den Server alle 10 s ab.
- Ein neues Limit wirkt im Simulator nach höchstens 30 s.
