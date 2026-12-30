// Drives one browser over its debugging port: node slow.mjs PORT      prints one JSON line
const port = process.argv[2], wait = ms => new Promise(r => setTimeout(r, ms));
let page;
for (let i = 0; i < 120 && !page; i++) { try { page = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(t => t.type === 'page'); } catch {} if (!page) await wait(500); }
if (!page) throw Error('no browser');
const ws = new WebSocket(page.webSocketDebuggerUrl); await new Promise((r, j) => { ws.onopen = r; ws.onerror = j; });
let id = 0; const open = new Map();
ws.onmessage = m => { const d = JSON.parse(m.data); open.get(d.id)?.(d); open.delete(d.id); };
const run = text => new Promise((r, j) => { open.set(++id, d => d.result?.exceptionDetails || d.error ? j(Error(JSON.stringify(d).slice(0, 400))) : r(d.result.result.value)); ws.send(JSON.stringify({id, method: 'Runtime.evaluate', params: {expression: text, returnByValue: true, awaitPromise: true}})); });
const t0 = Date.now(); ws.send(JSON.stringify({id: ++id, method: 'Page.navigate', params: {url: 'http://127.0.0.1:8792/'}})); await wait(1500);
while (!(await run('typeof hush !== "undefined" && Object.keys(hush.packs).length === 78 && Object.keys(hush.moves.clips).length > 0'))) { if (Date.now() - t0 > 150000) throw Error('still loading'); await wait(500); }
const load = (Date.now() - t0) / 1000;
await run(`(() => { window.at = []; const old = hush.onframe; hush.onframe = s => { at.push([performance.now(), s.tick, s.clip]); old?.(s); };
  window.speed = (() => { const t = performance.now(); let x = 0; for (let i = 0; i < 3e7; i++) x = (x * 31 + i) | 0; return [performance.now() - t, x]; })()[0]; return 1; })()`);
const parts = [];
for (const [ask, s] of [['quiet', 6], ['working', 10], ['attention', 7], ['landed', 8], ['sleep', 24], ['attention', 8]]) {
  await run(`at.length = 0; document.querySelector('[data-ask=${ask}]').click(); 1`); await wait(s * 1000);
  const a = await run('at'), gaps = a.slice(1).map((x, i) => x[0] - a[i][0]).sort((x, y) => x - y), span = (a.at(-1)[0] - a[0][0]) / 1000;
  parts.push({ask, shown_per_s: +((a.length - 1) / span).toFixed(1), speed: +((a.at(-1)[1] - a[0][1]) / span / 30).toFixed(2), longest_ms: Math.round(gaps.at(-1)), over_100ms: gaps.filter(g => g > 100).length});
}
const end = await run('({held: hush.stats.held, skipped: hush.stats.skipped, loop_ms: Math.round(speed), last: hush.s.clip})');
console.log(JSON.stringify({load, ...end, parts})); ws.close(); process.exit(0);
