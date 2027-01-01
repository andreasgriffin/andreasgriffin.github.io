const assert = require('node:assert/strict');
const fs = require('node:fs');

const script = fs.readFileSync('assets/js/main.js', 'utf8');
assert.match(script, /const parseSortPrice = \(card\) =>/);
assert.match(script, /Number\.isFinite\(price\)/);
console.log('Hardware sort price parsing is finite-number guarded.');
