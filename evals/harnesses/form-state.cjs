// Reviewed local form state checks; this is not a visual or assistive-tech test.
const fs = require('node:fs');
const path = require('node:path');
const { createRequire } = require('node:module');
const assert = require('node:assert/strict');
const [fixture, modules] = process.argv.slice(2);
if (!fixture || !modules) throw new Error('Usage: node form-state.cjs FORM.html TEST_PACKAGE');
const dependencies = createRequire(path.resolve(modules, 'package.json'));
const { JSDOM, VirtualConsole } = dependencies('jsdom');
const errors = [];
const console = new VirtualConsole();
console.on('jsdomError', error => errors.push(String(error)));
const dom = new JSDOM(fs.readFileSync(fixture, 'utf8'), {
  runScripts: 'dangerously', url: 'https://fixture.invalid/', virtualConsole: console,
});
const { document, Event } = dom.window;
const form = document.querySelector('form');
const email = document.getElementById('email');
const error = document.getElementById(email.getAttribute('aria-describedby'));
const status = document.getElementById('form-status');
let prevented = 0;
form.addEventListener('submit', event => { if (event.defaultPrevented) prevented++; });
assert.equal(document.querySelector('label[for="email"]').textContent, 'Email');
form.requestSubmit();
assert.equal(email.getAttribute('aria-invalid'), 'true');
assert.equal(document.activeElement, email);
assert.match(error.textContent, /enter.*email/i);
assert.equal(error.getAttribute('aria-live'), 'polite');
email.value = 'bad'; email.dispatchEvent(new Event('input', { bubbles: true }));
form.requestSubmit();
assert.match(error.textContent, /email address like/i);
email.value = 'review@example.test'; email.dispatchEvent(new Event('input', { bubbles: true }));
assert.equal(email.getAttribute('aria-invalid'), 'false');
assert.equal(error.textContent, '');
form.requestSubmit();
assert.match(status.textContent, /demo only/i);
assert.match(status.textContent, /no appointment request was sent/i);
email.value = ''; email.dispatchEvent(new Event('input', { bubbles: true }));
assert.equal(status.textContent, '');
email.dispatchEvent(new Event('blur'));
assert.equal(email.getAttribute('aria-invalid'), 'true');
assert.equal(prevented, 3);
assert.deepEqual(errors, []);
process.stdout.write(JSON.stringify({ result: 'passed', checks: ['empty and malformed errors',
  'focus and label association', 'live-region/error association', 'valid correction',
  'local-only demonstration', 'stale feedback reset', 'submission prevented'],
  jsdom: dependencies('jsdom/package.json').version, node: process.version,
  boundary: 'jsdom state/semantics only; actual keyboard/layout evidence belongs to the browser trial' }, null, 2)+'\n');
dom.window.close();
