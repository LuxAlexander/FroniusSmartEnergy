# Architektur und UML-Diagramme (`feature/docker-hardening`)

Diese Datei dokumentiert die System-, Klassen-, Sequenz- und Zustandsarchitektur des Lademanagementsystems in Mermaid-Syntax (direkt in GitHub, VS Code und Obsidian renderbar, und als Vorlage für die Abbildungen in Kapitel 3.2, 5.2, 5.4, 5.5 und 5.7 der Bachelorarbeit).

> **Hinweis zur Evidenz:** Die Diagramme bilden den Stand auf dem Branch `feature/docker-hardening` ab. Simulierte Komponenten und reale Hardware sind ausdrücklich getrennt gekennzeichnet.

---

## 1. System- und Container-Deployment-Diagramm

```mermaid
flowchart TB
    subgraph LAN["Lokales Netzwerk / Labor-WLAN"]
        WB["Fronius Wattpilot Flex C6\n(reale Wallbox)"]
        Browser["Browser\n(Nutzer*innen)"]
        ExtEMS["Optional: externes OpenEMS Edge\n(docker-compose.external-ems.yml)"]
        Meters["Optional: echte Messgeräte\n(Fronius Modbus TCP / OpenDTU / Shelly)"]
    end

    subgraph ExtAPI["Externe Dienste (Internet)"]
        Awattar["aWATTar API\n(Börsenstrompreis)"]
        OpenMeteo["Open-Meteo API\n(Wetter / PV-Prognose)"]
    end

    subgraph DockerHost["Docker Compose Host (internes Bridge-Netz)"]
        subgraph WebC["Container: web (nginx:alpine)"]
            Nginx["Reverse Proxy + Statische GUI\n(web/index.html + lokales Chart.js)\nErlaubt: /api/{wallbox,settings,history,sessions,dismiss}, /ws\nSperrt: /api/mqtt, /api/status (HTTP 403)"]
        end

        subgraph OcppC["Container: ocpp-server (python:3.12-slim)"]
            OCPP["OCPP.py\nCentral System (OCPP 1.6J, :9000)\ngo-e-HTTP-Adapter & Web-API (:8081)"]
            Regler["regler.py\nLademodi, Zeitplan, Fallback,\n24-h-Verlauf (verlauf.jsonl)"]
            Store["charging_sessions.py\nSQLite (charging_sessions.sqlite3)"]
        end

        subgraph EmsC["Container: openems-edge (eclipse-temurin:21-jre)"]
            OpenEMS["OpenEMS Edge 2026.11.0\nEvcs.Goe.ChargerHome (evcs0)\nController.Evcs (ctrlEvcs0)\nRrd4j, Awattar, OpenMeteo, LinearModel"]
        end

        subgraph SimC["Optional: Container simulator (--file docker-compose.sim.yml)"]
            Sim["client.py\nWattpilot-Simulator (TESTCP01)"]
        end

        subgraph UiC["Optional: Container openems-ui (--profile openems-ui)"]
            OUI["OpenEMS-UI 2026.11.0\n(nginx:alpine, :4200)"]
        end

        VolLogs[("Volume: logs/echt oder logs/sim\nCSV, control_metrics.csv,\nSQLite, einstellungen.json, verlauf.jsonl")]
        VolCfg[("Volume: openems/config-docker-*")]
        VolData[("Volume: openems/data-docker-*")]
    end

    WB -- "OCPP 1.6J / WebSocket (:9000)" --> OCPP
    Sim -. "OCPP 1.6J / WebSocket (:9000)" .-> OCPP
    Browser -- "HTTP (:8088)" --> Nginx
    Browser -. "HTTP (:4200, optional)" .-> OUI
    Browser -. "HTTP (:8080, ConfigMgr)" .-> OpenEMS

    Nginx -- "HTTP intern (:8081)\nnur Freigabeliste" --> OCPP
    Nginx -- "WebSocket JSON-RPC (/ws -> :8075)" --> OpenEMS
    OUI -. "WebSocket (:8075)" .-> OpenEMS

    OpenEMS -- "HTTP /status & /mqtt\n(intern :8081)" --> OCPP
    OCPP -- "WebSocket JSON-RPC (:8075)\nsubscribeChannels + getEdgeConfig" --> OpenEMS
    ExtEMS -. "HTTP /status & /mqtt (:8081)\nALLOW_GOE_IPS" .-> OCPP
    Meters -. "Modbus TCP / HTTP" .-> OpenEMS

    OpenEMS -- "HTTPS" --> Awattar
    OpenEMS -- "HTTPS" --> OpenMeteo

    OCPP <--> Regler
    OCPP <--> Store
    OCPP --> VolLogs
    Regler --> VolLogs
    Store --> VolLogs
    OpenEMS <--> VolCfg
    OpenEMS <--> VolData
```

