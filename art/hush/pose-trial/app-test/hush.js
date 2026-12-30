'use strict';
/* Hush for the display: chooses which approved clip plays next, and draws it.
   Moves may only start at their own start points of a loop, so every join is one that was checked. A move NNN follows loop frame NNN and hands over
   to loop frame NNN + its length + 1. Falling asleep and waking go through the petals: they cover him completely at gust frame 56. */
const LOOP = 298, NAP = 108, GUST = 118, CUT = 56, NOD_GUST = 200, LEAD = 6;
const wrap = f => (f - 1) % LOOP + 1, pad = n => String(n).padStart(3, '0');

class Moves {
  constructor(clips) {                                   // clips: {name: frame count}
    this.clips = clips; this.starts = {};
    for (const n of Object.keys(clips)) { const m = n.match(/^(.+)-(\d{3})$/); if (m) (this.starts[m[1]] ??= new Set()).add(+m[2]); }
  }
  first() { return {tick: 0, scene: 'quiet', clip: 'quiet', frame: 1, gust: null, want: 'quiet', party: false, fly: false, from: 0}; }

  ask(s, what) {                                         // quiet | working | attention | landed | sleep | fly | party
    s = {...s, from: s.tick + LEAD};
    if (what === 'fly') return {...s, fly: s.scene === 'sleep'};
    if (what === 'party') return {...s, party: true};       // cheer once, then back to what was wanted
    if (what === 'landed') return {...s, want: 'quiet', party: true};
    return {...s, want: what, party: s.party && (what === 'quiet' || what === 'sleep'), fly: false};
  }
  goal(s) {                                              // the next move from an awake loop, or null to stay
    if (s.party) return s.scene === 'quiet' ? 'quiet-landed' : `${s.scene}-quiet`;
    if (s.want === 'sleep') return s.scene === 'quiet' ? 'nod' : `${s.scene}-quiet`;
    return s.want === s.scene ? null : `${s.scene}-${s.want}`;
  }
  urgent(s) { return s.party || s.want === 'working' || s.want === 'attention'; }
  landing(s) {                                           // what stands there when the petals clear
    if (this.urgent(s)) { const g = s.party ? 'quiet-landed' : `quiet-${s.want}`; return {scene: 'quiet', clip: `${g}-${g === 'quiet-working' ? '097' : '119'}`, frame: 1}; }
    if (s.want === 'sleep') return {scene: 'sleep', clip: 'sleep', frame: 1};
    if (s.clip === 'nod-060' && s.frame < 150) return {scene: 'quiet', clip: 'quiet', frame: 120};      // he had not fallen asleep yet
    return {scene: 'quiet', clip: 'wake-060', frame: 1};
  }
  step(s) {                                              // one picture further; never changes the state it was given
    s = {...s, tick: s.tick + 1}; const f = s.frame, ready = s.tick >= s.from;
    if (s.gust) { s.gust = {...s.gust, frame: s.gust.frame + 1}; if (s.gust.frame > GUST) s.gust = null; }
    if (s.gust?.frame === CUT) { Object.assign(s, this.landing(s)); if (s.clip.startsWith('quiet-landed')) s.party = false; return s; }
    const {clip} = s;
    if (clip === 'quiet' || clip === 'working' || clip === 'attention') {
      const g = ready && this.goal(s), at = f % LOOP;
      if (g && this.starts[g]?.has(at)) { s.clip = `${g}-${pad(at)}`; s.frame = 1; if (g === 'quiet-landed') s.party = false; if (g === 'nod') s.scene = 'sleep'; }
      else s.frame = f % LOOP + 1;
      return s;
    }
    const blow = flip => { s.gust = {frame: 1, flip}; };
    if (clip === 'sleep' || clip === 'fly') {
      if (!s.gust && ready && (this.urgent(s) || s.want !== 'sleep')) blow(true);
      if (f < this.clips[clip]) s.frame = f + 1;
      else { s.clip = clip === 'sleep' && s.fly && !s.gust ? 'fly' : 'sleep'; s.frame = 1; if (s.clip === 'fly') s.fly = false; }
      return s;
    }
    if (clip === 'nod-060') {                            // changed their mind: petals at once, otherwise at their usual moment
      if (!s.gust && (f === NOD_GUST || (ready && (this.urgent(s) || s.want !== 'sleep')))) blow(false);
    } else if (clip === 'wake-060' && !s.gust && ready && this.urgent(s) && f < this.clips[clip] - CUT) blow(true);
    if (f < this.clips[clip]) { s.frame = f + 1; return s; }
    const [, from, to, at] = clip.match(/^(?:(\w+)-)?(\w+)-(\d{3})$/);
    s.scene = s.clip = to === 'landed' || to === 'wake' ? 'quiet' : to; s.frame = wrap(+at + this.clips[clip] + 1);
    return s;
  }
}

