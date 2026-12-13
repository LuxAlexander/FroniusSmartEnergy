"""Dauerhafte OCPP-Ladevorgänge; unabhängig vom Live-Zustand der Wallbox."""

from datetime import datetime, timezone
import math
import sqlite3

MAX_SAMPLE_GAP_SECONDS = 75  # toleriert auch den 60-s-Takt des Simulators


def timestamp_seconds(value):
    stamp = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if stamp.tzinfo is None:
        raise ValueError("Zeitstempel ohne Zeitzone")
    return stamp.timestamp()


def meter_readings(samples):
    """Gesamtleistung (W) und Energieregister (Wh), ohne Phasen doppelt zu zählen."""
    power = energy = None
    for sample in samples:
        if sample.get("phase") or sample.get("format", "Raw") != "Raw":
            continue
        try:
            value = float(sample["value"])
        except (KeyError, TypeError, ValueError):
            continue
        if not math.isfinite(value):
            continue
        measurand = sample.get("measurand", "Energy.Active.Import.Register")
        unit = sample.get("unit", "Wh")  # OCPP-Standardwert
        if measurand == "Power.Active.Import" and unit in ("W", "kW"):
            power = max(0, value * (1000 if unit == "kW" else 1))
        elif measurand == "Energy.Active.Import.Register" and unit in ("Wh", "kWh") and value >= 0:
            energy = value * (1000 if unit == "kWh" else 1)
    return power, energy