---

## 2. Klassen- und Moduldiagramm (`Python_OCPP_Test/`)

```mermaid
classDiagram
    class WattpilotChargePoint {
        +int clock_ahead
        +bool booted
        +box_time(timestamp) str
        +on_boot_notification(vendor, model, kwargs)
        +after_boot_notification(kwargs)
        +change_configuration(key, value)
        +read_configuration()
        +on_heartbeat()
        +on_status_notification(connector_id, error_code, status)
        +on_authorize(id_tag)
        +on_start_transaction(connector_id, id_tag, meter_start, timestamp)
        +on_stop_transaction(meter_stop, timestamp, transaction_id)
        +on_meter_values(connector_id, meter_value, transaction_id)
    }

    class OcppServerAdapter {
        +dict STATE
        +dict LAST_PROFILE
        +dict _PENDING_METRIC
        +update_state(sample) bool
        +goe_status() dict
        +send_limit(limit_a)
        +handle_goe_command(path) bool
        +_goe_ip_allowed(peer_ip) bool
        +goe_http(reader, writer)
        +log_control_metric(kwargs)
        +control_loop()
    }

    class Regler {
        +dict settings
        +dict ems
        +datetime ems_time
        +int target
        +str reason
        +deque samples
        +read_openems()
        +ems_ok(now) bool
        +values(now) tuple
        +update_settings(changes) str
        +decide(now, openems_limit, session_wh) tuple
        +surplus_charging(now) tuple
        +trip(now, session_wh) tuple
        +check_target(now, session_wh)
        +tick(now, state, openems_limit, session_wh) int
        +prune_history_file()
        +history(span_min) list
    }

    class SessionStore {
        +Connection db
        +start(station, connector, timestamp, meter_start) tuple
        +stop(station, transaction_id, timestamp, meter_stop) bool
        +interrupt(station)
        +resume(station, transaction_id) int
        +add_sample(station, connector, transaction_id, sampled_at, samples, pv)
        +solar_split(transaction_id, start, end, meter_start, meter_stop) dict
        +get(transaction_id) dict
        +recent(limit) list
    }

    class WallboxSimulator {
        +float limit_a
        +float i_off
        +float energy
        +int sample_interval
        +on_set_charging_profile(connector_id, cs_charging_profiles)
        +on_get_configuration(key)
        +on_change_configuration(key, value)
        +on_clear_charging_profile()
        +measure(dt) list
        +status(connector, status)
        +meter_values(tid, values)
    }

    OcppServerAdapter "1" *-- "1" Regler : regelt alle 5 s
    OcppServerAdapter "1" *-- "1" SessionStore : speichert Ladevorgänge
    OcppServerAdapter "1" o-- "*" WattpilotChargePoint : verwaltet Verbindungen
    WattpilotChargePoint ..> SessionStore : start / stop / add_sample / resume
    WattpilotChargePoint ..> Regler : solar_at / session_started / session_ended
    WallboxSimulator ..> WattpilotChargePoint : OCPP 1.6J über WebSocket
```

---

## 3. Sequenzdiagramm: OCPP-Anmeldung, Regelung und Latenzmessung

