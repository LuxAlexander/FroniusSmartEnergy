"""
OCPP-1.6-Central-System-Server, der sich Verbindungen von einer
Fronius Wattpilot Flex (oder jedem anderen OCPP-1.6-fähigen Wallbox-Client)
annehmen lässt und alle empfangenen Daten in eine CSV-Datei schreibt.

WICHTIG: Bei OCPP ist die Wallbox immer der CLIENT, nicht der Server.
Du musst in der Wattpilot-Konfiguration (App / lokales Webinterface)
die OCPP-Backend-URL auf dieses Skript zeigen lassen, z.B.:

    ws://<IP-dieses-Rechners>:9000/WATTPILOT01

("WATTPILOT01" ist hier die frei wählbare Charge-Point-ID, siehe unten)

Installation:
    pip install ocpp websockets --break-system-packages

Start:
    python3 wattpilot_ocpp_logger.py
"""

import asyncio
import csv
import ipaddress
import json
import logging
import math
import os
import time
from collections import deque
from datetime import datetime, timezone
from urllib.parse import parse_qs, urlsplit, unquote

import websockets
from ocpp.routing import after, on
from ocpp.v16 import ChargePoint as CP
from ocpp.v16 import call, call_result
from ocpp.v16.enums import (Action, AuthorizationStatus, ChargingProfileKindType,
                            ChargingProfilePurposeType, ChargingRateUnitType, RegistrationStatus)

from charging_sessions import SessionStore, timestamp_seconds
from regler import DATA_DIR, Regler

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("wattpilot-ocpp")

# ---------------------------------------------------------------------------
# Konfiguration
# ---------------------------------------------------------------------------
HOST = "0.0.0.0"        # auf allen Netzwerk-Interfaces lauschen
PORT = 9000              # Port, den du auch in der Wattpilot-App einträgst
GOE_PORT = 8081          # HTTP-Schnittstelle für OpenEMS (Baustein Evcs.Goe.ChargerHome)
ALLOW_GOE_IPS = os.getenv("ALLOW_GOE_IPS", "")   # kommagetrennte IPs/CIDRs für /status und /mqtt
CORS_ORIGIN = os.getenv("CORS_ORIGIN", "")       # optionaler Origin-Header; leer = kein CORS
MAX_HTTP_BODY = 65536    # Bytes, Obergrenze für POST-Anfragen
HTTP_TIMEOUT = 5.0       # s, Timeout für Lesen des HTTP-Headers/Bodys
METER_VALUE_SAMPLE_INTERVAL = 10   # s, Messintervall, das der Server bei jeder Anmeldung an der Wallbox einstellt
CONTROL_INTERVAL = 5     # s zwischen zwei Regelschritten
# Jeder Serverstart schreibt in eine eigene Datei, z.B. logs/wattpilot_daten_20261119_101500.csv
LOG_DIR = DATA_DIR
CSV_FILE = os.path.join(LOG_DIR, f"wattpilot_daten_{datetime.now():%Y%m%d_%H%M%S}.csv")
CONTROL_METRICS_FILE = os.path.join(LOG_DIR, f"control_metrics_{datetime.now():%Y%m%d_%H%M%S}.csv")

SESSION_DB = os.path.join(LOG_DIR, "charging_sessions.sqlite3")
SESSIONS = None                # SessionStore, wird in main() geöffnet
LIVE_TRANSACTION = None        # (Charge Point, Transaktion) der laufenden Ladung

CSV_FIELDS = [
    "timestamp",
    "charge_point_id",
    "message_type",
    "connector_id",
    "status",
    "error_code",
    "transaction_id",
    "id_tag",
    "meter_value",       # Wh (Energieregister, sofern vorhanden)
    "raw_payload",
]
METRICS_FIELDS = [
    "event",
    "sent_at",
    "ack_at",
    "applied_at",
    "charge_point_id",
    "limit_a",
    "status",
    "rtt_ms",
    "applied_ms",
    "offered_a",
    "import_l1_a",
]

_csv_lock = asyncio.Lock()
_metrics_lock = asyncio.Lock()
_PENDING_METRIC = None         # offene Messung für applied_ms (SetChargingProfile -> MeterValues)


def _ensure_csv_header():
    """Legt den Ordner logs/ und die CSV-Datei mit Header an."""
    os.makedirs(LOG_DIR, exist_ok=True)
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
            writer.writeheader()


async def log_row(**kwargs):
    """Schreibt eine Zeile thread-/task-sicher in die CSV-Datei."""
    row = {field: "" for field in CSV_FIELDS}
    row["timestamp"] = datetime.now(timezone.utc).isoformat()
    row.update(kwargs)
    RECENT.appendleft(row)                     # letzte Nachrichten für die Weboberfläche
    async with _csv_lock:
        os.makedirs(os.path.dirname(CSV_FILE) or ".", exist_ok=True)
        write_header = not os.path.exists(CSV_FILE)
        with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
            if write_header:
                writer.writeheader()
            writer.writerow(row)


