# Kapitel 5 „Umsetzung“: Gliederung, Inhalte und Aufteilung

Stand: 15.12.2026. Grundlage sind der Code in `Python_OCPP_Test/`, die Pläne in `docs/`, die Gliederung in `Bachelorarbeit_1.docx` und die geplante Containerisierung.

## 1. Was an der bisherigen Gliederung nicht mehr passt

| Punkt | Problem | Vorschlag |
|---|---|---|
| 5.4 „Datenfluss und Steuerungslogik“ | Die Regelung (Lademodi, Zeitplan, Fallback, Zielladen) läuft nicht in OpenEMS, sondern in `regler.py`. Sie ist der umfangreichste eigene Teil und ginge als Unterpunkt von „Anbindung an OpenEMS“ unter. | Eigenes Unterkapitel „Lademanagement und Regelung“. 5.4 beschreibt nur noch den Datenweg zu OpenEMS. |
| 5.3 „… Ladevorgängen und Lasten“ | Simuliert werden Wallbox/Fahrzeug (`client.py`) und PV (fester Wert 500 W). Der Netzbezug wird nur berechnet (Wallbox − PV), Haushaltslasten gibt es nicht. | Entweder „Lasten“ aus der Überschrift streichen oder in OpenEMS noch einen simulierten Verbraucher anlegen. |
| 5.5 Containerisierung vor 5.6 GUI | Die Container verpacken alles, auch die Oberfläche. Wer 5.5 liest, kennt die GUI noch nicht. | Containerisierung ans Ende (5.7). |
| 5.1 Hardware-Setup | Steht in der Word-Datei, fehlt in deiner Liste. | Behalten. Dazu gehören auch WLAN, `CentralSystemAddress` und Firewall. |
| Ladevorgänge (`charging_sessions.py`, SQLite) | Kommt in keiner Überschrift vor. | In 5.5 (Auswertung der Ladevorgänge). |
| Betriebsarten (Simulation, Echtbetrieb, anderes OpenEMS über `.env`) | Kommt nicht vor. | In 5.7. Die Start-Skripte werden durch Docker Compose ersetzt, dort passt der Vergleich. |
| Sicherheit (keine Anmeldung am Port 8081, siehe `docs/TODO.md`) | Kommt nicht vor. | Kurz in 5.7 (welche Ports offen sein müssen) und als Einschränkung in 6.4 Diskussion. |
| Unit-Tests | Gehören nicht in die Umsetzung. | Kapitel 6.1/6.2. |

Außerhalb von Kapitel 5:

- **Kapitel 2** hat keinen Theorieabschnitt zu Containern, obwohl unter `Theorie/Docker_Quellen/` drei Quellen liegen. Vorschlag: 2.5 „Containervirtualisierung (Docker)“.
- **Kapitel 3.2 Gesamtarchitektur** ist der richtige Ort für den Variantenvergleich aus `docs/PLAN.md` (Modbus, MQTT, REST, eigener Java-Baustein, OpenEMS-eigener OCPP-Server) und die Begründung, warum der Python-Server dazwischen bleibt und OpenEMS ihn über die go-e-Schnittstelle liest. In 5.4 steht dann nur noch, wie es gebaut ist.
- **Kapitel 3.3 Konzeption der GUI**: Hier passt `docs/wattpilot_weboberflaeche_anforderungen.md` (Vergleich mit der Solar.wattpilot-App, was übernommen wird, was in der App bleibt).
- **Kapitel 4** ergänzen: OpenEMS Edge 2026.11.0, Java 21, Python-Bibliotheken `ocpp` und `websockets`, SQLite, Chart.js, Docker-/Compose-Version.

## 2. Vorgeschlagene Gliederung von Kapitel 5

