"""Tests für HTTP-Härtung, go-e-Kodierung, OCPP-Konformität und Latenzmessung."""
import asyncio
import csv
import json
import os
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

os.environ["WATTPILOT_DATA"] = TemporaryDirectory().name

from ocpp.v16.enums import ConfigurationStatus

import OCPP

with patch("sys.argv", ["client.py"]):
    from client import Wallbox


async def raw_http(port, method, path, body=None, headers=None):
    reader, writer = await asyncio.open_connection("127.0.0.1", port)
    try:
        hdrs = {"Host": "localhost"}
        if body is not None:
            raw_body = body if isinstance(body, bytes) else json.dumps(body).encode("utf-8")
            hdrs["Content-Type"] = "application/json"
            hdrs["Content-Length"] = str(len(raw_body))
        else:
            raw_body = b""
        if headers:
            hdrs.update(headers)
        head = f"{method} {path} HTTP/1.1\r\n" + "".join(f"{k}: {v}\r\n" for k, v in hdrs.items()) + "\r\n"
        writer.write(head.encode("latin-1") + raw_body)
        await writer.drain()
        response = await reader.read()
    finally:
        writer.close()
        await writer.wait_closed()
    raw_head, raw_payload = response.split(b"\r\n\r\n", 1)
    status_line = raw_head.decode("latin-1").splitlines()[0]
    status_code = int(status_line.split()[1])
    return status_code, raw_head.decode("latin-1"), json.loads(raw_payload.decode("utf-8"))


class GoeStatusTest(unittest.TestCase):
    def test_phase_bitmask_idle_single_and_three_phase(self):
        base = {
            "status": "Available", "meter_start": 0.0, "energy": 4110.0, "offered": 16.0,
            "current": [0.0, 0.0, 0.0], "power": [0.0, 0.0, 0.0], "power_sum": 0.0,
            "frequency": 50.0, "power_offered": 11040.0, "last_meter_time": None,
        }
        with patch.object(OCPP, "STATE", dict(base)):
            st = OCPP.goe_status()
            self.assertEqual(int(st["pha"]), 0b001111)  # idle reports 1 phase
            self.assertEqual(st["nrg"][:3], [230, 230, 230])
            self.assertEqual(st["eto"], "41")
        with patch.object(OCPP, "STATE", {**base, "current": [15.0, 0.0, 0.0], "power": [3450.0, 0.0, 0.0], "power_sum": 3450.0}):
            st = OCPP.goe_status()
            self.assertEqual(int(st["pha"]), 0b001111)  # L1 active
        with patch.object(OCPP, "STATE", {**base, "current": [10.0, 10.0, 10.0], "power": [2300.0, 2300.0, 2300.0], "power_sum": 6900.0}):
            st = OCPP.goe_status()
            self.assertEqual(int(st["pha"]), 0b111111)  # L1, L2, L3 active


