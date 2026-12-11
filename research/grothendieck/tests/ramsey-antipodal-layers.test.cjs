'use strict';
// DOM-stub interaction tests, not a browser rendering test or graph search.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const html = fs.readFileSync(path.join(__dirname, '..', 'ramsey-antipodal-layers.html'), 'utf8');
const script = html.match(/<script>([\s\S]*?)<\/script>/)[1];
function page() {
  class Element {
    constructor(tag) {
      this.tag = tag; this.children = []; this.dataset = {}; this.attrs = {};
      this.listeners = {}; this.hidden = false; this.disabled = false; this._text = '';
      this.classList = { toggle() {} };
    }
    set textContent(text) { this._text = String(text); this.children = []; }
    get textContent() { return this._text + this.children.map(x => x.textContent).join(' '); }
    append(...children) { this.children.push(...children); }
    replaceChildren(...children) { this._text = ''; this.children = children; }
    setAttribute(key, value) { this.attrs[key] = value; }
    addEventListener(event, listener) { this.listeners[event] = listener; }
    click() { if (!this.disabled && this.listeners.click) this.listeners.click(); }
    focus() { document.activeElement = this; }
  }
  const ids = Object.fromEntries([...html.matchAll(/id="([^"]+)"/g)].map(m => [m[1], new Element('div')]));
  const stages = [...html.matchAll(/data-stage="(\d+)"/g)].map(m => {
    const el = new Element('button'); el.dataset.stage = m[1]; return el;
  });
  const levels = [...html.matchAll(/data-level="(\d+)"/g)].map(m => {
    const el = new Element('span'); el.dataset.level = m[1]; return el;
  });
  const document = {
    getElementById: id => ids[id],
    createElement: tag => new Element(tag),
    querySelectorAll: selector => selector === '[data-stage]' ? stages : selector === '[data-level]' ? levels : [],
    activeElement: null
  };
  const context = vm.createContext({ document });
  vm.runInContext(script, context);
  const evaluate = expression => JSON.parse(vm.runInContext('JSON.stringify('+expression+')', context));
  const cell = (row,col) => ids['table-body'].children[row-1].children[col].children[0];
  return {ids,stages,evaluate,cell,document};
}
test('all five stages render, with no automatic matching', () => {
  const p = page();
  for (const [i,rows] of [1,4,6,1,4].entries()) {
    p.stages[i].click();
    assert.equal(p.ids['table-body'].children.length, rows);
    assert.equal(p.ids['position'].textContent, `Stage ${i+1} of 5`);
    assert.equal(p.ids['circuit-controls'].hidden, i !== 4);
  }
  assert.deepEqual(p.evaluate('matching'), [null,null,null,null]);
  assert.equal(p.ids.next.disabled, true);
  p.ids.previous.click();
  assert.equal(p.ids['position'].textContent, 'Stage 4 of 5');
  p.ids.next.click();
  assert.equal(p.ids['position'].textContent, 'Stage 5 of 5');
  assert.match(html, /\[hidden\]\{display:none!important\}/);
});
test('manual links reject antipodes and occupied columns without changing other choices', () => {
  const p = page(); p.stages[4].click();
  p.cell(1,1).click();
  assert.deepEqual(p.evaluate('matching'), [null,null,null,null]);
  assert.match(p.ids['pairing-message'].textContent, /not an available M-link/);
  p.cell(1,2).click();
  assert.deepEqual(p.evaluate('matching'), [2,null,null,null]);
  assert.equal(p.cell(1,2).attrs['aria-pressed'], 'true');
  assert.equal(p.document.activeElement, p.cell(1,2));
  p.cell(3,2).click();
  assert.deepEqual(p.evaluate('matching'), [2,null,null,null]);
  assert.match(p.ids['pairing-message'].textContent, /No existing link was changed/);
  p.cell(1,2).click();
  assert.deepEqual(p.evaluate('matching'), [null,null,null,null]);
});
test('one declared four-cycle retains all six middle references', () => {
  const p = page(); p.ids['one-circuit'].click();
  const data = p.evaluate('pairingData(matching)');
  assert.equal(data.complete, true);
  assert.deepEqual(data.cycles, [[1,2,3,4]]);
  assert.equal(data.coverage.filter(x => x.sources.length).length, 6);
  assert.deepEqual(data.coverage.map(x => x.sources.length).sort(), [1,1,1,1,2,2]);
  assert.match(p.ids.detail.textContent, /1 closed circuit/);
  assert.match(p.ids.detail.textContent, /4 return steps; 8 alternating pairing links/);
  assert.match(p.ids.detail.textContent, /Square comparison witness: unresolved/);
  p.stages[2].click(); p.stages[4].click();
  assert.deepEqual(p.evaluate('matching'), [2,3,4,1]);
});
test('two declared reciprocal pairs omit 12 and 34', () => {
  const p = page(); p.ids['two-circuits'].click();
  const data = p.evaluate('pairingData(matching)');
  assert.deepEqual(data.cycles, [[1,2],[3,4]]);
  assert.deepEqual(data.coverage.filter(x => !x.sources.length).map(x => x.pair), [[1,2],[3,4]]);
  assert.match(p.ids.detail.textContent, /2 closed circuits/);
  p.ids['clear-pairing'].click();
  assert.equal(p.evaluate('pairingData(matching).complete'), false);
  assert.deepEqual(p.evaluate('matching'), [null,null,null,null]);
  assert.match(p.ids.detail.textContent, /0 of 4 M-links selected/);
});
test('invalid or partial selections do not produce a closed permutation carrier', () => {
  const p = page();
  for (const values of [[1,2,3,4],[2,2,4,3],[2,null,4,null]]) {
    const data = p.evaluate(`pairingData(${JSON.stringify(values)})`);
    assert.equal(data.complete, false);
    assert.deepEqual(data.cycles, []);
  }
});
