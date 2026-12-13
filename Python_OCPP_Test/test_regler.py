import os
import unittest
from datetime import datetime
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


if __name__ == "__main__":
    unittest.main()