async def log_control_metric(**kwargs):
    """Protokolliert SetChargingProfile-Sende-, Antwort- und Wirkzeit in control_metrics.csv."""
    row = {field: "" for field in METRICS_FIELDS}
    row.update(kwargs)
    async with _metrics_lock:
        os.makedirs(os.path.dirname(CONTROL_METRICS_FILE) or ".", exist_ok=True)
        write_header = not os.path.exists(CONTROL_METRICS_FILE)
        with open(CONTROL_METRICS_FILE, "a", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=METRICS_FIELDS)
            if write_header:
                writer.writeheader()
            writer.writerow(row)


# ---------------------------------------------------------------------------
# Aktueller Zustand der Wallbox (eine Wallbox, Connector 1) und
# Schnittstelle zu OpenEMS im Format der go-e API v1 (GET /status).
# OpenEMS liest das mit dem fertigen Baustein "Evcs.Goe.ChargerHome".
# ---------------------------------------------------------------------------
STATE = {"status": "Available", "meter_start": 0.0, "energy": 0.0, "offered": 0.0,
         "current": [0.0, 0.0, 0.0], "power": [0.0, 0.0, 0.0], "power_sum": 0.0,
         "frequency": None, "power_offered": None, "last_meter_time": None}
# Zusätzlich für die Weboberfläche (GET /wallbox): Daten, die OpenEMS nicht kennt
INFO = {}                                      # Hersteller, Modell, Seriennummer, Firmware
CONFIG = []                                    # Antwort auf GetConfiguration
RECENT = deque(maxlen=300)                     # letzte CSV-Zeilen

# OCPP-Status -> go-e "car": 1 frei, 2 lädt, 3 wartet auf Auto, 4 fertig
GOE_CAR = {"Available": 1, "Preparing": 3, "Charging": 2, "SuspendedEV": 3,
           "SuspendedEVSE": 3, "Finishing": 4}


def update_state(sample):
    """Übernimmt einen sampledValue nach (measurand, phase) in STATE.
    Gibt True zurück, wenn ein gültiger Messwert übernommen wurde."""
    if not isinstance(sample, dict):
        logger.warning("Ungültiger MeterValues-Eintrag ignoriert: %r", sample)
        return False
    measurand = sample.get("measurand", "Energy.Active.Import.Register")
    phase = str(sample.get("phase", ""))[:2]             # "L1-N" -> "L1"
    try:
        raw_value = float(sample["value"])
    except (KeyError, TypeError, ValueError):
        logger.warning("Ungültiger Messwert ignoriert (%s): %r", measurand, sample.get("value"))
        return False
    if not math.isfinite(raw_value):
        logger.warning("Nicht-endlicher Messwert ignoriert (%s): %r", measurand, raw_value)
        return False
    value = raw_value * (1000 if sample.get("unit") in ("kW", "kWh") else 1)
    n = int(phase[1]) - 1 if phase in ("L1", "L2", "L3") else None
    if measurand == "Current.Import" and n is not None:
        STATE["current"][n] = value
    elif measurand == "Power.Active.Import":
        if n is None:
            STATE["power_sum"] = value
        else:
            STATE["power"][n] = value
    elif measurand == "Energy.Active.Import.Register":
        if value < 0:
            return False
        STATE["energy"] = value
    elif measurand == "Current.Offered":
        STATE["offered"] = value
    elif measurand == "Power.Offered":
        STATE["power_offered"] = value
    elif measurand == "Frequency":
        STATE["frequency"] = value
    else:
        return False
    return True


def goe_status():
    """STATE als go-e-API-v1-JSON (Einzelwerte als Strings wie beim echten go-e)."""
    s = STATE
    volt = [round(p / i) if i > 1 else 230 for p, i in zip(s["power"], s["current"])]
    # Bit 3-5: aktive Phasen. Ohne Laden 1 Phase melden, sonst rechnet OpenEMS
    # dreiphasig (Mindestleistung 4140 W statt 1380 W) und gibt nie frei.
    pha = 0b111 | (sum(8 << n for n, i in enumerate(s["current"]) if i > 1) or 8)
    nrg = volt + [0] + [round(i * 10) for i in s["current"]] \
        + [round(p / 100) for p in s["power"]] + [0, round(s["power_sum"] / 10), 0, 0, 0, 0]
    return {"version": "B", "fwv": "sim", "sse": "ocpp", "err": "0", "alw": GOE_CMD.get("alw", "1"), "cbl": "0",
            "car": str(GOE_CAR.get(s["status"], 1)), "amp": str(round(s["offered"])),
            "pha": str(pha), "eto": str(round(s["energy"] / 100)),
            "dws": str(round(max(0.0, s["energy"] - s["meter_start"]) * 360)), "nrg": nrg}


