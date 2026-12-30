"""Makes display-new.html, a copy of the real display with the new Hush in it: python -B build_display.py
The real display.html is only read. Every replacement must fit exactly once, so a later change to the display that matters here stops the build."""
from pathlib import Path

H = Path(__file__).resolve().parent
t = (H.parents[3] / 'display.html').read_text(encoding='utf8')


def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:90])
    t = t.replace(a, b)


a, b = t.index('      <div class="portrait"'), t.index('      <div class="readout">')
t = t[:a] + '''      <div class="portrait" aria-hidden="true">
        <img class="hush-sky" src="/hush/stills/night.webp" alt=""><img class="hush-sky hush-day" src="/hush/stills/day.webp" alt="">
        <div class="fireworks" data-prop="fireworks"><i></i><i></i><i></i></div>
        <canvas class="hush-view"></canvas>
        <div class="stamp" data-prop="typing"></div>
        <div class="flying-glyphs" data-prop="typing"></div>
      </div>
''' + t[b:]

# he is called Nobi now; code and file names keep the old name
sub('<title>Smoke Signal · Hush</title>', '<title>Smoke Signal · Nobi</title>')
sub('aria-label="Hush public status display"', 'aria-label="Nobi public status display"')
sub('<strong>HUSH</strong>', '<strong>NOBI</strong>')

# the old styles stay in the file unused; these come after them
i = t.index('</style>\n<script>')
t = t[:i] + '''  /* new Hush */
  #hush-terminal .portrait > :is(.hush-sky,.hush-view) { position:absolute;inset:0;width:100%;height:100%;object-fit:cover; }
  #hush-terminal .hush-day { opacity:0; }
  #hush-terminal .hush-view { z-index:2; }
  #hush-terminal .stamp { opacity:0; }
  #hush-terminal [data-celebration="on"] .fireworks { display:block; }
  #hush-terminal [data-motion="on"][data-celebration="on"] .fireworks i { animation:hush-burst 1.15s ease-out var(--delay,0s) both; }
''' + t[i:]
t = t.replace('</style>\n<script>', '</style>\n<script>window.HUSH_BASE = "/hush/";</script><script src="/hush/hush.js"></script><script src="/hush/daylight.js"></script>\n<script>', 1)

sub("  const ninja = root.querySelector('.ninja');\n", '''  // He chooses his own moment to move; the display only says what is wanted.
  const hushLight = root.querySelector('.hush-day');
  const napAfter = 5 * 60 * 1000;
  const flyEvery = 60 * 1000;
  let hush = null;
  let hushWant = 'quiet';
  let hushSince = performance.now();
  let hushNapping = false;
  let hushAsleepAt = null;
  let hushSky = 'clock';
  window.hushSetSky = sky => { hushSky = sky; hushTick(); };       // clock | day | night
  function hushShow(pose) {
    hushWant = pose;
    hushSince = performance.now();
    hushNapping = false;
    hush?.ask(pose);
  }
  function hushParty() {
    // One cheer at a time: a state change and its reply arrive together.
    if (!hush?.s || !hush.ready || hush.s.party || hush.s.clip.startsWith('quiet-landed')) return;
    hushSince = performance.now();
    if (hushNapping) { hushNapping = false; hush.ask('quiet'); }
    hush.ask('party');
  }
  function hushTick() {
    const now = performance.now();
    if (hush?.s) {
      if (!hushNapping && ['quiet','landed'].includes(hushWant) && now - hushSince > napAfter) {
        hushNapping = true;
        hush.ask('sleep');
      }
      if (hush.s.scene !== 'sleep') hushAsleepAt = null;
      else if (hushAsleepAt === null) hushAsleepAt = now;
      else if (hush.s.clip === 'sleep' && now - hushAsleepAt > flyEvery) {
        hushAsleepAt = now;
        hush.ask('fly');
      }
    }
    hushLight.style.opacity = {day:1,night:0}[hushSky] ?? daylight(minutesNow(),{day_starts:'07:00',night_starts:'19:00',fade_minutes:25});
  }
  window.setInterval(hushTick,1000);
  window.hushNap = () => { hushSince = -Infinity; hushTick(); };       // test page only
  hushTick();
  (async () => {
    const info = await (await fetch('/hush/clips.json',{cache:'no-cache'})).json();
    hush = window.hush = new Hush(root.querySelector('.hush-view'),info);
    hush.onframe = s => {
      if (s.clip.startsWith('quiet-landed') && s.frame === 44) burst();
    };
    const wanted = hushWant;
    const ready = hush.start();
    hush.ask(wanted);
    await ready;
  })().catch(error => console.error('Nobi could not start',error));
''')
sub('''  function celebrate() {
    unit.dataset.celebration = 'on';''', '''  function celebrate() {
    hushParty();
  }

  let burstTimer;
  function burst() {
    window.clearTimeout(burstTimer);
    burstTimer = window.setTimeout(() => delete unit.dataset.celebration,2500);
    unit.dataset.celebration = 'on';''')
sub('''      sceneBusy = true;
      unit.dataset.dance = 'active';
      return;
''', '''      hushParty();                       // stand-in: no Celebrate animation has been made yet
''')
sub('''    ninja.addEventListener(type,event => {
      if (event.animationName === 'hush-dance') finishDance();
    });
''', '')
sub('''    if (pose === 'landed') celebrate();
    else delete unit.dataset.celebration;
''', '    hushShow(pose);\n')
(H / 'display-new.html').write_text(t, encoding='utf8', newline='\n')
print('display-new.html', round(len(t) / 1e6, 2), 'MB')