```
5   Umsetzung
5.1 Hardware-Setup und Inbetriebnahme der Wattpilot
5.2 OCPP-Server: Kommunikation zwischen Wallbox und Server
5.3 Simulation und virtuelle Komponenten
5.4 Anbindung an OpenEMS
5.5 Lademanagement und Regelung
5.6 Realisierung der Benutzeroberfläche
5.7 Containerisierung und Betrieb
```

## 3. Inhalt der einzelnen Unterkapitel

Die Seitenzahlen sind Schätzungen für die Aufteilung, keine Vorgabe.

### 5.1 Hardware-Setup und Inbetriebnahme der Wattpilot (ca. 3 Seiten)

Muss rein:
- Montage und Anschluss der Fronius Wattpilot Flex C6 (Strom, Netzwerk), Foto oder Skizze.
- Inbetriebnahme über die Solar.wattpilot-App, Firmware-Stand (43.4 beim Mitschnitt am 26.08.2026).
- OCPP in der Box aktivieren: `CentralSystemAddress` (`ws://<Server-IP>:9000/<ID>`), gleiches Netz, Windows-Firewall für Port 9000.
- Netzaufbau als Abbildung: Wallbox, Router (192.168.88.1), Rechner mit Server und OpenEMS.

Kann rein:
- Was die Wattpilot über OCPP nicht kann (Funktionen, die in der App bleiben).

### 5.2 OCPP-Server: Kommunikation zwischen Wallbox und Server (ca. 6 Seiten)

Muss rein:
- Rolle von `OCPP.py` als Central System, OCPP 1.6J über WebSocket auf Port 9000, Bibliotheken `ocpp` und `websockets`.
- Ablauf einer Verbindung als Sequenzdiagramm: BootNotification, StatusNotification, StartTransaction, MeterValues, Heartbeat, StopTransaction.
- Auswertung der MeterValues nach Messgröße und Phase (nicht nach Reihenfolge), Tabelle der Messgrößen aus dem Mitschnitt.
- Zwischenspeicher mit dem aktuellen Zustand der Wallbox; der OCPP-Teil kennt OpenEMS nicht.
- Steuerung zurück zur Wallbox: `SetChargingProfile` mit TxDefaultProfile, `ChangeConfiguration` für `MeterValueSampleInterval` (10 s) bei jeder Anmeldung.
- Protokollierung jeder Nachricht in eine CSV-Datei je Serverstart.
- Sonderfälle: Korrektur der Uhrzeit, wenn die Wallbox-Uhr vorgeht; wiederholte oder verspätete Start-/Stopp-Meldungen; Fortsetzen eines Ladevorgangs nach Neustart des Servers.

Kann rein:
- Kurzer Codeausschnitt eines Handlers (z. B. `on_meter_values`) als Listing.

### 5.3 Simulation und virtuelle Komponenten (ca. 4 Seiten)

Muss rein:
- Warum simuliert wird (Tests ohne Fahrzeug, wiederholbar, kurze Testdauer).
- `client.py` als Wattpilot-Simulator: Nachrichtenfolge wie die echte Box, Fahrzeugmodell (Strom, Phasen, 230 V, Zählerstand steigt mit P·Δt, Rauschen), Annahme von `SetChargingProfile`.
- Abgleich mit dem Mitschnitt der echten Wattpilot (gleiche Nachrichtenfolge, gleiche Messgrößen, plausible Werte), siehe `docs/CLIENT_BAUPLAN.md` Abschnitt 6.
- Virtuelle Komponenten in OpenEMS: `Simulator.ProductionMeter.Acting` mit fester PV-Leistung aus `datasource0`, `Meter.Virtual.Subtract` für den berechneten Netzbezug.
- Grenzen der Simulation: PV konstant, keine Haushaltslasten, Simulator sendet MeterValues alle 60 s statt 10 s.

### 5.4 Anbindung an OpenEMS (ca. 5 Seiten)