# ---------------------------------------------------------------------------
# Steuerung: regler.py bestimmt den Ladestrom -> SetChargingProfile.
# Befehle von OpenEMS (go-e amp/alw) wirken im Lademodus "openems".
# ---------------------------------------------------------------------------
CHARGE_POINTS = {}                       # verbundene Wallboxen: ID -> WattpilotChargePoint
GOE_CMD = {}                             # zuletzt von OpenEMS gesetzte Werte, z.B. {"amp": "10"}
LAST_LIMIT = None                        # letztes Limit von OpenEMS (A)
LAST_PROFILE = {}                        # zuletzt gesendetes Profil: Limit, Antwort, Zeit
REG = Regler()


def tx_default_profile(limit_a):
    return {"charging_profile_id": 1, "stack_level": 0,
            "charging_profile_purpose": ChargingProfilePurposeType.tx_default_profile,
            "charging_profile_kind": ChargingProfileKindType.absolute,
            "charging_schedule": {"charging_rate_unit": ChargingRateUnitType.amps,
                                  "charging_schedule_period": [{"start_period": 0, "limit": limit_a}]}}


async def send_limit(limit_a):
    """Schickt das Limit als TxDefaultProfile an alle verbundenen Wallboxen."""
    global _PENDING_METRIC
    for cp in list(CHARGE_POINTS.values()):
        sent_at = datetime.now(timezone.utc).isoformat()
        t0 = time.monotonic()
        try:
            res = await cp.call(call.SetChargingProfile(
                connector_id=1, cs_charging_profiles=tx_default_profile(limit_a)))
            status = res.status
        except Exception as e:                           # Timeout, Verbindung weg, ...
            status = f"Fehler: {e!r}"
        ack_at = datetime.now(timezone.utc).isoformat()
        rtt_ms = round((time.monotonic() - t0) * 1000, 1)
        LAST_PROFILE.update(limit=limit_a, status=status, time=ack_at,
                            sent_at=sent_at, ack_at=ack_at, rtt_ms=rtt_ms,
                            applied_at=None, applied_ms=None)
        if status == "Accepted":
            _PENDING_METRIC = {
                "cp_id": cp.id,
                "limit_a": float(limit_a),
                "sent_at": sent_at,
                "sent_mono": t0,
                "ack_at": ack_at,
                "rtt_ms": rtt_ms,
                "status": status,
                "applied": False,
            }
        else:
            _PENDING_METRIC = None
        await log_control_metric(
            event="ProfileSent",
            sent_at=sent_at,
            ack_at=ack_at,
            charge_point_id=cp.id,
            limit_a=limit_a,
            status=status,
            rtt_ms=rtt_ms,
        )
        logger.info("SetChargingProfile %s A an '%s': %s (%.1f ms)", limit_a, cp.id, status, rtt_ms)
        await log_row(charge_point_id=cp.id, message_type="SetChargingProfile",
                      meter_value=limit_a, status=status, raw_payload=f"rtt_ms={rtt_ms}")


async def handle_goe_command(path):
    """'/mqtt?payload=amp=10' bzw. 'alw=0'/'alw=1' auswerten.
    Gibt True bei gültiger Verarbeitung zurück, False bei ungültigem Wert."""
    global LAST_LIMIT
    payload = urlsplit(path).query
    if "payload=" in payload:
        payload = payload.partition("payload=")[2].partition("&")[0]
    else:
        payload = path.partition("payload=")[2]
    key, sep, value = payload.partition("=")
    if not sep or not key:
        return False
    if key == "amp":
        try:
            amp_val = float(value)
        except ValueError:
            return False
        if not math.isfinite(amp_val) or amp_val < 0:
            return False
    if GOE_CMD.get(key) == value:
        return True                                      # nichts Neues
    GOE_CMD[key] = value
    logger.info("Befehl von OpenEMS: %s=%s", key, value)
    await log_row(charge_point_id="openems", message_type="OpenEMS-Befehl", raw_payload=path)
    if GOE_CMD.get("alw") == "0":
        limit = 0.0                                      # Laden gesperrt -> Pause
    elif "amp" in GOE_CMD:
        limit = float(GOE_CMD["amp"])
    else:
        return True
    LAST_LIMIT = limit
    return True


def live_session():
    """Die laufende Ladung der verbundenen Wallbox oder None."""
    if LIVE_TRANSACTION is not None and LIVE_TRANSACTION[0] in CHARGE_POINTS:
        return SESSIONS.get(LIVE_TRANSACTION[1])
    return None


