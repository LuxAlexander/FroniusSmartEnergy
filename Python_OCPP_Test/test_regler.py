import json
import os
import unittest
from datetime import datetime, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory

# Tests dürfen weder echte Einstellungen lesen noch in logs/ schreiben
os.environ["WATTPILOT_DATA"] = TemporaryDirectory().name

import regler


def trip(**settings):
    """Zielladen: 10 kWh bis 18:00, bei 16 A einphasig dauert das rund 3 h."""
    reg = regler.Regler()
    reg.settings = {**regler.DEFAULTS, "mode": "trip", "trip_departure": "18:00", **settings}
    return reg


def at(hour, minute=0):
    return datetime(2026, 12, 10, hour, minute)


class ForecastTest(unittest.TestCase):
    def test_waits_for_sunnier_window(self):
        reg = trip(trip_forecast="08:00=100, 12:00=800, 17:00=0")
        amps, text = reg.trip(at(9), 0)
        self.assertIsNone(amps)
        self.assertIn("Prognose", text)

    def test_charges_when_remaining_sun_is_too_short(self):
        reg = trip(trip_forecast="08:00=100, 12:00=800, 17:00=0")
        self.assertEqual(reg.trip(at(12), 0)[0], 16)          # jetzt sonnigstes Fenster
        reg = trip(trip_forecast="08:00=100, 14:00=800, 15:00=0")
        self.assertEqual(reg.trip(at(9), 0)[0], 16)           # nur 1 h mehr Sonne reicht nicht

    def test_without_forecast_waits_until_latest_start(self):
        self.assertIsNone(trip().trip(at(9), 0)[0])
        self.assertEqual(trip().trip(at(16), 0)[0], 16)

    def test_invalid_forecast_is_rejected(self):
        for text in ("12=800", "12:00=-5", "25:00=1", "abc"):
            self.assertIsNotNone(regler.Regler().update_settings({"trip_forecast": text}), text)


class OverdueTest(unittest.TestCase):
    def passed(self, **settings):
        reg = trip(**settings)
        reg.check_target(at(17, 59), 200)
        reg.check_target(at(18, 1), 200)
        return reg

    def test_continue_charges_until_target(self):
        self.assertEqual(self.passed(trip_continue=True).trip(at(18, 1), 200)[0], 16)

    def test_without_continue_pauses(self):
        self.assertEqual(self.passed().trip(at(18, 1), 200)[0], 0)

    def test_message_expires_and_can_be_dismissed(self):
        reg = self.passed()
        number = reg.current_message()["id"]
        reg.dismiss(number)
        self.assertIsNone(reg.warning)
        reg = self.passed()
        reg.message = (*reg.message[:2], reg.message[2] - regler.MESSAGE_S)
        self.assertIsNone(reg.warning)
        self.assertEqual(len(reg.log), 2)          # nicht erreichbar, dann verfehlt


class OpenEmsLogTest(unittest.TestCase):
    def test_changes_are_logged(self):
        def config(**properties):
            return {"ctrlEvcs0": {"factoryId": "Controller.Evcs", "properties": properties}}
        reg = regler.Regler()
        reg.update_config(config(chargeMode="FORCE_CHARGE", apiPassword="a"))
        self.assertEqual(reg.log, [])                          # erster Stand ist die Ausgangslage
        reg.update_config(config(chargeMode="EXCESS_POWER", apiPassword="b", _lastChangeBy="owner: Owner"))
        self.assertIn('OpenEMS geändert: ctrlEvcs0.chargeMode: "FORCE_CHARGE" -> "EXCESS_POWER" (von owner: Owner)', reg.log)
        self.assertIn("OpenEMS geändert: ctrlEvcs0.apiPassword: *** -> *** (von owner: Owner)", reg.log)
        reg.log.clear()
        reg.update_config({})
        self.assertEqual(reg.log, ["OpenEMS geändert: Komponente ctrlEvcs0 gelöscht"])


class WarningTest(unittest.TestCase):
    def test_target_out_of_reach(self):
        reg = trip()
        reg.check_target(at(9), 0)
        self.assertIsNone(reg.warning)
        reg.check_target(at(17), 0)
        self.assertIn("wird nicht erreicht", reg.warning)

    def test_departure_passed_without_target(self):
        reg = trip()
        reg.check_target(at(17, 59), 9000)
        reg.check_target(at(18, 1), 9000)
        self.assertIn("nicht erreicht: 9.0 von 10.0 kWh", reg.warning)
        reg.check_target(at(18, 2), 10000)                     # Ziel doch noch erreicht
        self.assertIsNone(reg.warning)

    def test_session_ends_early(self):
        reg = trip()
        reg.session_ended(4000)
        self.assertIn("4.0 von 10.0 kWh", reg.warning)
        reg.check_target(at(9), None)                          # Meldung bleibt ohne neue Ladung
        self.assertIsNotNone(reg.warning)
        reg.session_started()
        self.assertIsNone(reg.warning)


