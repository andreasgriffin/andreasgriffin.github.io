const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

const script = fs.readFileSync('static/js/download-os-tabs.js', 'utf8');

function setup(navigator, platforms = ['windows', 'linux', 'macos', 'android'], hash = '') {
  const panels = Object.fromEntries(platforms.map(id => [`download-${id}`, { hidden: false }]));
  const tabs = platforms.map(id => ({
    id: `download-${id}-tab`,
    attributes: { 'aria-controls': `download-${id}` },
    handlers: {},
    classList: { toggle(name, value) { this[name] = value; } },
    getAttribute(name) { return this.attributes[name]; },
    setAttribute(name, value) { this.attributes[name] = value; },
    addEventListener(name, handler) { this.handlers[name] = handler; },
    focus() { this.focused = true; },
  }));
  const tablist = { hidden: true, style: { removeProperty() {} }, querySelectorAll() { return tabs; } };
  const document = { getElementById(id) { return id === 'download-os-tabs' ? tablist : panels[id]; } };
  const location = { hash };
  const history = { pushState(_state, _title, hash) { location.hash = hash; } };
  const window = { handlers: {}, addEventListener(event, handler) { this.handlers[event] = handler; } };
  vm.runInNewContext(script, { document, navigator, location, history, window });
  return { tabs, panels, tablist, location, window };
}

for (const [navigator, expected] of [
  [{ userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)', platform: 'Win32' }, 'windows'],
  [{ userAgent: 'Mozilla/5.0 (X11; Linux x86_64)', platform: 'Linux x86_64' }, 'linux'],
  [{ userAgent: 'Mozilla/5.0 (Macintosh; Intel Mac OS X)', platform: 'MacIntel' }, 'macos'],
  [{ userAgent: 'Mozilla/5.0 (Linux; Android 14)', platform: 'Linux armv8l' }, 'android'],
  [{ userAgent: 'Mozilla/5.0 (iPad)', platform: 'MacIntel', maxTouchPoints: 5 }, 'macos'],
  [{ userAgent: 'Mozilla/5.0 (iPhone)', platform: 'iPhone' }, 'windows'],
  [{ userAgent: 'Mozilla/5.0 (Macintosh)', platform: 'MacIntel', maxTouchPoints: 5 }, 'macos'],
  [{ userAgent: 'unknown', platform: 'unknown' }, 'windows'],
  [{ userAgent: 'Mozilla/5.0', userAgentData: { platform: 'Linux' } }, 'linux'],
]) {
  const { tabs, panels, tablist } = setup(navigator);
  assert.equal(tablist.hidden, false);
  assert.equal(tabs.find(tab => tab.attributes['aria-selected'] === 'true').id, `download-${expected}-tab`);
  assert.equal(panels[`download-${expected}`].hidden, false);
  assert.equal(Object.values(panels).filter(panel => !panel.hidden).length, 1);
}

const { tabs, panels, location, window } = setup({ userAgent: 'Linux' }, ['windows', 'linux', 'macos']);
tabs[2].handlers.click();
assert.equal(panels['download-macos'].hidden, false);
assert.equal(panels['download-linux'].hidden, true);
assert.equal(location.hash, '#macos');
let prevented = false;
tabs[2].handlers.keydown({ key: 'ArrowRight', preventDefault() { prevented = true; } });
assert.equal(prevented, true);
assert.equal(tabs[0].attributes['aria-selected'], 'true');
assert.equal(tabs[0].focused, true);
assert.equal(tabs[2].tabIndex, -1);
assert.equal(location.hash, '#windows');

location.hash = '#linux';
window.handlers.hashchange();
assert.equal(panels['download-linux'].hidden, false);
location.hash = '#macos';
window.handlers.popstate();
assert.equal(panels['download-macos'].hidden, false);
location.hash = '';
window.handlers.popstate();
assert.equal(panels['download-linux'].hidden, false);

for (const platform of ['windows', 'linux', 'macos', 'android']) {
  const linked = setup({ platform: 'Windows' }, undefined, `#${platform}`);
  assert.equal(linked.panels[`download-${platform}`].hidden, false);
  assert.equal(Object.values(linked.panels).filter(panel => !panel.hidden).length, 1);
}
const unrelated = setup({ platform: 'Linux' }, undefined, '#some-other-section');
assert.equal(unrelated.panels['download-linux'].hidden, false);

const unsupported = setup({ userAgent: 'Android Linux' }, ['windows', 'linux', 'macos']);
assert.equal(unsupported.tabs[0].attributes['aria-selected'], 'true');

const signingLink = setup({ platform: 'Linux' }, undefined, '#download-windows');
assert.equal(signingLink.panels['download-windows'].hidden, false);
for (const platform of ['windows', 'linux', 'macos', 'android']) {
  const legacyLink = setup({ platform: 'Linux' }, undefined, `#download-${platform}`);
  assert.equal(legacyLink.panels[`download-${platform}`].hidden, false);
}
console.log('OS detection and tab interaction checks passed');