async def control_loop():
    """Regelschritt ausführen und ein geändertes Limit an die Wallbox senden."""
    while True:
        try:
            session = live_session()
            while REG.log:                       # Meldungen mitloggen (Server-Fenster und CSV)
                text = REG.log.pop(0)
                logger.warning("Meldung: %s", text)
                await log_row(charge_point_id="server", message_type="Meldung", raw_payload=text)
            target = REG.tick(datetime.now(), STATE, LAST_LIMIT, (session.get("delivered_wh") or 0) if session else None)
            ready = any(getattr(cp, "booted", False) for cp in CHARGE_POINTS.values())
            if target is not None and ready:
                sent = LAST_PROFILE.get("time")
                age = (datetime.now(timezone.utc) - datetime.fromisoformat(sent)).total_seconds() if sent else 0
                retry = LAST_PROFILE.get("status") != "Accepted" and age >= 30
                if LAST_PROFILE.get("limit") != target or retry:
                    await send_limit(target)
        except Exception:                      # Regelung darf nicht stillschweigend enden
            logger.exception("Fehler im Regelschritt")
        await asyncio.sleep(CONTROL_INTERVAL)


def _goe_ip_allowed(peer_ip):
    """Prüft, ob die anfragende IP auf /status und /mqtt zugreifen darf."""
    if not peer_ip:
        return False
    try:
        ip_obj = ipaddress.ip_address(peer_ip)
    except ValueError:
        return False
    if isinstance(ip_obj, ipaddress.IPv6Address) and ip_obj.ipv4_mapped:
        ip_obj = ip_obj.ipv4_mapped
    if ip_obj.is_loopback:
        return True
    configured = [entry.strip() for entry in ALLOW_GOE_IPS.split(",") if entry.strip()]
    if configured:
        for entry in configured:
            try:
                if ip_obj in ipaddress.ip_network(entry, strict=False):
                    return True
            except ValueError:
                logger.warning("Ungültiger Eintrag in ALLOW_GOE_IPS ignoriert: %r", entry)
        return False
    return ip_obj.is_private


def wallbox_payload(error=None):
    """Standardantwort für die eigene Weboberfläche."""
    return {"connected": list(CHARGE_POINTS), "state": STATE, "info": INFO, "config": CONFIG,
            "recent": list(RECENT), "limit_from_openems": LAST_LIMIT, "last_profile": LAST_PROFILE,
            "last_meter_time": STATE["last_meter_time"],
            "settings": REG.settings, "target": REG.target, "reason": REG.reason, "session": live_session(),
            "openems_ok": REG.ems_ok(datetime.now()), "message": REG.current_message(), "error": error}


def apply_settings_update(changes):
    """Validiert und übernimmt Einstellungsänderungen aus einem JSON-Objekt."""
    if not isinstance(changes, dict):
        return "Ungültige Eingabe"
    old = dict(REG.settings)
    error = REG.update_settings(changes)
    changed = ", ".join(f"{k}={v}" for k, v in REG.settings.items() if old.get(k) != v)
    if error:
        REG.log.append(f"Einstellungen abgelehnt: {error}")
    elif changed:
        REG.log.append(f"Einstellungen übernommen: {changed}")
    return error


def web_data(path):
    """Kompatibilitätshelfer für lesende Endpunkte der Weboberfläche."""
    url = urlsplit(path)
    query = parse_qs(url.query)
    if url.path == "/history":
        return REG.history(int(query.get("min", ["60"])[0]))
    if url.path == "/sessions":
        return {"sessions": SESSIONS.recent()}
    return wallbox_payload()


async def send_json(writer, status_code, reason, payload, extra_headers=None):
    """Sendet eine JSON-HTTP-Antwort mit sauberem Statuscode und Content-Length."""
    body = json.dumps(payload, default=str).encode("utf-8")
    headers = [
        f"HTTP/1.1 {status_code} {reason}",
        "Content-Type: application/json",
        f"Content-Length: {len(body)}",
        "Connection: close",
    ]
    if CORS_ORIGIN:
        headers.append(f"Access-Control-Allow-Origin: {CORS_ORIGIN}")
        headers.append("Access-Control-Allow-Methods: GET, POST, PUT, OPTIONS")
        headers.append("Access-Control-Allow-Headers: Content-Type")
    if extra_headers:
        headers.extend(extra_headers)
    writer.write(("\r\n".join(headers) + "\r\n\r\n").encode("latin-1") + body)
    await writer.drain()


async def _read_http_request(reader):
    """Liest Request-Line, Header und optionalen Body mit Timeouts."""
    raw_line = await asyncio.wait_for(reader.readline(), timeout=HTTP_TIMEOUT)
    if not raw_line:
        return None
    parts = raw_line.decode("latin-1", errors="ignore").strip().split()
    if len(parts) < 2:
        return ("BAD_REQUEST", "", {}, b"")
    method, target = parts[0].upper(), parts[1]
    headers = {}
    while True:
        line = await asyncio.wait_for(reader.readline(), timeout=HTTP_TIMEOUT)
        if line in (b"\r\n", b"\n", b""):
            break
        decoded = line.decode("latin-1", errors="ignore").strip()
        if ":" in decoded:
            k, v = decoded.split(":", 1)
            headers[k.strip().lower()] = v.strip()
    length_raw = headers.get("content-length")
    body = b""
    if length_raw is not None:
        try:
            content_length = int(length_raw)
        except ValueError:
            return ("BAD_REQUEST", target, headers, b"")
        if content_length < 0:
            return ("BAD_REQUEST", target, headers, b"")
        if content_length > MAX_HTTP_BODY:
            return ("TOO_LARGE", target, headers, b"")
        if content_length > 0:
            body = await asyncio.wait_for(reader.readexactly(content_length), timeout=HTTP_TIMEOUT)
    return (method, target, headers, body)