```mermaid
sequenceDiagram
    autonumber
    participant WB as Wallbox / Simulator (client.py)
    participant Srv as OCPP-Server (OCPP.py)
    participant Reg as Regler (regler.py)
    participant DB as SessionStore (SQLite)
    participant EMS as OpenEMS Edge
    participant UI as Weboberfläche (nginx + index.html)

    WB->>Srv: BootNotification.req
    Srv-->>WB: BootNotification.conf (Accepted, interval=30s)
    Srv->>WB: ChangeConfiguration.req (MeterValueSampleInterval=10)
    WB-->>Srv: ChangeConfiguration.conf (Accepted)
    Srv->>WB: GetConfiguration.req
    WB-->>Srv: GetConfiguration.conf (Konfigurationsliste)

    WB->>Srv: StatusNotification.req (Connector 1, Preparing)
    Srv-->>WB: StatusNotification.conf
    WB->>Srv: StartTransaction.req (meterStart)
    Srv->>DB: start(...) -> transaction_id
    Srv-->>WB: StartTransaction.conf (Accepted, transaction_id)

    loop Messintervall (10 s)
        WB->>Srv: MeterValues.req (Strom, Leistung, Energie, Current.Offered)
        Srv->>Srv: update_state() + Validierung + last_meter_time setzen
        Srv->>DB: add_sample(power_w, energy_wh, solar_at)
        Srv-->>WB: MeterValues.conf
    end

    loop OpenEMS-Abfrage (alle 10 s)
        EMS->>Srv: GET /status (go-e-Format, intern :8081)
        Srv-->>EMS: JSON (car, amp, pha, eto, dws, nrg)
        EMS-->>Reg: currentData (PV, Netz, evcs0/ActivePower)
    end

    loop Regelschritt (alle 5 s)
        Reg->>Reg: tick() -> Sollstrom (A)
        alt Sollstrom geändert oder Retry nach 30 s
            Srv->>Srv: sent_at & monotonic t0 erfassen
            Srv->>WB: SetChargingProfile.req (TxDefaultProfile, A)
            WB-->>Srv: SetChargingProfile.conf (Accepted)
            Srv->>Srv: ack_at & rtt_ms -> control_metrics.csv (ProfileSent)
        end
    end

    WB->>Srv: Nächste MeterValues.req (mit neuem Current.Offered)
    Srv->>Srv: applied_ms berechnen -> control_metrics.csv (ProfileApplied)

    UI->>Srv: GET /api/wallbox (über nginx Proxy)
    Srv-->>UI: JSON (state, last_meter_time, last_profile mit rtt_ms & applied_ms)
    UI->>Srv: POST /api/settings (JSON-Body)
    Srv-->>UI: HTTP 200 (übernommen oder Fehlermeldung)
```

---

## 4. Zustandsdiagramme: Laderegelung und Ladevorgang (SQLite)

### 4.1 Entscheidungslogik in `regler.py`

```mermaid
stateDiagram-v2
    [*] --> PruefeSperre
    PruefeSperre --> Pausiert_0A: paused == true
    PruefeSperre --> AusserhalbZeitfenster_0A: schedule_on und nicht in_window
    PruefeSperre --> Sofortladen: mode == sofort
    PruefeSperre --> Zielladen: mode == trip
    PruefeSperre --> PruefeOpenEMS: mode in (pv, eco, openems)

    Zielladen --> ZielErreicht_Pause_0A: missing <= 0 und not trip_continue
    Zielladen --> PruefeOpenEMS: missing <= 0 und trip_continue (PV-optimiert)
    Zielladen --> Vollstrom_MaxA: overdue und trip_continue / latest erreicht / Prognose
    Zielladen --> AbfahrtVerpasst_0A: overdue und not trip_continue
    Zielladen --> PruefeOpenEMS: noch Zeit für Überschussladen

    PruefeOpenEMS --> Fallback_A: ems_ok == false (>= 60 s keine Daten)
    PruefeOpenEMS --> PV_Optimiert: mode == pv (mind. 6 A)
    PruefeOpenEMS --> Eco_Ueberschuss: mode == eco oder trip-Warten
    PruefeOpenEMS --> OpenEMS_Vorgabe: mode == openems

    state Eco_Ueberschuss {
        [*] --> Warten_0A
        Warten_0A --> Laden_ClampA: surplus >= start_w und pause >= min_pause_s
        Laden_ClampA --> Warten_0A: surplus < stop_w und laden >= min_charge_s
    }
```

### 4.2 Lebenszyklus eines Ladevorgangs in `charging_sessions.py`

```mermaid
stateDiagram-v2
    [*] --> active: StartTransaction (neu)
    active --> active: MeterValues (add_sample)
    active --> completed: StopTransaction (gültig, started <= ended)
    active --> interrupted: Verbindungsabbruch / Server-Neustart / neuer Start
    interrupted --> active: MeterValues mit letzter transaction_id (resume)
    interrupted --> completed: verspätetes StopTransaction
    completed --> [*]
```
