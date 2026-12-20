"""Regellogik: Lademodi, Zeitplan, Fallback und Verlauf (Ladevorgänge: charging_sessions.py).

OCPP.py ruft tick() regelmäßig auf und schickt das Ergebnis an die Wallbox.
PV, Netz und Ladeleistung kommen per Websocket aus OpenEMS.
"""
import asyncio
import json
import logging
import os
import time
import uuid
from collections import deque
from datetime import datetime, timedelta

import websockets

logger = logging.getLogger("regler")

# Verbindung zu OpenEMS und Speicherort, per Umgebungsvariable änderbar
OPENEMS_URL = os.getenv("OPENEMS_URL", "ws://localhost:8075")
OPENEMS_PASSWORD = os.getenv("OPENEMS_PASSWORD", "user")
OPENEMS_EDGE = os.getenv("OPENEMS_EDGE", "0")
OPENEMS_EVCS = os.getenv("OPENEMS_EVCS", "evcs0")
DATA_DIR = os.getenv("WATTPILOT_DATA", os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs"))

U = 230                  # V je Phase
I_MIN, I_BOX = 6, 16     # A, Grenzen der Wallbox
STALE_S = 60             # s ohne Daten von OpenEMS -> Fallback
SOLAR_MATCH_S = 5        # s Abstand zwischen Messwert der Wallbox und PV-Wert
SAMPLE_S = 10            # s zwischen zwei Verlaufspunkten
MESSAGE_S = 120          # s, danach verschwindet eine Meldung von selbst
CONFIG_S = 10            # s zwischen zwei Abfragen der OpenEMS-Konfiguration

DEFAULTS = {
    "mode": "pv",        # pv | sofort | eco | trip | openems
    "paused": False,
    "current": 10,       # A im Modus "sofort"
    "max_current": 16,   # A, Obergrenze des Anschlusses
    "fallback_current": 6,
    "phases": 1,         # Phasen, mit denen das Fahrzeug lädt
    "start_w": 1400, "stop_w": 1200, "hysteresis_a": 1, "smoothing_s": 60,
    "min_charge_s": 300, "min_pause_s": 300,
    "schedule_on": False,
    "windows": [{"from": "22:00", "to": "06:00", "days": [0, 1, 2, 3, 4, 5, 6]}],   # 0 = Montag
    "trip_unit": "kwh", "trip_target": 10, "trip_consumption": 18,
    "trip_departure": "07:00", "trip_continue": False,
    "trip_forecast": "",   # PV-Prognose für Zielladen, z.B. "08:00=300, 11:00=800, 15:00=0"; leer = ohne
}
LIMITS = {"current": (I_MIN, I_BOX), "max_current": (I_MIN, I_BOX), "fallback_current": (0, I_BOX),
          "phases": (1, 3), "start_w": (0, 11000), "stop_w": (0, 11000), "hysteresis_a": (0, 5),
          "smoothing_s": (0, 600), "min_charge_s": (0, 3600), "min_pause_s": (0, 3600),
          "trip_target": (0, 1000), "trip_consumption": (1, 100)}


def minutes(hhmm):
    h, m = hhmm.split(":")
    if not (0 <= int(h) <= 23 and 0 <= int(m) <= 59):
        raise ValueError(hhmm)
    return int(h) * 60 + int(m)


def in_window(windows, now):
    """True, wenn jetzt in einem Ladefenster liegt. Fenster über Mitternacht zählen zum Starttag."""
    t = now.hour * 60 + now.minute
    for w in windows:
        start, end = minutes(w["from"]), minutes(w["to"])
        today, yesterday = now.weekday() in w["days"], (now.weekday() - 1) % 7 in w["days"]
        if start < end and today and start <= t < end:
            return True
        if start >= end and ((today and t >= start) or (yesterday and t < end)):
            return True
    return False


def parse_forecast(text):
    """"08:00=300, 11:00=800" -> [(Minute des Tages, W)]; ein Wert gilt bis zum nächsten Eintrag."""
    slots = []
    for part in filter(None, (p.strip() for p in text.split(","))):
        clock, watts = part.split("=")
        if float(watts) < 0:
            raise ValueError(part)
        slots.append((minutes(clock.strip()), float(watts)))
    return sorted(slots)


def better_pv_seconds(slots, now, end, limit_w):
    """(Sekunden bis end mit mehr PV als jetzt, PV jetzt) laut Prognose; über limit_w nützt nichts."""
    def pv_at(t):
        past = [w for m, w in slots if m <= t.hour * 60 + t.minute]
        return min(limit_w, past[-1] if past else 0)      # vor dem ersten Eintrag des Tages: 0 W
    current, better, t = pv_at(now), 0, now
    while t < end:
        step = min(end, t.replace(second=0, microsecond=0) + timedelta(minutes=1))
        if pv_at(t) > current:
            better += (step - t).total_seconds()
        t = step
    return better, current


def read_json(name, default):
    try:
        with open(os.path.join(DATA_DIR, name), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def write_json(name, data):
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(os.path.join(DATA_DIR, name), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1)


def config_changes(old, new):
    """Unterschiede zweier OpenEMS-Konfigurationen ({Komponente: {factoryId, properties}}) als Texte."""
    def show(key, value):
        return "***" if any(w in key.lower() for w in ("password", "token", "apikey", "secret")) else json.dumps(value, ensure_ascii=False)
    changes = [f"Komponente {c} angelegt ({new[c].get('factoryId')})" for c in new.keys() - old.keys()]
    changes += [f"Komponente {c} gelöscht" for c in old.keys() - new.keys()]
    for c in sorted(old.keys() & new.keys()):
        a, b = old[c].get("properties", {}), new[c].get("properties", {})
        by = f" (von {b['_lastChangeBy']})" if b.get("_lastChangeBy") else ""
        for key in sorted(a.keys() | b.keys()):
            if not key.startswith("_lastChange") and a.get(key) != b.get(key):
                changes.append(f"{c}.{key}: {show(key, a.get(key))} -> {show(key, b.get(key))}{by}")
    return changes


class Regler:
    def __init__(self):
        self.settings = {**DEFAULTS, **read_json("einstellungen.json", {})}
        self.ems, self.ems_time = {}, None
        self.target, self.reason = None, "startet"
        self.deadline = None                   # Abfahrt, auf die das laufende Ziel zählt
        self.overdue = self.unreachable = False    # Abfahrt vorbei / Ziel nicht mehr schaffbar
        self.message = None                    # angezeigte Meldung: (Nummer, Text, Zeit)
        self.message_nr = 0
        self.log = []                          # noch nicht mitgeloggte Meldungen
        self.ems_config = None                 # zuletzt gelesene Konfiguration von OpenEMS
        self.recent = deque()                  # (Zeit, PV, Überschuss) für die Glättung
        self.eco_on, self.eco_since = False, None
        self.last_sample = None
        self.solar = None                      # (Zeit, W PV in die Wallbox)
        self.samples = deque(maxlen=24 * 3600 // SAMPLE_S)
        self._samples_since_prune = 0
        had_stale = False
        cutoff = datetime.now().astimezone() - timedelta(hours=24)
        try:
            with open(os.path.join(DATA_DIR, "verlauf.jsonl"), encoding="utf-8") as f:
                for line in f:
                    row = json.loads(line)
                    if datetime.fromisoformat(row["t"]) >= cutoff:
                        self.samples.append(row)
                    else:
                        had_stale = True
        except (OSError, ValueError):
            pass
        if had_stale:
            self.prune_history_file()

    # --- OpenEMS ------------------------------------------------------------
    def update_config(self, components):
        """Merkt sich die Konfiguration und loggt, was sich seit der letzten Abfrage geändert hat."""
        if self.ems_config is not None:
            self.log += [f"OpenEMS geändert: {c}" for c in config_changes(self.ems_config, components)]
        self.ems_config = components

    async def read_openems(self):
        """Abonniert PV, Netz und Ladeleistung; verbindet nach Abbruch neu."""
        channels = ["_sum/ProductionActivePower", "_sum/GridActivePower", f"{OPENEMS_EVCS}/ActivePower"]
        # OpenEMS verlangt UUIDs als Anfrage-ID
        call = lambda method, params: {"jsonrpc": "2.0", "id": str(uuid.uuid4()), "method": method, "params": params}
        while True:
            poller = None
            try:
                async with websockets.connect(OPENEMS_URL, max_size=None) as ws:
                    await ws.send(json.dumps(call("authenticateWithPassword", {"password": OPENEMS_PASSWORD})))
                    await ws.send(json.dumps(call("edgeRpc", {"edgeId": OPENEMS_EDGE, "payload": call(
                        "subscribeChannels", {"count": 0, "channels": channels})})))

                    async def poll_config():
                        await asyncio.sleep(1)           # erst muss die Anmeldung durch sein
                        while True:
                            await ws.send(json.dumps(call("edgeRpc", {"edgeId": OPENEMS_EDGE, "payload": call(
                                "getEdgeConfig", {})})))
                            await asyncio.sleep(CONFIG_S)

                    poller = asyncio.create_task(poll_config())
                    async for raw in ws:
                        msg = json.loads(raw)
                        result = ((msg.get("result") or {}).get("payload") or {}).get("result") or {}
                        if "components" in result:
                            self.update_config(result["components"])
                        if "error" in msg:
                            logger.warning("OpenEMS: %s", msg["error"])
                        payload = msg.get("params", {}).get("payload", {})
                        if msg.get("method") == "edgeRpc" and payload.get("method") == "currentData":
                            self.ems.update(payload["params"])
                            self.ems_time = datetime.now()
                            self.update_solar()
            except Exception as e:             # OpenEMS (noch) nicht erreichbar
                logger.debug("OpenEMS nicht erreichbar: %r", e)
            finally:
                if poller:
                    poller.cancel()
            await asyncio.sleep(5)

    def update_solar(self):
        """Welche Leistung der Wallbox kommt gerade aus der PV? Netzbezug zählt zuerst zur Wallbox."""
        pv, grid, car = self.values(self.ems_time)
        if pv is None:
            solar = None                       # ohne PV-Messung bleibt die Energie ohne Zuordnung
        elif grid is None or car is None:
            solar = pv                         # setzt voraus: keine weiteren Verbraucher
        else:
            solar = max(0, car - max(grid, 0))
        self.solar = None if solar is None else (time.time(), solar)

    def solar_at(self, timestamp):
        if self.solar and abs(timestamp - self.solar[0]) <= SOLAR_MATCH_S:
            return self.solar
        return None

    def ems_ok(self, now):
        return self.ems_time is not None and (now - self.ems_time).total_seconds() < STALE_S

    def values(self, now):
        """(PV, Netz, Wallbox) in W aus OpenEMS; None, wenn unbekannt oder veraltet."""
        if not self.ems_ok(now):
            return None, None, None
        return tuple(self.ems.get(c) for c in ("_sum/ProductionActivePower", "_sum/GridActivePower",
                                               f"{OPENEMS_EVCS}/ActivePower"))

    # --- Einstellungen ------------------------------------------------------
    def update_settings(self, changes):
        """Prüft und speichert geänderte Einstellungen; gibt einen Fehlertext oder None zurück."""
        new = dict(self.settings)
        try:
            for key, value in changes.items():
                if key in LIMITS:
                    if isinstance(value, bool):
                        return f"{key}: ungültig"
                    value = float(value)
                    low, high = LIMITS[key]
                    if not low <= value <= high:
                        return f"{key}: erlaubt sind {low} bis {high}"
                    value = int(value) if value.is_integer() else value
                elif key not in DEFAULTS or not isinstance(value, type(DEFAULTS[key])):
                    return f"{key}: ungültig"
                new[key] = value
            if new["mode"] not in ("pv", "sofort", "eco", "trip", "openems"):
                return "Unbekannter Lademodus"
            if new["trip_unit"] not in ("kwh", "km"):
                return "trip_unit: erlaubt sind kwh oder km"
            minutes(new["trip_departure"])
            parse_forecast(new["trip_forecast"])
            for w in new["windows"]:
                minutes(w["from"]), minutes(w["to"])
                w["days"] = [int(d) for d in w["days"]]
        except (ValueError, TypeError, KeyError, AttributeError):
            return "Ungültige Eingabe"
        if new["stop_w"] > new["start_w"]:
            return "Die Stoppschwelle darf nicht über der Startschwelle liegen"
        if new["mode"] != self.settings["mode"]:
            self.eco_on, self.eco_since = False, None
        if any(new[k] != self.settings[k] for k in new if k.startswith("trip_") or k == "mode"):
            self.reset_target()                            # neues Ziel, alte Meldung weg
        self.settings = new
        write_json("einstellungen.json", new)
        return None

    # --- Regel --------------------------------------------------------------
    def clamp(self, watts):
        """Leistung -> ganze Ampere zwischen Mindeststrom und Obergrenze."""
        amps = int(watts / (U * self.settings["phases"]))
        return max(I_MIN, min(amps, self.settings["max_current"]))

    def smoothed(self, index):
        values = [r[index] for r in self.recent]
        return sum(values) / len(values) if values else 0

    def steady(self, amps):
        """Hysterese: kleine Änderungen nicht an die Wallbox weitergeben."""
        last = self.target
        if last and I_MIN <= last <= self.settings["max_current"] and abs(amps - last) < self.settings["hysteresis_a"]:
            return last
        return amps

    def surplus_charging(self, now):
        """PV-Überschussladen mit Start-/Stoppschwelle und Mindestdauern."""
        s, surplus = self.settings, self.smoothed(2)
        age = (now - self.eco_since).total_seconds() if self.eco_since else float("inf")
        if not self.eco_on and surplus >= s["start_w"] and age >= s["min_pause_s"]:
            self.eco_on, self.eco_since = True, now
        elif self.eco_on and surplus < s["stop_w"] and age >= s["min_charge_s"]:
            self.eco_on, self.eco_since = False, now
        if self.eco_on:
            return self.steady(self.clamp(surplus)), f"PV-Überschuss {surplus:.0f} W"
        return 0, f"warte auf Überschuss ({surplus:.0f} W, Start ab {s['start_w']} W)"

    def trip_target_kwh(self):
        s = self.settings
        return s["trip_target"] * (s["trip_consumption"] / 100 if s["trip_unit"] == "km" else 1)

    def next_departure(self, now):
        departure = datetime.combine(now.date(), datetime.min.time()) \
            + timedelta(minutes=minutes(self.settings["trip_departure"]))
        return departure if departure > now else departure + timedelta(days=1)

    def max_kw(self):
        return self.settings["max_current"] * U * self.settings["phases"] / 1000

    # --- Meldungen ------------------------------------------------------------
    def notify(self, text):
        self.message_nr += 1
        self.message = (self.message_nr, text, time.time())
        self.log.append(text)

    def current_message(self):
        """{"id", "text"} der Meldung, solange sie jünger als MESSAGE_S ist und nicht weggeklickt wurde."""
        if self.message and time.time() - self.message[2] < MESSAGE_S:
            return {"id": self.message[0], "text": self.message[1]}
        return None

    @property
    def warning(self):
        message = self.current_message()
        return message and message["text"]

    def dismiss(self, number):
        if self.message and str(self.message[0]) == str(number):
            self.message = None

    # --- Ladeziel -------------------------------------------------------------
    def reset_target(self):
        self.deadline = self.message = None
        self.overdue = self.unreachable = False

    def warn_missed(self, text, delivered_wh):
        self.notify(f"{text}: {delivered_wh / 1000:.1f} von {self.trip_target_kwh():.1f} kWh geladen")

    def check_target(self, now, session_wh):
        """Meldet, wenn das Ladeziel nicht erreicht wurde oder nicht mehr erreichbar ist."""
        if self.settings["mode"] != "trip" or session_wh is None:      # ohne laufende Ladung kein Ziel
            self.deadline, self.overdue, self.unreachable = None, False, False
            return
        missing = self.trip_target_kwh() - session_wh / 1000
        if missing <= 0:
            if self.overdue or self.unreachable:
                self.message = None
            self.overdue = self.unreachable = False
            self.deadline = None
            return
        if self.overdue:
            return
        if self.deadline and now >= self.deadline:
            self.overdue, self.unreachable = True, False
            self.warn_missed("Ladeziel nicht erreicht", session_wh)
            return
        self.deadline = self.next_departure(now)
        possible = self.max_kw() * (self.deadline - now).total_seconds() / 3600
        unreachable = missing > possible
        if unreachable and not self.unreachable:
            self.notify(f"Ladeziel wird nicht erreicht: bis {self.deadline:%H:%M} sind höchstens "
                        f"{session_wh / 1000 + possible:.1f} von {self.trip_target_kwh():.1f} kWh möglich")
        elif self.unreachable and not unreachable:
            self.message = None
        self.unreachable = unreachable

    def session_started(self):
        self.reset_target()

    def session_ended(self, delivered_wh):
        if self.settings["mode"] == "trip" and (delivered_wh or 0) < self.trip_target_kwh() * 1000:
            self.warn_missed("Ladevorgang beendet, Ladeziel nicht erreicht", delivered_wh or 0)
        self.deadline, self.overdue, self.unreachable = None, False, False

    def trip(self, now, session_wh):
        """(Strom oder None, Text): None heißt, es ist noch Zeit für Überschussladen."""
        s = self.settings
        missing = self.trip_target_kwh() - session_wh / 1000
        if missing <= 0:
            if s["trip_continue"]:
                if not self.ems_ok(now):
                    return min(s["fallback_current"], s["max_current"]), "Ziel erreicht · Fallback: keine Daten von OpenEMS"
                return self.steady(self.clamp(self.smoothed(1))), "Ziel erreicht, lädt PV-optimiert weiter"
            return 0, "Ziel erreicht"
        if self.overdue:                       # Abfahrtszeit vorbei, Ziel noch offen
            if s["trip_continue"]:
                return s["max_current"], f"Abfahrtszeit vorbei, lädt bis zum Ziel weiter (noch {missing:.1f} kWh)"
            return 0, "Abfahrtszeit vorbei, Ziel nicht erreicht"
        departure = self.next_departure(now)
        needed = timedelta(hours=missing / self.max_kw() * 1.1, minutes=5)      # 10 % + 5 min Reserve
        latest = departure - needed
        if now >= latest:
            return s["max_current"], f"Zielladen: noch {missing:.1f} kWh bis {s['trip_departure']}"
        slots = parse_forecast(s["trip_forecast"])
        if not slots:
            return None, f"noch {missing:.1f} kWh, spätestens ab {latest:%H:%M}"
        # Warten, solange später genug Zeit mit mehr PV bleibt, sonst jetzt laden
        better, pv = better_pv_seconds(slots, now, departure, self.max_kw() * 1000)
        if better >= needed.total_seconds():
            return None, f"noch {missing:.1f} kWh, warte laut Prognose auf mehr PV"
        return s["max_current"], f"Zielladen: noch {missing:.1f} kWh, bestes Zeitfenster laut Prognose ({pv:.0f} W PV)"

    def decide(self, now, openems_limit, session_wh):
        """Liefert (Strom in A, Begründung). 0 = Pause, None = nichts senden."""
        s = self.settings
        if s["paused"]:
            return 0, "pausiert"
        if s["schedule_on"] and not in_window(s["windows"], now):
            return 0, "außerhalb der Ladezeiten"
        if s["mode"] == "sofort":
            return min(s["current"], s["max_current"]), "Sofortladen"
        note = ""
        if s["mode"] == "trip":
            amps, note = self.trip(now, session_wh)
            if amps is not None:
                return amps, note
            note += " · "
        if not self.ems_ok(now):
            return min(s["fallback_current"], s["max_current"]), note + "Fallback: keine Daten von OpenEMS"
        if s["mode"] == "openems":
            if openems_limit is None:
                return None, "warte auf Vorgabe von OpenEMS"
            return min(openems_limit, s["max_current"]), "Vorgabe von OpenEMS"
        if s["mode"] == "pv":
            pv = self.smoothed(1)
            return self.steady(self.clamp(pv)), f"PV-optimiert (PV {pv:.0f} W, mindestens {I_MIN} A)"
        amps, reason = self.surplus_charging(now)
        return amps, note + reason

    def tick(self, now, state, openems_limit, session_wh=None):
        """Ein Regelschritt: Messwerte sammeln, Verlauf schreiben, Sollstrom bestimmen.
        session_wh: geladene Energie der laufenden Ladung, None ohne Ladung."""
        self.check_target(now, session_wh)
        pv, grid, car = self.values(now)
        if self.ems_ok(now):
            surplus = max(0, (car or 0) - grid) if grid is not None else (pv or 0)
            self.recent.append((now, pv or 0, surplus))
        while self.recent and (now - self.recent[0][0]).total_seconds() > self.settings["smoothing_s"]:
            if len(self.recent) == 1 and self.ems_ok(now):
                break
            self.recent.popleft()

        power = max(0.0, state["power_sum"])
        self.target, self.reason = self.decide(now, openems_limit, session_wh or 0)

        if not self.last_sample or (now - self.last_sample).total_seconds() >= SAMPLE_S:
            self.last_sample = now
            self.add_sample({"t": now.astimezone().isoformat(timespec="seconds"), "pv": pv, "grid": grid,
                             "car": power, "target": self.target, "offered": state["offered"],
                             "i": list(state["current"]), "p": list(state["power"]), "f": state["frequency"]})
        return self.target

    # --- Verlauf -------------------------------------------------------------
    def prune_history_file(self):
        """Schreibt verlauf.jsonl atomar auf die im Speicher gehaltenen letzten 24 h zurück."""
        os.makedirs(DATA_DIR, exist_ok=True)
        path = os.path.join(DATA_DIR, "verlauf.jsonl")
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            for row in self.samples:
                f.write(json.dumps(row) + "\n")
        os.replace(tmp, path)
        self._samples_since_prune = 0

    def add_sample(self, sample):
        self.samples.append(sample)
        os.makedirs(DATA_DIR, exist_ok=True)
        with open(os.path.join(DATA_DIR, "verlauf.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps(sample) + "\n")
        self._samples_since_prune += 1
        if self._samples_since_prune >= 360:
            self.prune_history_file()

    def history(self, span_min):
        since = datetime.now().astimezone() - timedelta(minutes=span_min)
        rows = [s for s in self.samples if datetime.fromisoformat(s["t"]) >= since]
        return rows[::max(1, len(rows) // 720)]          # höchstens ca. 720 Punkte fürs Diagramm
