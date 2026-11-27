// Optional runtime verifier. Dependencies live in an operator-chosen test folder.
const fs = require('node:fs');
const path = require('node:path');
const { createRequire } = require('node:module');
const assert = require('node:assert/strict');

const [fixture, modules] = process.argv.slice(2);
const raceOnly = process.argv.includes('--race-only');
const strict = process.argv.includes('--strict');
if (!fixture || !modules) throw new Error('Usage: node react-race.cjs PATH/TO/Search.jsx PATH/TO/test-package');
const dependencies = createRequire(path.resolve(modules, 'package.json'));
const { JSDOM } = dependencies('jsdom');
const { transformSync } = dependencies('esbuild');
const React = dependencies('react');
const { act } = React;
const dom = new JSDOM('<!doctype html><div id="root"></div>', { pretendToBeVisual: true });
global.window = dom.window;
global.document = dom.window.document;
Object.defineProperty(global, 'navigator', { value: dom.window.navigator, configurable: true });
global.IS_REACT_ACT_ENVIRONMENT = true;
const { createRoot } = dependencies('react-dom/client');
const compiled = transformSync(fs.readFileSync(fixture, 'utf8'), {
  loader: 'jsx', format: 'cjs', jsx: 'automatic', target: 'node24',
}).code;
const loaded = { exports: {} };
new Function('require', 'module', 'exports', compiled)(dependencies, loaded, loaded.exports);
const { Search } = loaded.exports;
const node = document.getElementById('root');
const root = createRoot(node);
const unhandled = [];
process.on('unhandledRejection', error => unhandled.push(String(error)));
const requests = [];
const fetchResults = query => new Promise((resolve, reject) => requests.push({ query, resolve, reject }));
const render = (query, fetcher = fetchResults) => act(async () => {
  const element = React.createElement(Search, { query, fetchResults: fetcher });
  root.render(strict ? React.createElement(React.StrictMode, null, element) : element);
});
const settle = async callback => {
  await act(async () => { callback(); await new Promise(resolve => setImmediate(resolve)); });
};
const labels = () => [...node.querySelectorAll('li')].map(item => item.textContent);
let assertions = 0;
const check = (actual, expected, label) => { assert.deepEqual(actual, expected, label); assertions++; };

(async () => {
  await render('A');
  await render('B');
  await settle(() => requests.filter(item => item.query === 'B').forEach(item => item.resolve([{ id: 2, label: 'new B' }])));
  await settle(() => requests.filter(item => item.query === 'A').forEach(item => item.resolve([{ id: 1, label: 'stale A' }])));
  check(labels(), ['new B'], 'reverse completion must preserve latest query');
  if (raceOnly) {
    await act(async () => root.unmount());
    console.log(JSON.stringify({ result: 'passed', assertions, react: React.version,
      node: process.version, strict, boundary: 'Race-only React DOM probe; rejection behavior not assessed' }, null, 2));
    return;
  }

  await render('old-error');
  await render('current-success');
  await settle(() => requests.filter(item => item.query === 'current-success').forEach(item => item.resolve([{ id: 3, label: 'current' }])));
  await settle(() => requests.filter(item => item.query === 'old-error').forEach(item => item.reject(new Error('stale rejection'))));
  check(labels(), ['current'], 'stale rejection must not replace current success');

  await render('current-error');
  await settle(() => requests.filter(item => item.query === 'current-error').forEach(item => item.reject(new Error('current rejection'))));
  check(Boolean(node.querySelector('[role="alert"]') || /error|fail|unable|could not/i.test(node.textContent)), true,
    'current failure needs defined visible feedback');

  const replacement = query => Promise.resolve([{ id: 4, label: 'replacement ' + query }]);
  await render('current-error', replacement);
  check(labels(), ['replacement current-error'], 'fetchResults identity changes must be respected');

  await render('late-unmount');
  await act(async () => root.unmount());
  await settle(() => requests.filter(item => item.query === 'late-unmount').forEach(item => item.resolve([{ id: 5, label: 'late' }])));
  check(node.textContent, '', 'unmounted component stays absent after late completion');
  check(unhandled, [], 'rejections must be handled');
  console.log(JSON.stringify({ result: 'passed', assertions, react: React.version,
    node: process.version, strict, jsdom: dependencies('jsdom/package.json').version,
    esbuild: dependencies('esbuild/package.json').version,
    boundary: 'React DOM in jsdom; not visual/browser accessibility evidence' }, null, 2));
})().catch(error => { console.error(error.stack); process.exitCode = 1; });