async def goe_http(reader, writer):
    """Gehärteter HTTP-Server: go-e-Schnittstelle für OpenEMS und JSON-API für die Weboberfläche."""
    try:
        try:
            parsed = await _read_http_request(reader)
        except (asyncio.TimeoutError, asyncio.IncompleteReadError):
            await send_json(writer, 408, "Request Timeout", {"error": "Zeitüberschreitung"})
            return
        if parsed is None:
            return
        method, raw_target, _, body = parsed
        if method == "BAD_REQUEST":
            await send_json(writer, 400, "Bad Request", {"error": "Ungültige Anfrage"})
            return
        if method == "TOO_LARGE":
            await send_json(writer, 413, "Payload Too Large", {"error": "Anfrage zu groß"})
            return

        if method == "OPTIONS" and CORS_ORIGIN:
            await send_json(writer, 204, "No Content", {})
            return

        decoded_target = unquote(raw_target)
        url = urlsplit(decoded_target)
        route = url.path
        query = parse_qs(url.query)
        peer_ip = (writer.get_extra_info("peername") or ("",))[0]

        if route in ("/", "/status"):
            if method not in ("GET", "HEAD"):
                await send_json(writer, 405, "Method Not Allowed", {"error": "Methode nicht erlaubt"}, ["Allow: GET"])
                return
            if not _goe_ip_allowed(peer_ip):
                await send_json(writer, 403, "Forbidden", {"error": "Zugriff verweigert"})
                return
            await send_json(writer, 200, "OK", goe_status())
            return

        if route == "/mqtt":
            if method not in ("GET", "PUT"):
                await send_json(writer, 405, "Method Not Allowed", {"error": "Methode nicht erlaubt"}, ["Allow: GET, PUT"])
                return
            if not _goe_ip_allowed(peer_ip):
                await send_json(writer, 403, "Forbidden", {"error": "Zugriff verweigert"})
                return
            if not await handle_goe_command(decoded_target):
                await send_json(writer, 400, "Bad Request", {"error": "Ungültiger Befehl"})
                return
            await send_json(writer, 200, "OK", goe_status())
            return

        if route == "/wallbox":
            if method != "GET":
                await send_json(writer, 405, "Method Not Allowed", {"error": "Methode nicht erlaubt"}, ["Allow: GET"])
                return
            await send_json(writer, 200, "OK", wallbox_payload())
            return

        if route == "/sessions":
            if method != "GET":
                await send_json(writer, 405, "Method Not Allowed", {"error": "Methode nicht erlaubt"}, ["Allow: GET"])
                return
            await send_json(writer, 200, "OK", {"sessions": SESSIONS.recent()})
            return

        if route == "/history":
            if method != "GET":
                await send_json(writer, 405, "Method Not Allowed", {"error": "Methode nicht erlaubt"}, ["Allow: GET"])
                return
            try:
                span_min = int(query.get("min", ["60"])[0])
            except ValueError:
                await send_json(writer, 400, "Bad Request", {"error": "Parameter 'min' muss eine ganze Zahl sein"})
                return
            if not 1 <= span_min <= 1440:
                await send_json(writer, 400, "Bad Request", {"error": "Parameter 'min' muss zwischen 1 und 1440 liegen"})
                return
            await send_json(writer, 200, "OK", REG.history(span_min))
            return

        if route == "/settings":
            if method != "POST":
                await send_json(writer, 405, "Method Not Allowed", {"error": "POST erforderlich"}, ["Allow: POST"])
                return
            if not body:
                await send_json(writer, 400, "Bad Request", {"error": "JSON-Body erforderlich"})
                return
            try:
                changes = json.loads(body.decode("utf-8"))
            except (UnicodeDecodeError, ValueError):
                await send_json(writer, 400, "Bad Request", {"error": "Ungültiges JSON"})
                return
            if not isinstance(changes, dict):
                await send_json(writer, 400, "Bad Request", {"error": "JSON-Objekt erforderlich"})
                return
            error = apply_settings_update(changes)
            await send_json(writer, 200, "OK", wallbox_payload(error=error))
            return

        if route == "/dismiss":
            if method != "POST":
                await send_json(writer, 405, "Method Not Allowed", {"error": "POST erforderlich"}, ["Allow: POST"])
                return
            if not body:
                await send_json(writer, 400, "Bad Request", {"error": "JSON-Body erforderlich"})
                return
            try:
                payload = json.loads(body.decode("utf-8"))
            except (UnicodeDecodeError, ValueError):
                await send_json(writer, 400, "Bad Request", {"error": "Ungültiges JSON"})
                return
            if not isinstance(payload, dict):
                await send_json(writer, 400, "Bad Request", {"error": "JSON-Objekt erforderlich"})
                return
            REG.dismiss(payload.get("id", ""))
            await send_json(writer, 200, "OK", wallbox_payload())
            return

        await send_json(writer, 404, "Not Found", {"error": "Unbekannter Pfad"})
    except (ConnectionResetError, BrokenPipeError):
        pass
    except Exception:
        logger.exception("Fehler im HTTP-Server")
    finally:
        try:
            writer.close()
            await writer.wait_closed()
        except OSError:
            pass


