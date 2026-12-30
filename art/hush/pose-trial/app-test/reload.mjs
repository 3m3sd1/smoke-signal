// An ordinary Edge profile opens the display twice while a job is running: node reload.mjs URL
// Checks that he takes up the job by himself, and that the second visit does not fetch the clips again.
import {spawn} from 'node:child_process'; import {mkdtempSync, rmSync, existsSync} from 'node:fs'; import {tmpdir} from 'node:os'; import {join} from 'node:path';
const url = process.argv[2], dir = mkdtempSync(join(tmpdir(), 'hush-reload-')), wait = ms => new Promise(r => setTimeout(r, ms));
const edge = ['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', 'C:/Program Files/Microsoft/Edge/Application/msedge.exe'].find(existsSync);
const b = spawn(edge, ['--headless=new', '--remote-debugging-port=9420', `--user-data-dir=${dir}`, '--no-first-run', 'about:blank'], {stdio: 'ignore'});
try {
  let page; for (let i = 0; i < 40 && !page; i++) { await wait(300); try { page = (await (await fetch('http://127.0.0.1:9420/json')).json()).find(t => t.type === 'page'); } catch {} }
  const ws = new WebSocket(page.webSocketDebuggerUrl); await new Promise(r => { ws.onopen = r; });
  let id = 0; const open = new Map(); ws.onmessage = m => { const d = JSON.parse(m.data); open.get(d.id)?.(d.result); open.delete(d.id); };
  const send = (method, params = {}) => new Promise(r => { open.set(++id, r); ws.send(JSON.stringify({id, method, params})); });
  for (const visit of ['first', 'second']) {
    await send('Page.navigate', {url}); await wait(9000);
    const r = await send('Runtime.evaluate', {returnByValue: true, expression: `(() => { const p = performance.getEntriesByType('resource').filter(e => e.name.includes('.pack')); return {title: document.querySelector('h2').textContent, clip: hush.s.clip, stats: hush.stats, packs: p.length, sent_MB: +(p.reduce((a, e) => a + e.transferSize, 0) / 1e6).toFixed(2), done_ms: Math.round(Math.max(...p.map(e => e.responseEnd)))}; })()`});
    console.log(visit, JSON.stringify(r.result.value ?? r));
  }
  await send('Browser.close');
} finally { await wait(800); b.kill(); await wait(500); try { rmSync(dir, {recursive: true, force: true, maxRetries: 5}); } catch {} }
process.exit(0);
