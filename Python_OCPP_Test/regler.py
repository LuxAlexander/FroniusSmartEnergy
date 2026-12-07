"""Regellogik: Lademodi, Zeitplan, Fallback, Verlauf und Ladevorgänge.

OCPP.py ruft tick() regelmäßig auf und schickt das Ergebnis an die Wallbox.
PV, Netz und Ladeleistung kommen per Websocket aus OpenEMS.
"""
import asyncio
import json
import logging
import os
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
SAMPLE_S = 10            # s zwischen zwei Verlaufspunkten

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


class Regler:
    def __init__(self):
        self.settings = {**DEFAULTS, **read_json("einstellungen.json", {})}
        self.sessions = read_json("ladevorgaenge.json", [])
        self.session = None
        self.ems, self.ems_time = {}, None
        self.target, self.reason = None, "startet"
        self.recent = deque()                  # (Zeit, PV, Überschuss) für die Glättung
        self.eco_on, self.eco_since = False, None
        self.last_tick = self.last_sample = None
        self.samples = deque(maxlen=24 * 3600 // SAMPLE_S)
        try:
            with open(os.path.join(DATA_DIR, "verlauf.jsonl"), encoding="utf-8") as f:
                self.samples.extend(json.loads(line) for line in f)
        except (OSError, ValueError):
            pass

    # --- OpenEMS ------------------------------------------------------------
    async def read_openems(self):
        """Abonniert PV, Netz und Ladeleistung; verbindet nach Abbruch neu."""
        channels = ["_sum/ProductionActivePower", "_sum/GridActivePower", f"{OPENEMS_EVCS}/ActivePower"]
        # OpenEMS verlangt UUIDs als Anfrage-ID
        call = lambda method, params: {"jsonrpc": "2.0", "id": str(uuid.uuid4()), "method": method, "params": params}
        while True:
            try:
                async with websockets.connect(OPENEMS_URL) as ws:
                    await ws.send(json.dumps(call("authenticateWithPassword", {"password": OPENEMS_PASSWORD})))
                    await ws.send(json.dumps(call("edgeRpc", {"edgeId": OPENEMS_EDGE, "payload": call(
                        "subscribeChannels", {"count": 0, "channels": channels})})))
                    async for raw in ws:
                        msg = json.loads(raw)
                        if "error" in msg:
                            logger.warning("OpenEMS: %s", msg["error"])
                        payload = msg.get("params", {}).get("payload", {})
                        if msg.get("method") == "edgeRpc" and payload.get("method") == "currentData":
                            self.ems.update(payload["params"])
                            self.ems_time = datetime.now()
            except Exception as e:             # OpenEMS (noch) nicht erreichbar
                logger.debug("OpenEMS nicht erreichbar: %r", e)
            await asyncio.sleep(5)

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
            minutes(new["trip_departure"])
            for w in new["windows"]:
                minutes(w["from"]), minutes(w["to"])
                w["days"] = [int(d) for d in w["days"]]
        except (ValueError, TypeError, KeyError, AttributeError):
            return "Ungültige Eingabe"
        if new["stop_w"] > new["start_w"]:
            return "Die Stoppschwelle darf nicht über der Startschwelle liegen"
        if new["mode"] != self.settings["mode"]:
            self.eco_on, self.eco_since = False, None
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

    def trip(self, now, session_wh):
        """(Strom oder None, Text): None heißt, es ist noch Zeit für Überschussladen."""
        s = self.settings
        target = s["trip_target"] * (s["trip_consumption"] / 100 if s["trip_unit"] == "km" else 1)
        missing = target - session_wh / 1000
        if missing <= 0:
            if s["trip_continue"]:
                return self.steady(self.clamp(self.smoothed(1))), "Ziel erreicht, lädt PV-optimiert weiter"
            return 0, "Ziel erreicht"
        departure = datetime.combine(now.date(), datetime.min.time()) + timedelta(minutes=minutes(s["trip_departure"]))
        if departure <= now:
            departure += timedelta(days=1)
        needed_h = missing / (s["max_current"] * U * s["phases"] / 1000)
        latest = departure - timedelta(hours=needed_h * 1.1, minutes=5)      # 10 % + 5 min Reserve
        if now >= latest:
            return s["max_current"], f"Zielladen: noch {missing:.1f} kWh bis {s['trip_departure']}"
        return None, f"noch {missing:.1f} kWh, spätestens ab {latest:%H:%M}"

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

    def tick(self, now, state, openems_limit):
        """Ein Regelschritt: Messwerte sammeln, Verlauf schreiben, Sollstrom bestimmen."""
        pv, grid, car = self.values(now)
        if self.ems_ok(now):
            surplus = max(0, (car or 0) - grid) if grid is not None else (pv or 0)
            self.recent.append((now, pv or 0, surplus))
        while self.recent and (now - self.recent[0][0]).total_seconds() > self.settings["smoothing_s"]:
            if len(self.recent) == 1 and self.ems_ok(now):
                break
            self.recent.popleft()

        power = max(0.0, state["power_sum"])
        if self.session and self.last_tick:
            wh = power * (now - self.last_tick).total_seconds() / 3600
            from_grid = wh if grid is None or power <= 0 else wh * min(max(grid, 0), power) / power
            self.session["grid_wh"] += from_grid
            self.session["solar_wh"] += wh - from_grid
            self.session["max_w"] = max(self.session["max_w"], power)
            self.session["energy_wh"] = max(0.0, state["energy"] - self.session["meter_start"])
        self.last_tick = now

        session_wh = self.session["energy_wh"] if self.session else 0
        self.target, self.reason = self.decide(now, openems_limit, session_wh)

        if not self.last_sample or (now - self.last_sample).total_seconds() >= SAMPLE_S:
            self.last_sample = now
            self.add_sample({"t": now.astimezone().isoformat(timespec="seconds"), "pv": pv, "grid": grid,
                             "car": power, "target": self.target, "offered": state["offered"],
                             "i": list(state["current"]), "p": list(state["power"]), "f": state["frequency"]})
        return self.target

    # --- Verlauf und Ladevorgänge ------------------------------------------
    def add_sample(self, sample):
        self.samples.append(sample)
        os.makedirs(DATA_DIR, exist_ok=True)
        with open(os.path.join(DATA_DIR, "verlauf.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps(sample) + "\n")

    def history(self, span_min):
        since = datetime.now().astimezone() - timedelta(minutes=span_min)
        rows = [s for s in self.samples if datetime.fromisoformat(s["t"]) >= since]
        return rows[::max(1, len(rows) // 720)]          # höchstens ca. 720 Punkte fürs Diagramm

    def session_start(self, transaction_id, meter_start, id_tag):
        if self.session:
            self.session_stop(None)
        self.session = {"id": transaction_id, "id_tag": id_tag, "start": datetime.now().astimezone().isoformat(
            timespec="seconds"), "end": None, "meter_start": float(meter_start), "energy_wh": 0.0,
            "solar_wh": 0.0, "grid_wh": 0.0, "max_w": 0.0}

    def session_stop(self, meter_stop):
        if not self.session:
            return
        if meter_stop is not None:
            self.session["energy_wh"] = max(0.0, float(meter_stop) - self.session["meter_start"])
        self.session["end"] = datetime.now().astimezone().isoformat(timespec="seconds")
        self.sessions.append(self.session)
        self.session = None
        write_json("ladevorgaenge.json", self.sessions)
