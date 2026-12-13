"""Prüft nur lesend die Verbindung zum OpenEMS aus der .env und zeigt, wo es hakt.

Start:  python check_openems.py     (die Ausgabe landet auch in logs/check_openems.txt, ohne Passwort)
"""
import asyncio
import json
import re
import socket
import struct
import uuid
from pathlib import Path

import websockets

ROOT = Path(__file__).parent
lines = []


def out(*parts):
    text = " ".join(str(p) for p in parts)
    print(text)
    lines.append(text)


def call(method, params):
    return {"jsonrpc": "2.0", "id": str(uuid.uuid4()), "method": method, "params": params}


def port_state(host, port):
    try:
        with socket.create_connection((host, port), timeout=3):
            return "offen"
    except ConnectionRefusedError:
        return "abgelehnt"
    except OSError:
        return "keine Antwort"


def own_address(host):
    """Welche eigene Adresse Windows für den Weg zum Ziel verwendet."""
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        try:
            s.connect((host, 1))
            return s.getsockname()[0]
        except OSError:
            return "unbekannt"


def modbus_read(host, port, unit, register, count):
    """Liest Holding-Register (Funktion 3, nur lesend). Gibt die Bytes zurück oder None."""
    try:
        with socket.create_connection((host, port), timeout=3) as s:
            s.sendall(struct.pack(">HHHBBHH", 1, 0, 6, unit, 3, register, count))
            data = b""
            while len(data) < 9 or (data[7] == 3 and len(data) < 9 + data[8]):
                chunk = s.recv(256)
                if not chunk:
                    return None
                data += chunk
            return data[9:] if data[7] == 3 else None
    except OSError:
        return None


def probe_fronius(host):
    """Sucht an der Adresse nach SunSpec-Geräten: welcher Port und welche Unit-ID antworten?"""
    out(f"7. Direkte Modbus-Abfrage an {host}:")
    for port in (502, 1502):
        state = port_state(host, port)
        out(f"   Port {port}: {state}")
        if state != "offen":
            continue
        for unit in (1, 200, 240):
            if modbus_read(host, port, unit, 40000, 2) != b"SunS":
                out(f"      Unit-ID {unit}: keine SunSpec-Antwort")
                continue
            name = modbus_read(host, port, unit, 40004, 32) or b""          # Hersteller, Modell
            maker, model = (name[i:i + 32].rstrip(b"\0 ").decode(errors="replace") for i in (0, 32))
            out(f"      Unit-ID {unit}: {maker} {model}")


async def check(env):
    host = env.get("OPENEMS_IP", "")
    if not host:
        return out("OPENEMS_IP in der .env ist leer: es wird das lokale OpenEMS verwendet.")
    port = int(env.get("OPENEMS_PORT") or 8075)
    edge_id, evcs = env.get("OPENEMS_EDGE") or "0", env.get("OPENEMS_EVCS") or "evcs0"
    out("1. Eigene Adresse:", own_address(host), "| Ziel:", host)
    states = {p: port_state(host, p) for p in sorted({port, 8075, 8085, 8080, 8079, 8082})}
    out("2. Ports:", ", ".join(f"{p} {s}" for p, s in states.items()))
    if states[port] != "offen":
        return out(f"-> Port {port} ist nicht offen. Netz (WLAN) oder Port in der .env prüfen.")

    async with websockets.connect(f"ws://{host}:{port}", max_size=None, open_timeout=8) as ws:
        async def rpc(request):
            await ws.send(json.dumps(request))
            while True:
                message = json.loads(await asyncio.wait_for(ws.recv(), 10))
                if message.get("id") == request["id"]:
                    return message

        out("3. Websocket: verbunden")
        reply = await rpc(call("authenticateWithPassword", {"password": env.get("OPENEMS_PASSWORD", "")}))
        if "error" in reply:
            return out("4. Anmeldung abgelehnt:", reply["error"].get("message"))
        result = reply["result"]
        out("4. Angemeldet, Rolle:", result.get("user", {}).get("globalRole"),
            "| Edges:", [(e.get("id"), e.get("isOnline")) for e in result.get("edges", [])][:10])

        async def edge(method, params):
            message = await rpc(call("edgeRpc", {"edgeId": edge_id, "payload": call(method, params)}))
            return message.get("error") or message["result"]["payload"].get("result")

        config = await edge("getEdgeConfig", {})
        if "components" not in (config or {}):
            return out(f"5. Edge '{edge_id}' liefert keine Konfiguration:", str(config)[:300])
        components = {k: v.get("factoryId") for k, v in config["components"].items() if not k.startswith("_")}
        out("5. Komponenten:", json.dumps(components, ensure_ascii=False))
        if evcs not in components:
            out(f"   -> Es gibt keine Ladestation '{evcs}' (OPENEMS_EVCS in der .env).")
        # Messgeräte und ihre Modbus-Verbindungen: Einstellungen und Zustand (keine Passwörter)
        devices = [k for k, v in components.items() if any(w in (v or "") for w in ("Modbus.Tcp", "Fronius", "Meter."))]
        for k in devices:
            props = config["components"][k].get("properties", {})
            out(f"   {k} ({components[k]}):",
                {p: props[p] for p in ("enabled", "ip", "port", "modbus.id", "modbusUnitId", "type") if p in props})
        modbus_hosts = {config["components"][k].get("properties", {}).get("ip")
                        for k, v in components.items() if v == "Bridge.Modbus.Tcp"}
        watch = [f"{k}/{c}" for k in devices for c in ("State", "ActivePower", "ModbusCommunicationFailed")]
        channels = ["_sum/State", "_sum/ProductionActivePower", "_sum/GridActivePower",
                    "_sum/ConsumptionActivePower", "_sum/GridBuyPrice", f"{evcs}/Status", f"{evcs}/ActivePower"] + watch
        await edge("subscribeChannels", {"count": 0, "channels": channels})
        while True:
            message = json.loads(await asyncio.wait_for(ws.recv(), 10))
            payload = message.get("params", {}).get("payload", {})
            if payload.get("method") == "currentData":
                out("6. Messwerte (State 0 = ok, 3 = Fehler):", json.dumps(payload["params"], indent=1))
                break
    for address in modbus_hosts:
        if address and address[0].isdigit():                  # Platzhalter wie "inverter" überspringen
            probe_fronius(address)


def main():
    try:
        text = (ROOT / ".env").read_text(encoding="utf-8-sig")
    except OSError:
        return print("Keine .env gefunden (Vorlage: .env.example).")
    env = {k: v.strip().strip("\"'") for k, v in re.findall(r"^\s*([A-Z_]+)\s*=(.*)$", text, re.M)}
    try:
        asyncio.run(check(env))
    except Exception as e:                      # jede Störung soll in der Ausgabe stehen
        out("Abbruch:", type(e).__name__, e)
    (ROOT / "logs").mkdir(exist_ok=True)
    (ROOT / "logs" / "check_openems.txt").write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