class ModeAndValidationTest(unittest.TestCase):
    def fresh(self, **settings):
        reg = regler.Regler()
        reg.settings = {**regler.DEFAULTS, **settings}
        return reg

    def with_ems(self, reg, now, pv=0, grid=0, car=0):
        reg.ems = {
            "_sum/ProductionActivePower": pv,
            "_sum/GridActivePower": grid,
            "evcs0/ActivePower": car,
        }
        reg.ems_time = now
        reg.recent.clear()
        reg.recent.append((now, pv, max(0, car - grid)))

    def test_pv_mode_clamps_and_applies_hysteresis(self):
        now = at(12, 0)
        reg = self.fresh(mode="pv", max_current=16, hysteresis_a=2)
        self.with_ems(reg, now, pv=500, grid=880, car=1380)
        self.assertEqual(reg.decide(now, None, 0)[0], 6)
        self.with_ems(reg, now, pv=2500, grid=0, car=2500)
        reg.target = 10
        amps, _ = reg.decide(now, None, 0)
        self.assertEqual(amps, 10)  # 2500/230=10 A -> within hysteresis
        self.with_ems(reg, now, pv=5000, grid=0, car=3680)
        self.assertEqual(reg.decide(now, None, 0)[0], 16)

    def test_sofort_mode_respects_max_current_and_ignores_stale_ems(self):
        reg = self.fresh(mode="sofort", current=14, max_current=12)
        self.assertEqual(reg.decide(at(12), None, 0)[0], 12)

    def test_eco_mode_thresholds_and_min_durations(self):
        t0 = at(12, 0)
        reg = self.fresh(mode="eco", start_w=1400, stop_w=1200, min_charge_s=300, min_pause_s=300)
        self.with_ems(reg, t0, pv=1000, grid=-1000, car=0)
        self.assertEqual(reg.decide(t0, None, 0)[0], 0)
        # Surplus exceeds start_w -> starts charging
        self.with_ems(reg, t0, pv=1600, grid=-1600, car=0)
        self.assertEqual(reg.decide(t0, None, 0)[0], 6)
        # Drops below stop_w before min_charge_s -> stays charging
        t1 = t0 + timedelta(seconds=60)
        self.with_ems(reg, t1, pv=500, grid=-500, car=0)
        self.assertEqual(reg.decide(t1, None, 0)[0], 6)
        # After min_charge_s -> stops charging
        t2 = t0 + timedelta(seconds=301)
        self.with_ems(reg, t2, pv=500, grid=-500, car=0)
        self.assertEqual(reg.decide(t2, None, 0)[0], 0)
        # Rises above start_w before min_pause_s -> stays paused
        t3 = t2 + timedelta(seconds=60)
        self.with_ems(reg, t3, pv=2000, grid=-2000, car=0)
        self.assertEqual(reg.decide(t3, None, 0)[0], 0)

    def test_openems_mode_waits_and_clamps(self):
        now = at(12, 0)
        reg = self.fresh(mode="openems", max_current=10)
        self.with_ems(reg, now, pv=500)
        self.assertIsNone(reg.decide(now, None, 0)[0])
        self.assertEqual(reg.decide(now, 14, 0)[0], 10)

    def test_schedule_windows_including_midnight_wraparound(self):
        windows = [{"from": "22:00", "to": "06:00", "days": [0]}]  # Monday night -> Tuesday morning
        monday_23 = datetime(2026, 12, 7, 23, 0)   # Monday
        tuesday_02 = datetime(2026, 12, 8, 2, 0)   # Tuesday
        tuesday_12 = datetime(2026, 12, 8, 12, 0)  # Tuesday
        self.assertTrue(regler.in_window(windows, monday_23))
        self.assertTrue(regler.in_window(windows, tuesday_02))
        self.assertFalse(regler.in_window(windows, tuesday_12))
        reg = self.fresh(mode="sofort", current=10, schedule_on=True, windows=windows)
        self.assertEqual(reg.decide(tuesday_12, None, 0)[0], 0)
        self.assertEqual(reg.decide(tuesday_02, None, 0)[0], 10)

    def test_stale_openems_fallback_and_trip_continue_fallback(self):
        now = at(12, 0)
        reg = self.fresh(mode="pv", fallback_current=8, max_current=16)
        reg.ems_time = now - timedelta(seconds=regler.STALE_S + 1)
        amps, reason = reg.decide(now, None, 0)
        self.assertEqual(amps, 8)
        self.assertIn("Fallback", reason)
        # trip_continue after target reached must also respect stale OpenEMS fallback
        reg_trip = self.fresh(mode="trip", trip_target=5, trip_continue=True, fallback_current=0)
        reg_trip.ems_time = now - timedelta(seconds=regler.STALE_S + 1)
        amps, reason = reg_trip.trip(now, 6000)
        self.assertEqual(amps, 0)
        self.assertIn("Fallback", reason)

    def test_validation_rejects_bool_and_invalid_trip_unit(self):
        reg = regler.Regler()
        self.assertIsNotNone(reg.update_settings({"current": True}))
        self.assertIsNotNone(reg.update_settings({"phases": False}))
        self.assertIsNotNone(reg.update_settings({"trip_unit": "miles"}))
        self.assertIsNone(reg.update_settings({"trip_unit": "km"}))

    def test_history_file_is_pruned_on_startup(self):
        with TemporaryDirectory() as tmp:
            old_dir = regler.DATA_DIR
            regler.DATA_DIR = tmp
            try:
                old_ts = (datetime.now().astimezone() - timedelta(hours=30)).isoformat(timespec="seconds")
                new_ts = (datetime.now().astimezone() - timedelta(minutes=5)).isoformat(timespec="seconds")
                hist = Path(tmp) / "verlauf.jsonl"
                hist.write_text(
                    json.dumps({"t": old_ts, "pv": 100}) + "\n" + json.dumps({"t": new_ts, "pv": 500}) + "\n",
                    encoding="utf-8",
                )
                reg = regler.Regler()
                self.assertEqual(len(reg.samples), 1)
                lines = hist.read_text(encoding="utf-8").strip().splitlines()
                self.assertEqual(len(lines), 1)
                self.assertEqual(json.loads(lines[0])["pv"], 500)
            finally:
                regler.DATA_DIR = old_dir


if __name__ == "__main__":
    unittest.main()
