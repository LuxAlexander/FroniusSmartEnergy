import asyncio
import json
import os
import time
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from datetime import datetime, timezone
from unittest.mock import patch

# Tests dürfen weder echte Einstellungen lesen noch in logs/ schreiben
os.environ["WATTPILOT_DATA"] = TemporaryDirectory().name

import websockets
from ocpp.v16 import ChargePoint, call

import OCPP
from charging_sessions import timestamp_seconds

with patch('sys.argv', ['client.py']):
    from client import Wallbox


class ChargingHistoryTest(unittest.IsolatedAsyncioTestCase):
    def test_simulator_meter_never_loses_energy_during_pause(self):
        cp = Wallbox('SIM', None)
        cp.limit_a = 0
        start = cp.energy
        with patch('client.random.uniform', return_value=-0.3):
            readings = cp.measure(30)
        meter, = [v for v in readings if v['measurand'] == 'Energy.Active.Import.Register']
        self.assertEqual(cp.energy, start)
        self.assertEqual(float(meter['value']), start)

    async def test_completed_ocpp_session_survives_server_restart(self):
        with TemporaryDirectory() as folder, patch.object(OCPP, 'CSV_FILE', str(Path(folder) / 'test.csv')):
            db = Path(folder) / 'sessions.sqlite3'
            OCPP._ensure_csv_header()
            with OCPP.SessionStore(db) as store, patch.object(OCPP, 'SESSIONS', store):
                async with websockets.serve(OCPP.on_connect, '127.0.0.1', 0, subprotocols=['ocpp1.6']) as server:
                    port = server.sockets[0].getsockname()[1]
                    async with websockets.connect(f'ws://127.0.0.1:{port}/SIM', subprotocols=['ocpp1.6']) as socket:
                        cp = ChargePoint('SIM', socket)
                        reader = asyncio.create_task(cp.start())
                        try:
                            start = call.StartTransaction(1, 'test', 4100, '2026-01-01T10:00:00Z')
                            tid = (await cp.call(start)).transaction_id
                            self.assertEqual((await cp.call(start)).transaction_id, tid)
                            for t, wh, pv in [('10:00:00', 4100, 500), ('10:01:00', 4140, 500),
                                              ('10:02:00', 4180, None), ('10:03:00', 4200, 500)]:
                                stamp = f'2026-01-01T{t}Z'
                                await self.send_meter_values(cp, tid, stamp, wh, pv)
                            self.assertEqual((await cp.call(start)).transaction_id, tid)
                            self.assertEqual(OCPP.STATE['energy'], 4200)
                            self.assertEqual(OCPP.live_session()['delivered_wh'], 100)
                            self.assertEqual(OCPP.live_session()['transaction_id'], tid)
                            stop = call.StopTransaction(4200, '2026-01-01T10:03:00Z', tid)
                            await cp.call(stop)
                            self.assertIsNone(OCPP.live_session())
                            await cp.call(stop)
                        finally:
                            reader.cancel()
                            await asyncio.gather(reader, return_exceptions=True)
            with OCPP.SessionStore(db) as store, patch.object(OCPP, 'SESSIONS', store):
                async with await asyncio.start_server(OCPP.goe_http, '127.0.0.1', 0) as server:
                    port = server.sockets[0].getsockname()[1]
                    reader, writer = await asyncio.open_connection('127.0.0.1', port)
                    writer.write(b'GET /sessions HTTP/1.1\r\nHost: localhost\r\n\r\n')
                    await writer.drain()
                    response = await reader.read()
                    writer.close()
                    await writer.wait_closed()
            headers, body = response.split(b'\r\n\r\n', 1)
            self.assertTrue(headers.startswith(b'HTTP/1.1 200'))
            record, = json.loads(body)['sessions']
            self.assertEqual((record['station'], record['status'], record['delivered_wh']), ('SIM', 'completed', 100))
            self.assertEqual(record['transaction_id'], tid)
            self.assertEqual((record['pv_wh'], record['grid_wh'], record['unattributed_wh']), (10, 30, 60))
            self.assertEqual(record['coverage_seconds'], 60)
            self.assertEqual(record['max_w'], 2000)

    async def send_meter_values(self, cp, tid, stamp, wh, pv):
        data = [{'timestamp': stamp, 'sampled_value': [
            {'value': str(wh / 1000), 'measurand': 'Energy.Active.Import.Register', 'unit': 'kWh'},
            {'value': '2', 'measurand': 'Power.Active.Import', 'unit': 'kW'},
        ]}]
        point = (timestamp_seconds(stamp), pv) if pv is not None else None
        with patch.object(OCPP.REG, 'solar_at', return_value=point):
            await cp.call(call.MeterValues(1, data, transaction_id=tid))

    async def test_unclosed_session_is_interrupted_after_restart(self):
        with TemporaryDirectory() as folder:
            db = Path(folder) / 'sessions.sqlite3'
            with OCPP.SessionStore(db) as store:
                tid, _ = store.start('SIM', 1, '2026-01-01T10:00:00Z', 4100)
            with OCPP.SessionStore(db) as store:
                record, = store.recent()
                self.assertEqual((record['transaction_id'], record['status'], record['delivered_wh']),
                                 (tid, 'interrupted', None))

    async def test_running_session_continues_after_restart(self):
        with TemporaryDirectory() as folder:
            db = Path(folder) / 'sessions.sqlite3'
            with OCPP.SessionStore(db) as store:
                old, _ = store.start('SIM', 1, '2026-01-01T09:00:00Z', 4000)
                tid, _ = store.start('SIM', 1, '2026-01-01T10:00:00Z', 4100)
            with OCPP.SessionStore(db) as store:
                self.assertIsNone(store.resume('SIM', old))
                self.assertEqual(store.resume('SIM', tid), 4100)
                self.assertEqual(store.get(tid)['status'], 'active')

    def test_fast_wallbox_clock_is_corrected(self):
        cp = OCPP.WattpilotChargePoint('SIM', None)
        ahead = datetime.fromtimestamp(time.time() + 342, timezone.utc).isoformat()
        self.assertAlmostEqual(timestamp_seconds(cp.box_time(ahead)), time.time(), delta=2)
        self.assertEqual(cp.box_time('2026-01-01T10:00:00Z')[:19], '2026-01-01T09:54:18')

    def test_solar_share_uses_grid_meter(self):
        reg = OCPP.Regler()
        for pv, grid, car, expected in [(500, 880, 1380, 500), (800, -300, 400, 400), (None, 1380, 1380, None)]:
            reg.ems = {'_sum/ProductionActivePower': pv, '_sum/GridActivePower': grid, 'evcs0/ActivePower': car}
            reg.ems_time = datetime.now()
            reg.update_solar()
            self.assertEqual(reg.solar and reg.solar[1], expected)


if __name__ == '__main__':
    unittest.main()
