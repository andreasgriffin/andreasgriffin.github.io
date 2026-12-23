const assert = require('node:assert/strict')
const fs = require('node:fs')
const vm = require('node:vm')

const cards = [
  { dataset: { sortName: 'zeta', sortPrice: '100', originalIndex: '0', connectionTypes: 'usb' } },
  { dataset: { sortName: 'beta', sortPrice: '20', originalIndex: '1', connectionTypes: 'qr' } },
  { dataset: { sortName: 'alpha', sortPrice: '20', originalIndex: '2', connectionTypes: 'usb' } },
  { dataset: { sortName: 'phone', sortPrice: '', originalIndex: '3', connectionTypes: 'qr' } }
]
const order = [...cards]
const grid = { appendChild(card) { order.splice(order.indexOf(card), 1); order.push(card) } }
const sort = { value: 'manual', addEventListener(name, handler) { this[name] = handler } }
const button = {
  dataset: { connectionType: 'usb' }, attributes: {}, classList: { toggle() {} },
  setAttribute(name, value) { this.attributes[name] = value },
  getAttribute(name) { return this.attributes[name] },
  addEventListener(name, handler) { this[name] = handler }
}
const empty = {}
const root = {
  dataset: {},
  querySelectorAll(selector) { return selector === '[data-connection-type]' ? [button] : cards },
  querySelector(selector) { return { '[data-hardware-signer-empty]': empty, '[data-hardware-signer-grid]': grid, '[data-hardware-signer-sort]': sort }[selector] }
}
const document = { readyState: 'loading', addEventListener() {}, querySelectorAll(selector) { return selector === '[data-hardware-signer-filter]' ? [root] : [] } }
const script = fs.readFileSync('assets/js/main.js', 'utf8')
vm.runInNewContext(`${script}\nsetupHardwareSignerFilters()`, { document, Intl, Set })
const names = () => order.map(card => card.dataset.sortName)
sort.value = 'price-asc'; sort.change()
assert.deepEqual(names(), ['alpha', 'beta', 'zeta', 'phone'])
sort.value = 'price-desc'; sort.change()
assert.deepEqual(names(), ['zeta', 'alpha', 'beta', 'phone'])
assert.equal(empty.hidden, true)
assert.equal(cards[1].hidden, false)
button.click()
assert.equal(empty.hidden, true)
assert.equal(cards[0].hidden, false)
assert.equal(cards[1].hidden, true)
button.click()
assert.equal(empty.hidden, true)
assert.equal(cards[1].hidden, false)
sort.value = 'manual'; sort.change()
assert.deepEqual(names(), ['zeta', 'beta', 'alpha', 'phone'])
console.log('Hardware signer price sorting and filtering checks passed')