class SessionStore:
    def __init__(self, path):
        self.db = sqlite3.connect(path)
        self.db.row_factory = sqlite3.Row
        try:
            self.db.execute("PRAGMA foreign_keys = ON")
            with self.db:
                self.db.execute("""
                    CREATE TABLE IF NOT EXISTS charging_sessions (
                        transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
                        station TEXT NOT NULL,
                        connector INTEGER NOT NULL,
                        started REAL NOT NULL,
                        ended REAL,
                        meter_start_wh INTEGER NOT NULL,
                        meter_stop_wh INTEGER,
                        status TEXT NOT NULL CHECK(status IN ('active', 'interrupted', 'completed')),
                        UNIQUE(station, connector, started, meter_start_wh)
                    )
                """)
                self.db.execute("""
                    CREATE TABLE IF NOT EXISTS charging_samples (
                        transaction_id INTEGER NOT NULL REFERENCES charging_sessions(transaction_id),
                        sampled_at REAL NOT NULL,
                        power_w REAL,
                        energy_wh REAL,
                        pv_received_at REAL,
                        pv_w REAL,
                        PRIMARY KEY(transaction_id, sampled_at)
                    )
                """)
                self.db.execute("UPDATE charging_sessions SET status = 'interrupted' WHERE status = 'active'")
        except Exception:
            self.db.close()
            raise

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.db.close()

    def start(self, station, connector, timestamp, meter_start):
        started = timestamp_seconds(timestamp)
        key = (station, connector, started, meter_start)
        with self.db:
            cursor = self.db.execute("""
                INSERT INTO charging_sessions (station, connector, started, meter_start_wh, status)
                VALUES (?, ?, ?, ?, 'active')
                ON CONFLICT(station, connector, started, meter_start_wh) DO NOTHING
            """, key)
            if cursor.rowcount:
                tid = cursor.lastrowid
                self.db.execute("""
                    UPDATE charging_sessions SET status = 'interrupted'
                    WHERE station = ? AND connector = ? AND started <= ?
                        AND transaction_id != ? AND status = 'active'
                """, (station, connector, started, tid))
                return tid, True
            tid = self.db.execute("""
                SELECT transaction_id FROM charging_sessions
                WHERE station = ? AND connector = ? AND started = ? AND meter_start_wh = ?
            """, key).fetchone()[0]
            return tid, False

    def stop(self, station, transaction_id, timestamp, meter_stop):
        ended = timestamp_seconds(timestamp)
        with self.db:
            cursor = self.db.execute("""
                UPDATE charging_sessions SET ended = ?, meter_stop_wh = ?, status = 'completed'
                WHERE station = ? AND transaction_id = ? AND status != 'completed' AND started <= ?
            """, (ended, meter_stop, station, transaction_id, ended))
            return cursor.rowcount > 0

    def interrupt(self, station):
        with self.db:
            self.db.execute("UPDATE charging_sessions SET status = 'interrupted' WHERE station = ? AND status = 'active'",
                            (station,))

    def add_sample(self, station, connector, transaction_id, sampled_at, samples, pv):
        power, energy = meter_readings(samples)
        pv_at, pv_w = pv if pv is not None else (None, None)
        with self.db:
            self.db.execute("""
                INSERT INTO charging_samples (transaction_id, sampled_at, power_w, energy_wh, pv_received_at, pv_w)
                SELECT transaction_id, ?, ?, ?, ?, ? FROM charging_sessions
                WHERE transaction_id = ? AND station = ? AND connector = ?
                    AND started <= ? AND (ended IS NULL OR ended >= ?)
                ON CONFLICT(transaction_id, sampled_at) DO NOTHING
            """, (sampled_at, power, energy, pv_at, pv_w, transaction_id, station, connector, sampled_at, sampled_at))

    def resume(self, station, transaction_id):
        """Nach Neustart oder Verbindungsabbruch weiterführen; liefert den Startzählerstand.
        Nur die neueste, noch nicht beendete Ladung der Station kann weiterlaufen."""
        with self.db:
            row = self.db.execute("""
                SELECT transaction_id, meter_start_wh, status FROM charging_sessions
                WHERE station = ? ORDER BY transaction_id DESC LIMIT 1
            """, (station,)).fetchone()
            if row is None or row["transaction_id"] != transaction_id or row["status"] == "completed":
                return None
            self.db.execute("UPDATE charging_sessions SET status = 'active' WHERE transaction_id = ?",
                            (transaction_id,))
            return row["meter_start_wh"]

    def solar_split(self, transaction_id, start, end, meter_start, meter_stop):
        delivered = meter_stop - meter_start if meter_stop is not None and 0 <= meter_start <= meter_stop else None
        pv = grid = covered = 0.0
        if delivered is not None:
            samples = self.db.execute("""
                SELECT sampled_at, power_w, energy_wh, pv_w FROM charging_samples
                WHERE transaction_id = ? AND sampled_at BETWEEN ? AND ? ORDER BY sampled_at
            """, (transaction_id, start, end)).fetchall()
            for left, right in zip(samples, samples[1:]):
                dt = right[0] - left[0]
                if not 0 < dt <= MAX_SAMPLE_GAP_SECONDS or None in (*left, *right):
                    continue
                p0, e0, pv0 = left[1:]
                p1, e1, pv1 = right[1:]
                if not meter_start <= e0 <= e1 <= meter_stop:
                    continue
                # Mittlere gemessene Leistung schätzt den Anteil; das Energieregister liefert die Wh.
                if p0 + p1 == 0 and e1 > e0:
                    continue
                wh = e1 - e0
                solar = wh * (min(p0, pv0) + min(p1, pv1)) / (p0 + p1) if p0 + p1 else 0
                pv += solar
                grid += wh - solar
                covered += dt
            # Bei Zählersprüngen darf die Zuordnung den gültigen Gesamtwert nicht übersteigen.
            if pv + grid > delivered + 1e-6:
                pv = grid = covered = 0.0
        return dict(delivered_wh=delivered, pv_wh=pv if covered else None, grid_wh=grid if covered else None,
                    unattributed_wh=max(0, delivered - pv - grid) if delivered is not None else None,
                    coverage_seconds=covered)

    def _record(self, row):
        session = dict(row)
        tid = session["transaction_id"]
        start, end = session.pop("started"), session.pop("ended")
        meter_start, meter_stop = session.pop("meter_start_wh"), session.pop("meter_stop_wh")
        split_end = end
        if meter_stop is None:                  # noch offen: Stand der letzten Messung verwenden
            last = self.db.execute("""
                SELECT sampled_at, energy_wh FROM charging_samples
                WHERE transaction_id = ? AND energy_wh IS NOT NULL ORDER BY sampled_at DESC LIMIT 1
            """, (tid,)).fetchone()
            if last:
                split_end, meter_stop = last
        session.update(
            started_at=datetime.fromtimestamp(start, timezone.utc).isoformat(),
            ended_at=datetime.fromtimestamp(end, timezone.utc).isoformat() if end is not None else None,
            duration_seconds=end - start if end is not None else None,
            max_w=self.db.execute("SELECT MAX(power_w) FROM charging_samples WHERE transaction_id = ?",
                                  (tid,)).fetchone()[0],
            **self.solar_split(tid, start, split_end, meter_start, meter_stop),
        )
        return session

    def get(self, transaction_id):
        row = self.db.execute("SELECT * FROM charging_sessions WHERE transaction_id = ?", (transaction_id,)).fetchone()
        return self._record(row) if row else None

    def recent(self, limit=500):
        rows = self.db.execute("SELECT * FROM charging_sessions ORDER BY started DESC, transaction_id DESC LIMIT ?",
                               (limit,)).fetchall()
        return [self._record(row) for row in rows]
