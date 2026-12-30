# Hush in the app: test version

30 December 2026. A test page that switches between the approved clips the way the app would. It runs on this PC only. `display.html`, the receiver, the client and the Raspberry Pi are unchanged.

```
python art/hush/pose-trial/app-test/serve.py
```

Then open http://127.0.0.1:8792/. A second argument gives another receiver address; "Follow the real signals" appears only when that receiver answers.

## How it switches

- A move starts only at one of its own start points, so every join is an approved one. Requests wait for the next start point. The newest request wins.
- Landed plays once, then Quiet. From Working or Attention he goes through Quiet first.
- Falling asleep: only from Quiet at one point of its loop, so up to 10 s wait. The page falls asleep after 5 minutes of quiet and lets the fly come about once a minute.
- Waking to Quiet uses the approved slow wake-up. **New, not seen by the user before:** when Working, Attention or Landed is needed while he sleeps, the petals go straight to the desk and the slow wake-up is skipped. Changing the request while he nods off also uses the petals.

## Files

`pack.py` makes `packs/` (78 clips, 5,726 pictures, 114 MB) and `stills/` from the finished pictures; `pack.py check` compares them. `hush.js` holds the switching (`Moves`) and the drawing (`Hush`). `index.html` is the page, `daylight.js` a copy from `sleep-transition/player`.

## Checked

- `node test.js`: every switch from every moment of each loop, and 169 hours of random switching. Only approved joins, always arrives, every move gets used.
- `joins.py`: at all 142 joins the picture changes no more than it does next to the join (within .23).
- `cover.py`: the petals hide the change for the sampled sleep, nod, wake and loop pictures against every desk picture that can follow. Worst case 70 pixels, for one fly picture.
- In the browser on this PC: 2,543 pictures, 1 wait, none skipped, none blank, about 5 MB of decoded pictures held at the end. Stills were seen, not motion.

Slowest time until he visibly starts, in seconds: Attention from Quiet 1.4, from Working .8, from Landed 3.7, from sleep 3.9. Landed from Working 3.9, from Attention 3.8.

## Satchel outline while asleep, 30 December

**Fix accepted by the user on 30 December ("It works").** The user saw the outline disappear between scarf and satchel. The accepted m9 sleep pictures had it: no line where the scarf tip passes into the satchel (53 of 108 loop pictures, 159 of 226 fly pictures), and only a hairline round the satchel's flap. `ids_all.py` maps where the parts are seen, `sleep_line.py all` draws the missing ink on copies in `sleep-line/frames/`, `sleep_check.py` checks. The gap is gone on every picture (90 and 91 are covered by the slash trail) and nothing changed away from the line. The m9 files are unchanged. A scan of samples for other parts (`bare_edges.py`) found only steady dark-on-dark edges and cuffs with their own dark band; left as they are. The finished sleep story film still shows the old pictures.

## Starved browser, 30 December

`slow.py` runs the page in browsers held to one processor thread, with part of that thread taken away, and drives it with `slow.mjs`. The share left over was measured, and every browser process was seen to be tied to its thread. "Pi 4" is a rough size from memory of public scores, not a measurement. It leaves out the Pi's graphics chip, memory speed, heat and Chromium build.

| Processor left | Pictures per second, awake | Nodding off and asleep | Waking through the petals | Longest stop | Clips loaded in |
|---|---|---|---|---|---|
| Full speed | 30 | 30 | 30 | .06 s | 5 s |
| About a Pi 4 | 30 | 29.8 | 27.7 | .13 s | 20 s |
| About half a Pi 4 | 25 to 27 | 25 | 10 | 1.9 s | 103 s |
| About a quarter | did not finish loading in 150 s | | | | |

So a Pi 4 should just manage, with little to spare, and the petals are the heaviest part. The user chose to keep the petals as they are (30 December, "keep"). If the real Pi stutters, lighten them first (smaller pictures, decoded earlier). A first version of this test was thrown away: its helpers did not slow the browser.

## Copy of the real display, 30 December

```
python -B art/hush/pose-trial/app-test/build_display.py
python -B art/hush/pose-trial/app-test/try_display.py
```

Then open http://127.0.0.1:8793/try. `build_display.py` reads the real `display.html` and writes `display-new.html`; it stops if a part it replaces has changed. `try_display.py` uses the receiver's own state code with made-up signals and contacts nothing else.

- Text, signal list, dials, clock and frame are the real ones. The four states drive him as on the test page: asleep after 5 minutes of quiet, a fly about once a minute.
- Light follows the clock of the device: day from 7:00, night from 19:00, each fading in over 25 minutes. The test page can hold it at day or night; the display itself has no such control, as the user chose on 30 December ("By the clock").
- Signals still fly from the desk to the list. The old stamp and hand are gone.
- The fireworks now start when he jumps in Landed, not when the state changes.
- **Celebrate has no animation yet.** Landed with the fireworks stands in, once, and then he goes back to what he was doing. The old dance is gone from this copy.
- Seen as stills in the browser: all four states, sleep, day and night, the glyphs and the stand-in. 2,052 pictures without a wait or a skip.

## Receiver, 30 December

At the user's word ("make the change") `pi_server.py` now also serves `/hush/`: only `.js`, `.json`, `.pack` and `.webp` files from a folder named `hush` beside `display.html`, nothing else. Without that folder the display works as before. The browser keeps the clips and asks only whether they changed, by date, because Chromium ignores tags from an HTTP/1.0 server: a reload sends .02 MB instead of 114. Tests: `tests/test_hush_files.py`; all 45 tests pass. The copy was run on the real receiver code with a throwaway key (`reload.mjs`): he takes up a job that was already running when the page opens, which failed before a fix in `hush.js`.

No running receiver was changed or restarted, the real `display.html` is still the old one, and there is no `hush` folder beside it yet. The Pi setup clones the repository, so how the 114 MB of clips reach the Pi is still to be decided.

## Not done


- The Raspberry Pi: speed, memory and the 114 MB download are not tested there.
- Switching the real `display.html` over, and getting the clips onto the Pi. A real Celebrate animation.

## Live test with the Windows client

`python -B art/hush/pose-trial/app-test/live.py`, open http://127.0.0.1:8787/, double-click `live-client/Start test client.cmd` and select Connect. The test copy of the client keeps its own address and key, so the usual client and the real display are untouched. An update sent with its saved address and key was accepted. The client window itself has not been tried by the agent.

**30 December: the user tested it with the test client and real work and said "It works".**