Muss rein:
- Der Server gibt sich gegenüber OpenEMS als go-e-Charger aus (HTTP, Port 8081, `/status`). OpenEMS nutzt dafür den vorhandenen Baustein `Evcs.Goe.ChargerHome`, es war kein eigener Java-Code nötig.
- Zuordnung der OCPP-Werte zu den OpenEMS-Kanälen (Tabelle: Ladeleistung, Energie, Status, Phasen).
- Rückweg: Befehle `amp` und `alw` von OpenEMS werden im Server zu `SetChargingProfile`.
- Die verwendete OpenEMS-Konfiguration (Ordner `openems/config`): `evcs0`, `ctrlEvcs0`, Websocket-API (Port 8075), Rrd4j für den Verlauf, aWATTar-Strompreis, Open-Meteo und PV-Prognose (`predictor0`).
- Datenfluss als Abbildung: Wallbox → OCPP-Server → OpenEMS → Oberfläche, mit Takten (Wallbox 10 s, OpenEMS fragt alle 10 s, Regler 5 s).
- Echte Messgeräte (Fronius über Modbus TCP, OpenDTU, Shelly) und eigene Konfiguration `config-echt`. Ehrlich angeben, dass das noch nicht an echter Hardware getestet ist (falls es bis zur Abgabe so bleibt).

Kann rein:
- Anbindung an ein anderes OpenEMS über `.env`.
- `check_openems.py` als Prüfwerkzeug.
- Protokollierung von Änderungen an der OpenEMS-Konfiguration.

### 5.5 Lademanagement und Regelung (ca. 7 Seiten)

Muss rein:
- Entscheidung, die Regelung in `regler.py` statt in einem OpenEMS-Controller umzusetzen, mit Begründung. Der Controller `ctrlEvcs0` wirkt nur noch im Modus „OpenEMS“.
- Die fünf Lademodi (PV-optimiert, Sofortladen, Eco, Zielladen, OpenEMS) mit Regel je Modus, gut als Tabelle oder Ablaufdiagramm.
- Zielladen genauer: Berechnung des spätesten Startzeitpunkts, Einfluss der PV-Prognose.
- Hysterese/Startschwelle (z. B. Eco 1400 W bei einer 800-W-Anlage).
- Pause als 0 A (Ladevorgang bleibt offen), Zeitplan.
- Fallback-Strom, wenn 60 s keine Daten von OpenEMS kommen; Verhalten, wenn der Server ausfällt (Wallbox behält das letzte Profil, noch an der Box zu prüfen).
- Meldungen (Ziel nicht erreichbar, Abfahrt verpasst).
- Ladevorgänge in SQLite (`charging_sessions.py`): Energie je Ladevorgang, Aufteilung in PV und Netz als Schätzung zwischen zwei Messpunkten, „ohne Zuordnung“.

Kann rein:
- Was bewusst fehlt: Preisgrenze im Eco-Modus, Phasenumschaltung (mit einphasigem Fahrzeug nicht testbar).

### 5.6 Realisierung der Benutzeroberfläche (ca. 5 Seiten)

Muss rein:
- Entscheidung für eine eigene Oberfläche (`web/index.html`) statt einer Erweiterung der OpenEMS-UI, mit Begründung.
- Zwei Datenquellen: OpenEMS über Websocket JSON-RPC (Port 8075) für die Hauptdaten, der OCPP-Server (`/wallbox`, `/settings`, `/history`, `/sessions`) für alles, was OpenEMS nicht kennt.
- Die Reiter Übersicht, Laden, Verlauf, Wallbox, Verbindung mit je einem Screenshot.
- Speichern der Einstellungen (`logs/einstellungen.json`), Start/Pause, Diagramme mit Chart.js.
- Anzeige von Strompreis und PV-Prognose; Standortfreigabe, auf ca. 1 km gerundet an Open-Meteo.
- Rückbezug auf die Anforderungen aus 3.3: was umgesetzt ist, was nicht.

### 5.7 Containerisierung und Betrieb (ca. 6 Seiten)

