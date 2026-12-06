// Test the existing inline dashboard script without starting OpenEMS or a browser.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const vm = require('node:vm');

const html = fs.readFileSync(path.join(__dirname, 'web', 'index.html'), 'utf8');

function dashboard({ stubEdge = true } = {}) {
  const fields = new Map();
  const element = id => {
    if (!fields.has(id)) fields.set(id, { value: '', textContent: '', hidden: false });
    return fields.get(id);
  };
  const rpc = [];
  const ctx = vm.createContext({
    document: { getElementById: element, querySelectorAll: () => [] },
    setInterval() {}, WebSocket: class {}, flash: rpc,
    crypto: require('node:crypto'),
    DeparturePlanner: require('./web/departure-planner.js'), addEventListener() {},
    fetch: () => new Promise(() => {}),
  });
  const script = html.split('<script>')[1].split('</script>')[0];
  vm.runInContext(script, ctx);
  if (stubEdge) vm.runInContext('edgeRpc = async (method, params) => flash.push([method, JSON.parse(JSON.stringify(params))]);', ctx);
  return { element, rpc, ctx };
}

function configure(element, mode, min = '1380') {
  element('c-enabled').value = 'true';
  element('c-mode').value = mode;
  element('c-min').value = min;
  element('c-force').value = '2300';
  element('c-limit').value = '0';
}

test('dashboard names the supported charging modes and explains grid assistance', () => {
  assert.ok(html.includes('Sofortladen'));
  assert.ok(html.includes('PV-unterstützt'));
  const { element } = dashboard();
  configure(element, 'EXCESS_POWER');
  element('c-mode').onchange();
  assert.match(element('c-mode-help').textContent, /Netz/);
});

test('PV-assisted mode rejects a floor below 1380 W', async () => {
  const { element, rpc } = dashboard();
  configure(element, 'EXCESS_POWER', '0');
  await element('c-save').onclick();
  assert.equal(rpc.length, 0);
  assert.match(element('c-msg').textContent, /1380/);
});

test('both charging modes update the existing EVCS controller', async () => {
  for (const mode of ['FORCE_CHARGE', 'EXCESS_POWER']) {
    const { element, rpc } = dashboard();
    configure(element, mode);
    await element('c-save').onclick();
    const [[method, params]] = rpc;
    assert.equal(method, 'updateComponentConfig');
    assert.equal(params.componentId, 'ctrlEvcs0');
    const config = Object.fromEntries(params.properties.map(({name, value}) => [name, value]));
    assert.equal(config.chargeMode, mode);
    assert.equal(config.defaultChargeMinPower, 1380);
    assert.equal(config.forceChargeMinPower, 2300);
  }
});

test('a nested OpenEMS error is not displayed as a successful mode change', async () => {
  const { element, ctx } = dashboard({ stubEdge: false });
  vm.runInContext('rpc = async () => ({payload: {error: {message: "Konfiguration abgelehnt"}}});', ctx);
  configure(element, 'EXCESS_POWER');
  await element('c-save').onclick();
  assert.match(element('c-msg').textContent, /Konfiguration abgelehnt/);
});

test('departure requests only OpenEMS changes and keeps charging after the target', async () => {
  const { element, rpc, ctx } = dashboard();
  configure(element, 'FORCE_CHARGE');
  element('d-target').value = '1';
  const end = new Date(Date.now() + 3600000);
  element('d-deadline').value = new Date(end.getTime() - end.getTimezoneOffset() * 60000).toISOString().slice(0, 16);
  element('d-forecast').value = '0:0, 30:800';
  vm.runInContext(`
    live = { 'ctrlEvcs0/_PropertyEnabledCharging': 1, 'ctrlEvcs0/_PropertyChargeMode': 'FORCE_CHARGE',
      'ctrlEvcs0/_PropertyDefaultChargeMinPower': 1380, 'ctrlEvcs0/_PropertyForceChargeMinPower': 2300,
      'ctrlEvcs0/_PropertyEnergySessionLimit': 700 };
    lastWallbox = { connected: ['TESTCP01'], info: { firmware_version: 'sim' }, manual_limit: null,
      live_session: { station: 'TESTCP01', transaction_id: 1, delivered_wh: 0, metered_at: new Date().toISOString() } };
  `, ctx);
  const config = i => Object.fromEntries(rpc[i][1].properties.map(({name, value}) => [name, value]));
  await element('d-start').onclick();
  assert.equal(config(0).enabledCharging, false);
  assert.equal(config(0).energySessionLimit, 0);
  await vm.runInContext('lastWallbox.manual_limit = 8; lastWallbox.live_session.delivered_wh = 1010; updateDeparture(lastWallbox)', ctx);
  assert.equal(rpc.length, 1);
  await vm.runInContext('lastWallbox.manual_limit = null; updateDeparture(lastWallbox)', ctx);
  assert.equal(config(1).enabledCharging, true);
  await element('d-stop').onclick();
  assert.equal(config(2).energySessionLimit, 700);
});
