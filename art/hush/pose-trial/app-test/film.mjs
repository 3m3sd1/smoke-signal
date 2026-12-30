// Films the new display with made-up signals for the README: node film.mjs OUTPUT_FOLDER [URL of try_display.py]
// Saves every picture the browser draws with its time. The programs, clock and gauges are made up; the badge is the user's own.
import {spawn} from 'node:child_process'; import {mkdtempSync, mkdirSync, rmSync, existsSync, writeFileSync} from 'node:fs'; import {tmpdir} from 'node:os'; import {join} from 'node:path';
// The browser's recorder stalls for a quarter second every 7 s, so the page runs at half speed and the saved times are halved.
const SLOW = 2;
const out = process.argv[2], url = process.argv[3] ?? 'http://127.0.0.1:8796/', dir = mkdtempSync(join(tmpdir(), 'nobi-film-')), wait = ms => new Promise(r => setTimeout(r, ms * SLOW));
const PORT = 9421, [W, H] = [1920, 1080];
mkdirSync(out, {recursive: true});
const say = d => fetch(url + 'do', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(d)});
const edge = ['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', 'C:/Program Files/Microsoft/Edge/Application/msedge.exe'].find(existsSync);
const b = spawn(edge, ['--headless=new', `--remote-debugging-port=${PORT}`, `--user-data-dir=${dir}`, '--no-first-run', '--hide-scrollbars', `--window-size=${W},${H}`, 'about:blank'], {stdio: 'ignore'});
try {
  let page; for (let i = 0; i < 40 && !page; i++) { await wait(300); try { page = (await (await fetch(`http://127.0.0.1:${PORT}/json`)).json()).find(t => t.type === 'page'); } catch {} }
  const ws = new WebSocket(page.webSocketDebuggerUrl); await new Promise(r => { ws.onopen = r; });
  let id = 0, n = 0, filming = false; const open = new Map(), times = [], notes = [];
  const send = (method, params = {}) => new Promise(r => { open.set(++id, r); ws.send(JSON.stringify({id, method, params})); });
  ws.onmessage = m => {
    const d = JSON.parse(m.data);
    if (d.method === 'Page.screencastFrame') {
      send('Page.screencastFrameAck', {sessionId: d.params.sessionId});
      if (filming) { const f = String(n++).padStart(5, '0') + '.jpg'; writeFileSync(join(out, f), Buffer.from(d.params.data, 'base64')); times.push([f, d.params.metadata.timestamp / SLOW]); }
      return;
    }
    open.get(d.id)?.(d.result); open.delete(d.id);
  };
  const run = async e => (await send('Runtime.evaluate', {expression: e, awaitPromise: true, returnByValue: true})).result.value;
  const until = async (e, max = 60000) => { const t = Date.now(); while (!await run(e)) { if (Date.now() - t > max) throw Error('never happened: ' + e); await wait(40); } };
  const mark = async text => { notes.push([Date.now() / 1000 / SLOW, text, await run('hush.s.clip')]); };
  await send('Page.enable');
  await send('Emulation.setDeviceMetricsOverride', {width: W, height: H, deviceScaleFactor: 1, mobile: false});
  // The badge is the one the test display on this PC shows, if it runs.
  const profile = await fetch('http://127.0.0.1:8787/api/state').then(r => r.json()).then(s => s.profile).catch(() => null);
  const use = async focus => { await say({focus, kind: 'activity'}); await mark('program: ' + focus); };
  let busy = 0, load = 14, turn = 0;
  const there = async () => (await (await fetch(url + 'api/local-apps')).json()).apps.length === 6 && (!profile || !!(await (await fetch(url + 'api/state')).json()).profile);
  await say({state: 'quiet', programs: ['explorer', 'edge', 'terminal', 'notepad', 'blender', 'calculator'], focus: 'edge', clock: '16:42', ...(profile && {profile})});
  const gauges = setInterval(() => { turn++; load += ((busy ? 62 : 14) - load) * .5; say({cpu: load + 13 * Math.sin(turn * 1.9), memory: 38 + load * .25 + 4 * Math.sin(turn * .8)}).catch(() => {}); }, 1300 * SLOW);
  await send('Page.addScriptToEvaluateOnNewDocument', {source: `{ const S = ${SLOW}, now = performance.now.bind(performance), raf = requestAnimationFrame, later = setTimeout, every = setInterval;
    performance.now = () => now() / S; window.requestAnimationFrame = f => raf(() => f(performance.now()));
    window.setTimeout = (f, ms = 0, ...a) => later(f, ms * S, ...a); window.setInterval = (f, ms = 0, ...a) => every(f, ms * S, ...a); }`});
  await send('Page.navigate', {url});
  await until('window.hush?.ready === true', 80000);
  await send('Animation.enable'); await send('Animation.setPlaybackRate', {playbackRate: 1 / SLOW});
  await run('hushSetSky("day")');
  // The crawling CRT lines change every dark pixel in every picture, which small video files cannot hold cleanly. They stand still in the film, and the soft moving band is off: it broke into blocks (FILM_CRT=still keeps it).
  const calm = {still: '.tube::after{animation:none!important}', none: '.tube::after{animation:none!important}#hush-terminal .tube::before{display:none!important}'}[process.env.FILM_CRT ?? 'none'];
  await run(`document.head.append(Object.assign(document.createElement('style'), {textContent: '#hush-terminal ${calm}'}))`);
  for (const d of [{kind: 'input', text: 'example.com', app: 'edge'}, {kind: 'input', text: 'Add a dark theme to the settings page'}, {kind: 'reply', text: 'The dark theme is ready to try'}, {kind: 'input', text: 'docs.example.com', app: 'edge'}, {kind: 'input', text: 'Check the spelling in the guide', app: 'claude'}, {kind: 'reply', text: 'Two typos fixed', app: 'claude'}]) { await say(d); await wait(1500); }
  await wait(5000);
  await until('hush.s.clip === "quiet"');
  await send('Page.startScreencast', {format: 'jpeg', quality: 92, maxWidth: 1280, maxHeight: 720, everyNthFrame: 1}); await wait(500);
  if (!await there()) throw Error('badge or programs missing');
  filming = true; await mark('start'); await wait(1200);
  await use('terminal'); await wait(1300);
  busy = 1; await say({state: 'working', kind: 'input', text: 'Find out why the login test fails'}); await mark('asked');
  await until('hush.s.clip === "working"'); await mark('working'); await wait(1200);
  await use('edge'); await wait(1300); await say({kind: 'input', text: 'docs.example.com/login', app: 'edge'}); await wait(2200);
  await use('notepad'); await wait(2200);
  if (process.env.FILM_SHORT) throw writeFileSync(join(out, 'times.json'), JSON.stringify({times, notes})) ?? Error('short test done');
  await say({state: 'attention'}); await mark('needs you');
  await until('hush.s.clip === "attention"'); await mark('attention'); await wait(1300);
  await use('terminal'); await wait(1600);
  await say({state: 'working', kind: 'input', text: 'Yes, go ahead'}); await mark('answered');
  await until('hush.s.clip === "working"'); await mark('working again'); await wait(900);
  await use('blender'); await wait(1800);
  busy = 0; await say({state: 'landed', kind: 'reply', text: 'Fixed. All 24 tests pass now'}); await mark('finished');
  await until('hush.s.clip.startsWith("quiet-landed")'); await mark('landed');
  await until('hush.s.clip === "quiet"'); await use('terminal'); await wait(1600);
  await say({state: 'quiet'}); await wait(1000); await run('hushNap()'); await mark('nap');
  await until('hush.s.scene === "sleep"'); await say({clock: '22:47'}); await run('hushSetSky("night")'); await mark('asleep, evening');
  await wait(3500); await run('hush.ask("fly")'); await until('hush.s.clip === "fly"'); await mark('sword'); await until('hush.s.clip === "sleep"'); await wait(1000);
  await use('edge'); await wait(900);
  busy = 1; await say({state: 'working', kind: 'input', text: 'One more thing, update the notes', app: 'claude'}); await mark('woken');
  await until('hush.s.clip === "working"'); await mark('working at night'); await wait(1500); await use('notepad'); await wait(3000); await mark('end');
  if (!await there()) throw Error('badge or programs lost during the take');
  clearInterval(gauges);
  filming = false; await send('Page.stopScreencast');
  writeFileSync(join(out, 'times.json'), JSON.stringify({times, notes}));
  const gaps = times.slice(1).map((t, i) => t[1] - times[i][1]).sort((a, b) => a - b);
  console.log(n, 'pictures', (times.at(-1)[1] - times[0][1]).toFixed(1), 's, usual gap', gaps[gaps.length >> 1].toFixed(3), 'longest', gaps.slice(-4).map(g => g.toFixed(3)).join(' '), 'player', JSON.stringify(await run('hush.stats')));
  for (const [t, a, c] of notes) console.log((t - times[0][1]).toFixed(1), a, '|', c);
  await send('Browser.close');
} finally { await wait(800); b.kill(); await wait(500); try { rmSync(dir, {recursive: true, force: true, maxRetries: 5}); } catch {} }
process.exit(0);