Noch umzusetzen. Muss rein:
- Welche Dienste in welchen Container kommen: OCPP-Server mit Regler (Python), OpenEMS Edge (Java 21, `openems-edge.jar`), Oberfläche (statische Dateien, z. B. über nginx). Die OpenEMS-UI nur, falls sie bleibt.
- Dockerfiles (Basis-Image, Abhängigkeiten, Startbefehl) als Listing, nur die wichtigen Zeilen.
- `docker-compose.yml`: Dienste, Ports (9000, 8081, 8075, ggf. 8080 und 4200), Abhängigkeiten und Startreihenfolge (OpenEMS braucht 1 bis 3 Minuten).
- Volumes für dauerhafte Daten: `logs/` (CSV, SQLite, Einstellungen) und `openems/config`.
- Netzwerk: Die echte Wallbox muss Port 9000 vom LAN aus erreichen; die Container müssen sich untereinander über Dienstnamen statt `localhost` finden (Adressen in `OCPP.py`, `evcs0` und der Oberfläche anpassen).
- Konfiguration über `.env` bzw. Umgebungsvariablen statt der Parameter von `start.ps1`; Simulation und Echtbetrieb als eigene Compose-Profile oder Dateien.
- Vergleich vorher/nachher: drei PowerShell-Skripte unter Windows gegenüber einem `docker compose up`.
- Sicherheit: welche Ports nach außen offen sind, keine Anmeldung am OCPP-Server.

Die Messungen dazu (Speicher, CPU, Startzeit, Image-Größe) gehören in 6.3, nicht hierher.

## 4. Aufteilung auf zwei Personen

Geschätzter Umfang von Kapitel 5: ca. 36 Seiten. Die Aufteilung folgt zwei Strängen, damit jede Person ihre Unterkapitel von der Theorie bis zum Test durchzieht und die Übergänge innerhalb eines Strangs von derselben Person stammen.

- **Strang A: Protokoll, Regelung, Oberfläche.** Alles, was im Python-Server und in der Weboberfläche passiert.
- **Strang B: Infrastruktur und Integration.** Hardware, Simulation, OpenEMS und Container.

### Kapitel 5

| Unterkapitel | Seiten | Person |
|---|---|---|
| 5.1 Hardware-Setup | 3 | Alex |
| 5.2 OCPP-Server | 6 | Alex |
| 5.3 Simulation | 4 | Susi |
| 5.4 Anbindung an OpenEMS | 5 | Susi |
| 5.5 Lademanagement und Regelung | 7 | Alex |
| 5.6 Benutzeroberfläche | 5 | Susi |
| 5.7 Containerisierung und Betrieb | 6 | Susi oder ALex |
| **Summe** | | **A: 18, B: 18** |


Strang A hat in Kapitel 5 die Teile mit mehr Logik, Strang B dafür die größeren Theorieteile (2.3, 2.5), den Architekturvergleich und die noch ausstehende Containerisierung samt Messungen. Damit liegen beide in Summe ungefähr gleich.

### Hinweise zur Aufteilung

- Wer ein Unterkapitel schreibt, sollte den zugehörigen Code kennen. Für Teile, die die andere Person gebaut hat, vorher eine kurze gemeinsame Durchsicht des Codes einplanen.
- Bei der FH nachfragen, ob bei einer Arbeit zu zweit jedes Kapitel einer Person zugeordnet werden muss (z. B. Vermerk unter der Überschrift oder Tabelle im Anhang).
- Abbildungen, die mehrere Kapitel brauchen (Gesamtarchitektur, Datenfluss, Sequenzdiagramm), einmal gemeinsam festlegen und dann nur verweisen, damit Begriffe und Portnummern überall gleich sind.
- Begriffe vorher abstimmen, z. B. „OCPP-Server“ (nicht abwechselnd „Backend“, „Broker“, „Central System“), „Wallbox“ statt „Ladestation“.