class HttpHardeningTest(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.tmp = TemporaryDirectory()
        self.server = await asyncio.start_server(OCPP.goe_http, "127.0.0.1", 0)
        self.port = self.server.sockets[0].getsockname()[1]
        self.orig_data_dir = OCPP.REG.__dict__.copy()

    async def asyncTearDown(self):
        self.server.close()
        await self.server.wait_closed()
        self.tmp.cleanup()

    async def test_settings_and_dismiss_require_post_json(self):
        code, headers, _ = await raw_http(self.port, "GET", "/settings?d={}")
        self.assertEqual(code, 405)
        self.assertNotIn("Access-Control-Allow-Origin: *", headers)
        code, _, _ = await raw_http(self.port, "GET", "/dismiss?id=1")
        self.assertEqual(code, 405)
        code, _, _ = await raw_http(self.port, "POST", "/settings", body=b"{broken")
        self.assertEqual(code, 400)
        with patch("regler.DATA_DIR", self.tmp.name):
            code, _, body = await raw_http(self.port, "POST", "/settings", body={"mode": "sofort", "current": 10})
        self.assertEqual(code, 200)
        self.assertIsNone(body["error"])
        self.assertEqual(body["settings"]["mode"], "sofort")

    async def test_history_validation_and_unknown_path(self):
        code, _, _ = await raw_http(self.port, "GET", "/history?min=abc")
        self.assertEqual(code, 400)
        code, _, _ = await raw_http(self.port, "GET", "/history?min=99999")
        self.assertEqual(code, 400)
        code, _, _ = await raw_http(self.port, "GET", "/nope")
        self.assertEqual(code, 404)

    async def test_ip_allowlist_for_goe_endpoints(self):
        with patch.object(OCPP, "ALLOW_GOE_IPS", "192.0.2.10"):
            # Loopback is always allowed
            self.assertTrue(OCPP._goe_ip_allowed("127.0.0.1"))
            self.assertTrue(OCPP._goe_ip_allowed("192.0.2.10"))
            self.assertFalse(OCPP._goe_ip_allowed("192.0.2.99"))
            self.assertFalse(OCPP._goe_ip_allowed("10.0.0.5"))
        with patch.object(OCPP, "_goe_ip_allowed", return_value=False):
            code, _, _ = await raw_http(self.port, "GET", "/status")
            self.assertEqual(code, 403)
            code, _, _ = await raw_http(self.port, "GET", "/mqtt?payload=amp=10")
            self.assertEqual(code, 403)


class OcppConformanceAndMetricsTest(unittest.IsolatedAsyncioTestCase):
    async def test_malformed_meter_values_preserve_last_valid_state(self):
        state = {
            "status": "Charging", "meter_start": 100.0, "energy": 500.0, "offered": 16.0,
            "current": [10.0, 0.0, 0.0], "power": [2300.0, 0.0, 0.0], "power_sum": 2300.0,
            "frequency": 50.0, "power_offered": 11040.0, "last_meter_time": None,
        }
        with patch.object(OCPP, "STATE", state):
            self.assertFalse(OCPP.update_state({"measurand": "Current.Import", "phase": "L1", "value": "abc"}))
            self.assertFalse(OCPP.update_state({"measurand": "Current.Import", "phase": "L1", "value": "NaN"}))
            self.assertFalse(OCPP.update_state({"measurand": "Power.Active.Import", "value": "Infinity"}))
            self.assertFalse(OCPP.update_state({"measurand": "Energy.Active.Import.Register", "value": "-5"}))
            self.assertFalse(OCPP.update_state("not-a-dict"))
            self.assertEqual(OCPP.STATE["current"][0], 10.0)
            self.assertEqual(OCPP.STATE["power_sum"], 2300.0)
            self.assertEqual(OCPP.STATE["energy"], 500.0)

    async def test_simulator_change_configuration(self):
        wb = Wallbox("SIM", None)
        ok = await wb.on_change_configuration("MeterValueSampleInterval", "10")
        self.assertEqual(ok.status, ConfigurationStatus.accepted)
        self.assertEqual(wb.sample_interval, 10)
        bad = await wb.on_change_configuration("MeterValueSampleInterval", "0")
        self.assertEqual(bad.status, ConfigurationStatus.rejected)
        self.assertEqual(wb.sample_interval, 10)
        unknown = await wb.on_change_configuration("UnknownKey", "1")
        self.assertEqual(unknown.status, ConfigurationStatus.not_supported)

    async def test_control_metrics_records_sent_and_applied(self):
        class FakeReply:
            status = "Accepted"

        class FakeCP:
            id = "SIM"

            async def call(self, _req):
                await asyncio.sleep(0.01)
                return FakeReply()

        with TemporaryDirectory() as tmp:
            metrics_path = Path(tmp) / "control_metrics.csv"
            csv_path = Path(tmp) / "events.csv"
            state = {
                "status": "Charging", "meter_start": 0.0, "energy": 100.0, "offered": 16.0,
                "current": [10.0, 0.0, 0.0], "power": [2300.0, 0.0, 0.0], "power_sum": 2300.0,
                "frequency": 50.0, "power_offered": 11040.0, "last_meter_time": None,
            }
            with patch.object(OCPP, "CONTROL_METRICS_FILE", str(metrics_path)), \
                    patch.object(OCPP, "CSV_FILE", str(csv_path)), \
                    patch.object(OCPP, "CHARGE_POINTS", {"SIM": FakeCP()}), \
                    patch.object(OCPP, "STATE", state), \
                    patch.object(OCPP, "LAST_PROFILE", {}), \
                    patch.object(OCPP, "_PENDING_METRIC", None), \
                    patch.object(OCPP, "SESSIONS", None):
                await OCPP.send_limit(10)
                self.assertIn("rtt_ms", OCPP.LAST_PROFILE)
                self.assertIsNone(OCPP.LAST_PROFILE["applied_ms"])
                cp = OCPP.WattpilotChargePoint("SIM", None)
                await cp.on_meter_values(
                    connector_id=1,
                    meter_value=[{
                        "timestamp": "2026-12-20T12:00:00Z",
                        "sampled_value": [
                            {"measurand": "Current.Offered", "unit": "A", "value": "10.00"},
                            {"measurand": "Current.Import", "unit": "A", "phase": "L1", "value": "9.95"},
                        ],
                    }],
                )
                self.assertIsNotNone(OCPP.LAST_PROFILE["applied_ms"])
                self.assertIsNotNone(OCPP.STATE["last_meter_time"])
            with open(metrics_path, encoding="utf-8") as f:
                rows = list(csv.DictReader(f))
            self.assertEqual([r["event"] for r in rows], ["ProfileSent", "ProfileApplied"])
            self.assertEqual(rows[1]["offered_a"], "10.0")
            self.assertEqual(rows[1]["import_l1_a"], "9.95")


if __name__ == "__main__":
    unittest.main()