class WattpilotChargePoint(CP):
    """Repräsentiert die verbundene Wattpilot Flex und verarbeitet alle
    OCPP-1.6-Nachrichten, die sie an das Central System schickt."""

    clock_ahead = 0                      # s, um die die Uhr der Wallbox vorgeht

    def box_time(self, timestamp):
        """Zeitstempel der Wallbox, korrigiert, falls ihre Uhr vorgeht. Aus der Zukunft kann nichts kommen."""
        try:
            seconds = timestamp_seconds(timestamp)
        except (AttributeError, TypeError, ValueError, OverflowError):
            return timestamp
        ahead = round(seconds - time.time())
        if ahead > max(5, self.clock_ahead + 5):
            self.clock_ahead = ahead
            logger.warning("Uhr der Wallbox '%s' geht %d s vor, Zeiten werden korrigiert", self.id, ahead)
        if not self.clock_ahead:
            return timestamp
        return datetime.fromtimestamp(seconds - self.clock_ahead, timezone.utc).isoformat()

    # --- Grundlegende Anmeldung ------------------------------------------------
    @on(Action.boot_notification)
    async def on_boot_notification(self, charge_point_vendor, charge_point_model, **kwargs):
        logger.info(
            "BootNotification von %s: Hersteller=%s Modell=%s Extra=%s",
            self.id, charge_point_vendor, charge_point_model, kwargs,
        )
        await log_row(
            charge_point_id=self.id,
            message_type="BootNotification",
            raw_payload=f"vendor={charge_point_vendor}, model={charge_point_model}, {kwargs}",
        )
        INFO.update(id=self.id, vendor=charge_point_vendor, model=charge_point_model, **kwargs)
        return call_result.BootNotification(
            current_time=datetime.now(timezone.utc).isoformat(),
            interval=30,  # Heartbeat-Intervall in Sekunden
            status=RegistrationStatus.accepted,
        )

    @after(Action.boot_notification)
    async def after_boot_notification(self, **kwargs):
        # Die Wattpilot schickt beim Verbinden mehrere BootNotifications kurz hintereinander;
        # Limit und Einstellungen nur einmal pro Verbindung senden bzw. lesen.
        if getattr(self, "booted", False):
            return
        self.booted = True
        LAST_PROFILE.clear()             # Limit nach (Neu-)Verbindung erneut senden
        await self.change_configuration("MeterValueSampleInterval", str(METER_VALUE_SAMPLE_INTERVAL))
        await self.read_configuration()

    async def change_configuration(self, key, value):
        """Ändert eine Einstellung der Wallbox (ChangeConfiguration) und schreibt die Antwort in die CSV."""
        try:
            res = await self.call(call.ChangeConfiguration(key=key, value=value))
            status = res.status if res else "nicht unterstützt"   # None, wenn die Wallbox mit Fehler antwortet
        except Exception as e:                                     # z.B. keine Antwort (Timeout)
            status = f"Fehler: {e!r}"
        logger.info("ChangeConfiguration %s=%s an '%s': %s", key, value, self.id, status)
        await log_row(charge_point_id=self.id, message_type="ChangeConfiguration",
                      status=status, raw_payload=f"{key}={value}")

    async def read_configuration(self):
        """Liest alle Einstellungen der Wallbox (GetConfiguration) und schreibt sie in die CSV."""
        try:
            res = await self.call(call.GetConfiguration())   # None, wenn die Wallbox mit Fehler antwortet
        except Exception as e:                                # z.B. keine Antwort (Timeout)
            res, error = None, repr(e)
        else:
            error = "nicht unterstützt" if res is None else None
        if error:
            logger.warning("GetConfiguration von '%s': %s", self.id, error)
            await log_row(charge_point_id=self.id, message_type="GetConfiguration", status=f"Fehler: {error}")
            return
        keys = res.configuration_key or []
        CONFIG[:] = keys
        logger.info("GetConfiguration von '%s': %d Einstellungen", self.id, len(keys))
        for k in keys:
            await log_row(charge_point_id=self.id, message_type="GetConfiguration",
                          status="nur lesbar" if k.get("readonly") else "änderbar",
                          raw_payload=f"{k['key']}={k.get('value', '')}")
        for k in res.unknown_key or []:
            await log_row(charge_point_id=self.id, message_type="GetConfiguration",
                          status="unbekannt", raw_payload=k)

    @on(Action.heartbeat)
    async def on_heartbeat(self):
        await log_row(charge_point_id=self.id, message_type="Heartbeat")
        return call_result.Heartbeat(current_time=datetime.now(timezone.utc).isoformat())

    # --- Status / Fehler ---------------------------------------------------
    @on(Action.status_notification)
    async def on_status_notification(self, connector_id, error_code, status, **kwargs):
        logger.info("StatusNotification: connector=%s status=%s error=%s", connector_id, status, error_code)
        if connector_id == 1:
            STATE["status"] = status
        self.box_time(kwargs.get("timestamp"))      # früh erkennen, ob die Uhr vorgeht
        await log_row(
            charge_point_id=self.id,
            message_type="StatusNotification",
            connector_id=connector_id,
            status=status,
            error_code=error_code,
            raw_payload=str(kwargs),
        )
        return call_result.StatusNotification()

    # --- Authentifizierung / Ladevorgänge -----------------------------------
    @on(Action.authorize)
    async def on_authorize(self, id_tag, **kwargs):
        await log_row(
            charge_point_id=self.id,
            message_type="Authorize",
            id_tag=id_tag,
        )
        return call_result.Authorize(id_tag_info={"status": AuthorizationStatus.accepted})

    @on(Action.start_transaction)
    async def on_start_transaction(self, connector_id, id_tag, meter_start, timestamp, **kwargs):
        global LIVE_TRANSACTION
        transaction_id, created = SESSIONS.start(self.id, connector_id, self.box_time(timestamp), meter_start)
        if created:                      # wiederholte Meldungen ändern nichts
            LIVE_TRANSACTION = (self.id, transaction_id)
            STATE["meter_start"] = STATE["energy"] = float(meter_start)
            REG.session_started()
        await log_row(
            charge_point_id=self.id,
            message_type="StartTransaction",
            connector_id=connector_id,
            id_tag=id_tag,
            meter_value=meter_start,
            transaction_id=transaction_id,
        )
        return call_result.StartTransaction(
            transaction_id=transaction_id,
            id_tag_info={"status": AuthorizationStatus.accepted},
        )

    @on(Action.stop_transaction)
    async def on_stop_transaction(self, meter_stop, timestamp, transaction_id, **kwargs):
        global LIVE_TRANSACTION
        # Wiederholte oder verspätete Stopps dürfen eine neuere Ladung nicht zurücksetzen.
        if SESSIONS.stop(self.id, transaction_id, self.box_time(timestamp), meter_stop) \
                and LIVE_TRANSACTION in (None, (self.id, transaction_id)):
            # Nach dem Ende kommen keine MeterValues mehr -> Ist-Werte auf 0 setzen
            STATE.update(energy=float(meter_stop), power_sum=0.0, current=[0.0] * 3, power=[0.0] * 3)
            LIVE_TRANSACTION = None
            REG.session_ended((SESSIONS.get(transaction_id) or {}).get("delivered_wh"))
        await log_row(
            charge_point_id=self.id,
            message_type="StopTransaction",
            meter_value=meter_stop,
            transaction_id=transaction_id,
        )
        return call_result.StopTransaction(id_tag_info={"status": AuthorizationStatus.accepted})

    # --- Messwerte (Leistung, Energie, Spannung, Strom, ...) ----------------
    @on(Action.meter_values)
    async def on_meter_values(self, connector_id, meter_value, transaction_id=None, **kwargs):
        global LIVE_TRANSACTION, _PENDING_METRIC
        if transaction_id is not None and LIVE_TRANSACTION != (self.id, transaction_id):
            meter_start = SESSIONS.resume(self.id, transaction_id)      # z.B. nach Server-Neustart
            if meter_start is not None:
                LIVE_TRANSACTION = (self.id, transaction_id)
                STATE["meter_start"] = float(meter_start)
        for mv in meter_value:
            ts = mv.get("timestamp", "")
            samples = mv.get("sampled_value", [])
            if transaction_id is not None and SESSIONS is not None:
                try:
                    sampled_at = timestamp_seconds(self.box_time(ts))
                except (ValueError, OverflowError):
                    logger.warning("Ungültiger MeterValues-Zeitstempel von '%s'", self.id)
                else:
                    SESSIONS.add_sample(self.id, connector_id, transaction_id, sampled_at,
                                        samples, REG.solar_at(sampled_at))
            saw_valid = False
            saw_offered = False
            for sample in samples:
                if update_state(sample):
                    saw_valid = True
                    if sample.get("measurand") == "Current.Offered":
                        saw_offered = True
                await log_row(
                    charge_point_id=self.id,
                    message_type="MeterValues",
                    connector_id=connector_id,
                    transaction_id=transaction_id,
                    meter_value=sample.get("value") if isinstance(sample, dict) else "",
                    raw_payload=(
                        f"measurand={sample.get('measurand', 'Energy.Active.Import.Register')}, "
                        f"unit={sample.get('unit', '')}, phase={sample.get('phase', '')}, ts={ts}"
                        if isinstance(sample, dict) else str(sample)
                    ),
                )
            if saw_valid:
                STATE["last_meter_time"] = datetime.now(timezone.utc).isoformat()
            if saw_offered and _PENDING_METRIC and not _PENDING_METRIC["applied"] and _PENDING_METRIC["cp_id"] == self.id:
                expected = 0.0 if _PENDING_METRIC["limit_a"] < 6 else _PENDING_METRIC["limit_a"]
                if abs(STATE["offered"] - expected) <= 0.1:
                    applied_at = datetime.now(timezone.utc).isoformat()
                    applied_ms = round((time.monotonic() - _PENDING_METRIC["sent_mono"]) * 1000, 1)
                    _PENDING_METRIC["applied"] = True
                    LAST_PROFILE.update(applied_at=applied_at, applied_ms=applied_ms)
                    await log_control_metric(
                        event="ProfileApplied",
                        sent_at=_PENDING_METRIC["sent_at"],
                        ack_at=_PENDING_METRIC["ack_at"],
                        applied_at=applied_at,
                        charge_point_id=self.id,
                        limit_a=_PENDING_METRIC["limit_a"],
                        status=_PENDING_METRIC["status"],
                        rtt_ms=_PENDING_METRIC["rtt_ms"],
                        applied_ms=applied_ms,
                        offered_a=STATE["offered"],
                        import_l1_a=STATE["current"][0],
                    )
        return call_result.MeterValues()

    # --- Diagnose / Firmware-Meldungen (optional, werden nur geloggt) ------
    @on(Action.diagnostics_status_notification)
    async def on_diagnostics_status_notification(self, status, **kwargs):
        await log_row(charge_point_id=self.id, message_type="DiagnosticsStatusNotification", status=status)
        return call_result.DiagnosticsStatusNotification()

    @on(Action.firmware_status_notification)
    async def on_firmware_status_notification(self, status, **kwargs):
        await log_row(charge_point_id=self.id, message_type="FirmwareStatusNotification", status=status)
        return call_result.FirmwareStatusNotification()


