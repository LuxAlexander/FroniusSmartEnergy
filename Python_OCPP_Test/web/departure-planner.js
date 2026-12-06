/* Scripted PV forecast and one-phase departure scheduling; no device I/O. */
(function (root) {
  'use strict';

  function parseForecast(text) {
    const slots = text.trim().split(',').map(part => {
      const match = /^(\d+)\s*:\s*(\d+)$/.exec(part.trim());
      if (!match) throw new Error('PV-Prognose: Minuten:Watt angeben, z. B. 0:0, 10:800.');
      return { from: Number(match[1]) * 60, pvW: Number(match[2]) };
    });
    if (slots.length > 100 || slots[0].from !== 0 || !slots.every(({from, pvW}, i) =>
      Number.isSafeInteger(from) && Number.isSafeInteger(pvW) && (i === 0 || from > slots[i - 1].from))) {
      throw new Error('PV-Prognose: mit Minute 0 beginnen und Zeitpunkte aufsteigend angeben (max. 100).');
    }
    return slots;
  }

  function decide({ elapsedSeconds, deadlineSeconds, targetWh, deliveredWh, powerW, trace }) {
    const remainingWh = targetWh - deliveredWh;
    if (remainingWh <= 0) return { enabled: true, reason: 'target-reached' };
    const remainingSeconds = deadlineSeconds - elapsedSeconds;
    if (remainingSeconds <= 0) return { enabled: true, reason: 'deadline-missed' };
    const requiredSeconds = remainingWh * 3600 / powerW;
    if (requiredSeconds > remainingSeconds) return { enabled: true, reason: 'unreachable' };

    const windows = trace.map(({from, pvW}, i) => ({
      start: Math.max(from, elapsedSeconds),
      end: Math.min(trace[i + 1]?.from ?? deadlineSeconds, deadlineSeconds),
      pv: Math.min(powerW, pvW),
    })).filter(({start, end}) => end > start);
    const current = windows[0];
    // Wait only while strictly better windows leave enough time. One minute of margin
    // accounts for the prototype's meter interval and avoids waiting until the last tick.
    const betterTime = windows.filter(({pv}) => pv > current.pv)
      .reduce((seconds, {start, end}) => seconds + end - start, 0);
    if (betterTime >= requiredSeconds + 60) return { enabled: false, reason: 'wait-for-pv' };
    return { enabled: true, reason: current.pv > 0 ? 'solar-window' : 'charge-now' };
  }

  const api = { parseForecast, decide };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  else root.DeparturePlanner = api;
})(globalThis);
