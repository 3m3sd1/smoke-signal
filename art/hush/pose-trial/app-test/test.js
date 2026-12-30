// node test.js: every switch, at many moments, and long random runs. Checks that only approved joins happen and how long each switch takes.
const {Moves, LOOP, CUT, wrap} = require('./hush.js'), clips = require('./clips.json').clips, M = new Moves(clips);
const assert = require('assert'), loops = ['quiet', 'working', 'attention'], joins = new Set();
function check(a, b) {
  assert(clips[b.clip] && b.frame >= 1 && b.frame <= clips[b.clip], `no picture ${b.clip} ${b.frame}`);
  if (b.gust) assert(b.gust.frame >= 1 && b.gust.frame <= clips.gust);
  if (a.clip === b.clip && b.frame === a.frame + 1) return;
  if (b.gust?.frame === CUT) { joins.add(`petals: ${a.clip.replace(/-\d+$/, '')} > ${b.clip}`); return; }
  if (a.clip === b.clip) { assert(b.frame === 1 && a.frame === clips[a.clip], `jump in ${a.clip} ${a.frame} > ${b.frame}`); return; }
  if (['sleep', 'fly'].includes(a.clip) && ['sleep', 'fly'].includes(b.clip)) { assert(b.frame === 1 && a.frame === clips[a.clip]); return; }
  const start = b.clip.match(/^(\w+)-?(\w*)-(\d{3})$/);
  if (loops.includes(a.clip)) { assert(b.frame === 1 && a.frame % LOOP === +start[3] && (b.clip.startsWith(a.clip + '-') || (a.clip === 'quiet' && b.clip === 'nod-060')), `${a.clip} ${a.frame} > ${b.clip}`); joins.add(`${a.clip} > ${b.clip}`); return; }
  const m = a.clip.match(/^(\w+)-?(\w*)-(\d{3})$/), to = m[2] === 'landed' || m[1] === 'wake' ? 'quiet' : m[2];
  assert(a.frame === clips[a.clip] && b.clip === to && b.frame === wrap(+m[3] + clips[a.clip] + 1), `${a.clip} ${a.frame} > ${b.clip} ${b.frame}`); joins.add(`${a.clip} > ${b.clip}`);
}
const go = s => { const n = M.step(s); check(s, n); return n; };
const there = (s, w) => w === 'landed' ? s.clip.startsWith('quiet-landed') : w === 'sleep' ? s.clip === 'sleep' : s.clip === w;
const showing = (s, w) => there(s, w) || s.clip.startsWith(`quiet-${w}`) || s.clip.startsWith(`working-${w}`) || s.clip.startsWith(`attention-${w}`) || (w === 'sleep' && s.clip === 'nod-060') || (w === 'quiet' && s.clip === 'wake-060');
const settle = w => { let s = M.ask(M.first(), w), n = 0; while (!there(s, w)) { s = go(s); assert(++n < 2000, w); } return s; };
const all = ['quiet', 'working', 'attention', 'landed', 'sleep'], rows = [];
for (const a of ['quiet', 'working', 'attention', 'sleep', 'landed']) for (const b of all) {
  if (a === b && a !== 'landed') continue;
  let base = settle(a), first = 0, done = 0;
  for (let k = 0; k < (a === 'landed' ? 100 : LOOP); k++) {
    let s = M.ask(base, b), n = 0, f = null; const old = s.clip;
    while (!(there(s, b) && !(b === 'landed' && n === 0 && s.clip === old))) { s = go(s); n++; if (f === null && s.clip !== old && showing(s, b)) f = n; assert(n < 3000, `${a} to ${b} never arrives`); }
    first = Math.max(first, f ?? n); done = Math.max(done, n); base = go(base);
  }
  rows.push({from: a, to: b, 'slowest start, s': +(first / 30).toFixed(1), 'slowest arrival, s': +(done / 30).toFixed(1)});
}
console.table(rows);
let seed = 7; const rnd = n => (seed = (seed * 48271) % 2147483647) % n, names = [...all, 'fly', 'party'];
let s = M.first(), ticks = 0;
for (let i = 0; i < 200000; i++) { s = M.ask(s, names[rnd(7)]); for (let k = rnd(i % 3 ? 25 : 500); k--;) { s = go(s); ticks++; } }
for (const a of ['working', 'attention', 'sleep']) {      // a cheer, then back to the state that is still wanted
  let t = M.ask(settle(a), 'party'), n = 0, cheered = false;
  while (!(cheered && there(t, a))) { t = go(t); cheered ||= t.clip.startsWith('quiet-landed'); assert(++n < 2500, a); }
  console.log(`cheer from ${a} and back: ${(n / 30).toFixed(1)} s`);
}
for (const w of all) { let n = 0, t = M.ask(s, w); if (w === 'landed') while (t.party) { t = go(t); assert(++n < 2000); } else while (!there(t, w)) { t = go(t); assert(++n < 2000, w); } }
const expected = Object.keys(clips).filter(c => /-\d{3}$/.test(c)), seen = new Set([...joins].flatMap(j => j.split(' > ')));
console.log('random switching:', ticks, 'pictures,', (ticks / 30 / 3600).toFixed(0), 'hours; moves never used:', expected.filter(c => !seen.has(c)));
console.log([...joins].filter(j => j.startsWith('petals')).sort().join('\n'));