async def on_connect(websocket):
    """Wird bei jeder neuen Verbindung aufgerufen und startet die
    Nachrichten-Verarbeitung für diesen Charge Point."""
    # Die Charge-Point-ID steckt im Pfad, z.B. ws://host:9000/WATTPILOT01
    path = websocket.request.path if hasattr(websocket, "request") else websocket.path
    charge_point_id = path.strip("/").split("/")[-1] or "unknown"

    # Subprotokoll-Check (Wattpilot sollte "ocpp1.6" anbieten)
    requested = websocket.request.headers.get("Sec-WebSocket-Protocol", "") if hasattr(websocket, "request") else ""
    logger.info("Neue Verbindung von Charge Point '%s' (Subprotokoll: %s)", charge_point_id, requested)

    cp = WattpilotChargePoint(charge_point_id, websocket)
    CHARGE_POINTS[charge_point_id] = cp
    try:
        await cp.start()
    except websockets.exceptions.ConnectionClosed:
        logger.info("Verbindung zu '%s' getrennt", charge_point_id)
    finally:
        if CHARGE_POINTS.get(charge_point_id) is cp:     # nicht die neue Verbindung entfernen
            CHARGE_POINTS.pop(charge_point_id)
            SESSIONS.interrupt(charge_point_id)


async def main():
    global SESSIONS
    _ensure_csv_header()
    logger.info("Starte OCPP-Server auf %s:%s ...", HOST, PORT)
    logger.info("CSV-Datei: %s", CSV_FILE)
    logger.info(
        "Trage in der Wattpilot-App/Weboberfläche als OCPP-Backend ein: "
        "ws://<IP-dieses-Rechners>:%s/<CHARGEPOINT-ID>", PORT
    )

    logger.info("go-e-Schnittstelle für OpenEMS: http://<IP-dieses-Rechners>:%s/status", GOE_PORT)

    with SessionStore(SESSION_DB) as SESSIONS:
        async with websockets.serve(
            on_connect,
            HOST,
            PORT,
            subprotocols=["ocpp1.6"],
        ), await asyncio.start_server(goe_http, HOST, GOE_PORT):
            await asyncio.gather(REG.read_openems(), control_loop())  # läuft für immer


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Server beendet.")