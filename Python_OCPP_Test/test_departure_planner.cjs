const assert = require('node:assert/strict');
const test = require('node:test');
const { parseForecast, decide } = require('./web/departure-planner.js');

const trace = parseForecast('0:0, 30:800, 60:0');
const base = { elapsedSeconds: 0, deadlineSeconds: 3600, targetWh: 1000, deliveredWh: 0,
  powerW: 2300, trace, currentlyEnabled: true };

test('defers to a later sunny window when the target still fits', () => {
  assert.deepEqual(decide(base), { enabled: false, reason: 'wait-for-pv' });
  assert.deepEqual(decide({ ...base, elapsedSeconds: 1800 }), { enabled: true, reason: 'solar-window' });
});

test('starts on the grid as soon as the remaining capacity is needed', () => {
  assert.deepEqual(decide({ ...base, deadlineSeconds: 1200, targetWh: 1500 }),
    { enabled: true, reason: 'unreachable' });
  assert.deepEqual(decide({ ...base, targetWh: 1800 }), { enabled: true, reason: 'charge-now' });
});

test('continues past the energy target and reports a missed deadline', () => {
  assert.deepEqual(decide({ ...base, deliveredWh: 1000 }), { enabled: true, reason: 'target-reached' });
  assert.deepEqual(decide({ ...base, elapsedSeconds: 3601 }), { enabled: true, reason: 'deadline-missed' });
});

test('rejects invalid forecasts instead of treating invalid data as zero', () => {
  for (const input of ['', '1:500', '0:-1', '0:800,0:50', '0:many']) assert.throws(() => parseForecast(input));
});

test('A/B with identical PV trace, limit, arrival, departure, target and post-target policy', t => {
  function simulate(instant) {
    let deliveredWh = 0, gridWh = 0, atTarget, stops = 0, enabled = false;
    for (let elapsedSeconds = 0; elapsedSeconds < base.deadlineSeconds; elapsedSeconds += 60) {
      const next = instant || decide({ ...base, deliveredWh, elapsedSeconds }).enabled;
      if (!next && enabled) stops++;
      enabled = next;
      if (enabled) {
        deliveredWh += base.powerW / 60;
        gridWh += (base.powerW - (elapsedSeconds < 1800 ? 0 : 800)) / 60;
      }
      if (!atTarget && deliveredWh >= base.targetWh) atTarget = { deliveredWh, gridWh };
    }
    return { atTarget, deliveredWh, gridWh, stops };
  }
  const instant = simulate(true), smart = simulate(false);
  assert.ok(instant.atTarget && smart.atTarget);
  assert.ok(Math.abs(instant.atTarget.deliveredWh - smart.atTarget.deliveredWh) < 1e-6);
  assert.ok(smart.atTarget.gridWh < instant.atTarget.gridWh);
  assert.ok(smart.deliveredWh > base.targetWh);
  t.diagnostic(`Grid energy at target (model): ${Math.round(instant.atTarget.gridWh)} Wh Instant vs ${Math.round(smart.atTarget.gridWh)} Wh Ready by Departure`);
});