if (typeof module !== 'undefined') module.exports = {Moves, LOOP, NAP, GUST, CUT, wrap};

const AHEAD = 10, BASE = globalThis.HUSH_BASE ?? '';
class Pack {
  constructor(name) { this.name = name; this.ready = new Map(); this.busy = new Set(); }
  async load() {
    const r = await fetch(`${BASE}packs/${this.name}.pack`, {cache: 'no-cache'}); if (!r.ok) throw Error(`${this.name}: ${r.status}`);
    const b = await r.arrayBuffer(), n = new DataView(b).getUint32(0, true); this.index = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, n))).index;
    this.blobs = this.index.map(([at, len]) => new Blob([new Uint8Array(b, 4 + n + at, len)], {type: 'image/webp'})); return this;
  }
  want(f) {
    if (this.ready.has(f) || this.busy.has(f)) return; this.busy.add(f);
    createImageBitmap(this.blobs[f - 1]).then(b => { this.busy.delete(f); this.ready.set(f, b); });
  }
  keep(set) { for (const [f, b] of this.ready) if (!set?.has(f)) { b.close(); this.ready.delete(f); } }
  draw(g, f) { const [, , x, y] = this.index[f - 1]; g.drawImage(this.ready.get(f), x, y); }
}

class Hush {
  constructor(canvas, info) {
    this.g = canvas.getContext('2d'); canvas.width = 588; canvas.height = 448; this.info = info; this.packs = {};
    this.moves = new Moves({}); this.stats = {ticks: 0, held: 0, skipped: 0}; this.onframe = null; this.asked = null;
  }
  async start() {
    const all = Object.keys(this.info.clips), core = ['quiet', 'gust'], put = async n => { this.packs[n] = await new Pack(n).load(); };
    this.shadows = await Promise.all(Array.from({length: this.info.shadows}, async (_, i) => createImageBitmap(await (await fetch(`${BASE}stills/shadow-${i}.webp`)).blob())));
    await Promise.all(core.map(put));
    // He sits in Quiet until every clip has arrived; only then can he be asked to move, so no clip is ever missing in the middle of a route.
    this.s = this.moves.first(); this.t0 = null; requestAnimationFrame(t => this.loop(t));
    const rest = all.filter(n => !core.includes(n));
    await Promise.all(Array.from({length: 4}, async () => { while (rest.length) await put(rest.shift()); }));
    this.moves = new Moves(this.info.clips); if (this.asked) this.ask(this.asked);
  }
  get ready() { return Object.keys(this.moves.clips).length > 0; }
  ask(what) { if (!this.ready) this.asked = what; else this.s = this.moves.ask(this.s, what); }
  used(s) { return [[s.clip, s.frame], ...(s.gust ? [['gust', s.gust.frame]] : [])]; }
  loop(t) {
    requestAnimationFrame(u => this.loop(u));
    const ms = 1000 / 30; this.t0 ??= t; let due = Math.floor((t - this.t0) / ms + .02);
    if (due > 5) { this.t0 = t - ms; this.stats.skipped += due - 1; due = 1; }
    let s = this.s; for (let i = 0; i < due; i++) s = this.moves.step(s);
    const need = {}; let a = s;
    for (let i = 0; i < AHEAD; i++) { for (const [n, f] of this.used(a)) (need[n] ??= new Set()).add(f); a = this.moves.step(a); }
    for (const [n, f] of this.used(this.s)) (need[n] ??= new Set()).add(f);
    for (let f = 1; f <= LEAD; f++) (need.gust ??= new Set()).add(f);              // petals may be asked for at any moment
    for (const [n, fs] of Object.entries(need)) for (const f of fs) this.packs[n].want(f);
    if (due < 1) return;
    if (!this.used(s).every(([n, f]) => this.packs[n].ready.has(f))) { this.t0 = t - ms; this.stats.held++; return; }     // a picture is late: wait, never blank
    this.t0 += due * ms; this.s = s; this.stats.ticks += due; this.draw(); this.need = need;
    for (const [n, p] of Object.entries(this.packs)) p.keep(need[n]);
  }
  draw() {
    const {g, s} = this, asleep = s.clip === 'sleep' || s.clip === 'fly'; g.clearRect(0, 0, 588, 448);
    if (!asleep) g.drawImage(this.shadows[s.clip.startsWith('quiet-landed') ? this.info.landed_shadow[s.frame - 1] ?? 0 : 0], 0, 0);
    this.packs[s.clip].draw(g, s.frame);
    if (s.gust) { g.save(); if (s.gust.flip) { g.translate(588, 0); g.scale(-1, 1); } this.packs.gust.draw(g, s.gust.frame); g.restore(); }
    this.onframe?.(s);
  }
}
