const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const sandbox = {};
vm.createContext(sandbox);
vm.runInContext(fs.readFileSync('src/content.js', 'utf8') + ';this.data=CONTENT', sandbox);
const keys = Object.keys(sandbox.data.ru);
for (const lang of ['ru', 'kk', 'en']) {
  assert.equal(JSON.stringify(Object.keys(sandbox.data[lang])), JSON.stringify(keys));
  for (const key of keys) assert.ok(sandbox.data[lang][key].length);
}
const html = fs.readFileSync('src/index.html', 'utf8');
for (const [,key] of html.matchAll(/data-text="([^"]+)"/g)) assert.ok(keys.includes(key), key);
for (const section of ['intro','education','subjects','activities','projects','plans','contact','privacy']) assert.ok(html.includes(`data-section="${section}"`));
for (const lang of ['kk','ru','en']) assert.ok(html.includes(`data-testid="lang-${lang}"`));
console.log('PASS: locale parity, populated content, text bindings, eight sections and language selectors. Browser behavior not tested.');
