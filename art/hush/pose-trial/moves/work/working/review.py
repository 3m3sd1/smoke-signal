"""All transitions from every start point, for the user's review. Plain preview look: no inner ink lines.

python review.py render [ROUTE ...] [jobs=N]   missing or outdated pictures only
python review.py film [ROUTE ...]              one clip per route, sheets, and the player when every clip exists
"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import base64, json, re, subprocess, sys
import numpy as np
from PIL import ImageDraw, ImageFilter, ImageFont
M = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(M)); sys.path.insert(0, str(M / 'work/working'))
import working_finish as w
from ground import LANDED_RISE, shadow
from starts import OUT, BACK, TO_WORK, TO_QUIET
W = M / 'work/working'; O = W / 'preview'
AT = (7, 45, 82, 119, 156, 194, 231, 268)
LOOPS = {'q': 'quiet-ends.blend', 'k': 'grip-B4.blend', 'call': 'attention-ends.blend'}
# route: title, names, frames, loop before, loop after, the start the user already accepted
ROUTES = {
    'quiet-working': ('Quiet to Working', TO_WORK, 55, 'q', 'k', '060'),
    'working-quiet': ('Working to Quiet', TO_QUIET, 55, 'k', 'q', '060'),
    'quiet-attention': ('Quiet to Attention', [f'quiet-attention-{n:03d}' for n in AT], 43, 'q', 'call', '119'),
    'attention-quiet': ('Attention to Quiet', [f'attention-quiet-{n:03d}' for n in (10, 47, 84, 121, 159, 196, 233, 270)], 35, 'call', 'q', None),
    'working-attention': ('Working to Attention', OUT, 55, 'k', 'call', '060'),
    'attention-working': ('Attention to Working', BACK, 55, 'call', 'k', '060'),
    'quiet-landed': ('Landed, from Quiet and back', [f'quiet-landed-{n:03d}' for n in AT], 100, 'q', 'q', '119')}
wrap = lambda f: (f - 1) % 298 + 1
# scenes made by working_moves.py run on past 298; the loop scenes with a move laid over them wrap round
runs_on = lambda n: 'working' in n
blend = lambda n: W / (LOOPS[n] if n in LOOPS else f'reach-{n}.blend' if runs_on(n) else f'{n}.blend')
asked = [a for a in sys.argv[2:] if a in ROUTES] or list(ROUTES)
font = ImageFont.truetype('arial.ttf', 17)


def frames(n, count):
    a = int(n[-3:]) + 1
    return [f if runs_on(n) else wrap(f) for f in range(a, a + count)]


def picture(n, f):
    return O / f'{n}-{f:03d}.png'


def whole(p):
    """The picture is there and was written to its end."""
    if not p.exists() or p.stat().st_size < 1000:
        return False
    with p.open('rb') as f:
        f.seek(-12, 2)
        return b'IEND' in f.read()


def render():
    want = {n: list(range(1, 299)) for n in LOOPS}
    if 'loops' in sys.argv:
        asked.clear()
    elif any(a in ROUTES for a in sys.argv[2:]):
        want = {}
    for r in asked:
        for n in ROUTES[r][1]:
            want[n] = frames(n, ROUTES[r][2])
    jobs = []
    for n, fr in want.items():
        if not blend(n).exists():
            print('NO SCENE', n); continue
        made = blend(n).stat().st_mtime
        old = n.endswith('060') and 'attention-quiet' not in n or n in LOOPS       # accepted pictures are kept
        todo = [f for f in fr if not whole(picture(n, f)) or (not old and picture(n, f).stat().st_mtime < made)]
        k = max(1, round(len(todo) / 60))
        jobs += [(n, todo[i::k]) for i in range(k) if todo]
    print(sum(len(f) for _, f in jobs), 'pictures in', len(jobs), 'jobs', flush=True)

    def go(j):
        n, f = j
        c = subprocess.run(['C:/Program Files/Blender Foundation/Blender 4.3/blender.exe', '-b', '-t', '3', '--factory-startup', '--disable-autoexec', str(blend(n)), '-P', str(W / 'still.py'),
                            '--', str(O / n), *map(str, f)], capture_output=True).returncode
        missing = [x for x in f if not whole(picture(n, x))]
        if c or missing:
            print('PROBLEM', n, c, missing[:5], flush=True)

    many = next((int(a[5:]) for a in sys.argv if a.startswith('jobs=')), 5)
    with ThreadPoolExecutor(many) as p:
        list(p.map(go, jobs))
    print('rendered', flush=True)


def edge(a):
    m = a.getchannel('A').point(lambda x: 255 if x > 127 else 0)
    ring = w.Image.fromarray(np.asarray(m.filter(ImageFilter.MaxFilter(5))) - np.asarray(m.filter(ImageFilter.MinFilter(5)))).filter(ImageFilter.GaussianBlur(.7))
    line = w.Image.new('RGBA', a.size, (34, 62, 46, 0)); line.putalpha(ring); return line


plain = w.Image.alpha_composite(w.Image.open(w.BG / 'day.png').convert('RGBA'), w.Image.open(w.BG / 'branch.png').convert('RGBA'))


def pic(x):
    n, f, u, label = x
    a = w.Image.open(picture(n, f)).convert('RGBA').resize((784, 896), w.Image.Resampling.LANCZOS)
    big = plain.copy()
    big.alpha_composite(shadow(LANDED_RISE.get(120 + u, 0.) if 'landed' in n else 0.))
    big.alpha_composite(w.outlined(a, edge(a)), (196, 0))
    small = big.convert('RGB').resize((588, 448), w.Image.Resampling.BOX)
    if label:
        ImageDraw.Draw(small).text((10, 422), label, fill=(34, 62, 46), font=font)
    return small


def write(name, order):
    """Pictures go to ffmpeg in blocks, so a long clip does not fill the memory. Returns how much each picture differs from the one before."""
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '588x448', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '19',
                          '-g', '15', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(M / name)], stdin=subprocess.PIPE)
    last, steps = None, []
    with ThreadPoolExecutor(8) as pool:
        for i in range(0, len(order), 160):
            for x in pool.map(pic, order[i:i + 160]):
                b = np.asarray(x.crop((0, 0, 588, 415)), np.int16)
                steps.append(0. if last is None else float(np.abs(b - last).mean())); last = b
                p.stdin.write(x.tobytes())
    p.stdin.close(); assert p.wait() == 0
    print(name, len(order), 'frames', round((M / name).stat().st_size / 1e6, 1), 'MB', flush=True)
    return steps


def film(r):
    title, names, count, before, after, known = ROUTES[r]
    order, parts, cuts = [], [], []
    for i, n in enumerate(names):
        fr = frames(n, count)
        label = f'{title}: {i + 1} of {len(names)}' + (' (approved)' if known and n.endswith(known) else '')
        at = len(order)
        order += [*((before, wrap(fr[0] - 15 + j), 0, label) for j in range(15)), *((n, f, u, label) for u, f in enumerate(fr)), *((after, wrap(fr[-1] + 1 + j), 0, label) for j in range(15))]
        parts.append((f'{i + 1} of {len(names)}' + (', approved' if known and n.endswith(known) else ''), at / 30, len(order) / 30)); cuts += [(n, at + 15), (n, at + 15 + count)]
    steps = write(f'Review-{r}.mp4', order)
    usual = float(np.median(steps))
    print('usual step', round(usual, 2), 'worst join', max((round(steps[c], 2), n) for n, c in cuts), flush=True)
    (W / f'review-{r}.json').write_text(json.dumps(dict(title=title, parts=parts)))
    pick = [round(x * (count - 1)) for x in (.04, .12, .2, .28, .36, .44, .52, .6, .7, .82)]
    page = w.Image.new('RGB', (10 * 200, len(names) * 204))
    cells = [(c, row, (n, frames(n, count)[u], u, '')) for row, n in enumerate(names) for c, u in enumerate(pick)]
    with ThreadPoolExecutor(8) as pool:
        for (c, row, _), x in zip(cells, pool.map(pic, [x for _, _, x in cells])):
            page.paste(x.crop((74, 0, 514, 448)).resize((200, 204)), (c * 200, row * 204))
    page.save(W / f'review-{r}.png')


def chains():
    """Landed from Working and from Attention: back to Quiet first, then the next Landed start point that comes round."""
    order, parts = [], []
    for title, names, count, before in (('Working to Landed', TO_QUIET, 55, 'k'), ('Attention to Landed', ROUTES['attention-quiet'][1], 35, 'call')):
        found = []
        for n in names:
            end = int(n[-3:]) + count
            found.append((min((a - end) % 298 for a in AT), n, end))
        found.sort()
        print(title, 'waits in Quiet, frames:', [x[0] for x in found], flush=True)
        for what, (wait, n, end) in (('shortest wait', found[0]), ('longest wait', found[-1])):
            if what == 'longest wait' and wait == found[0][0]:
                continue
            fr = frames(n, count)
            land = f'quiet-landed-{next(a for a in AT if (a - end) % 298 == wait):03d}'
            lf = frames(land, 100)
            label = f'{title}, {what}'
            at = len(order)
            order += [*((before, wrap(fr[0] - 15 + j), 0, label) for j in range(15)), *((n, f, u, label) for u, f in enumerate(fr)), *(('q', wrap(end + 1 + j), 0, label) for j in range(wait)),
                      *((land, f, u, label) for u, f in enumerate(lf)), *(('q', wrap(lf[-1] + 1 + j), 0, label) for j in range(20))]
            parts.append((label, at / 30, len(order) / 30))
    write('Review-to-landed.mp4', order)
    (W / 'review-to-landed.json').write_text(json.dumps(dict(title='Landed, from Working or Attention', parts=parts)))


def player():
    keys = [*ROUTES, 'to-landed']
    if not all((W / f'review-{k}.json').exists() for k in keys):
        return print('player waits for the other clips')
    info = [json.loads((W / f'review-{k}.json').read_text()) for k in keys]
    t = (M / 'Working-player.html').read_text(encoding='utf8')
    a, b = t.index('const clips=['), t.index('const $=')
    clips = ',\n'.join('"data:video/mp4;base64,' + base64.b64encode((M / f'Review-{k}.mp4').read_bytes()).decode() + '"' for k in keys)
    menus = [[['All of them', 0, 9999], *([l, round(x, 3), round(y - .03, 3)] for l, x, y in i['parts'])] for i in info]
    t = t[:a] + f'const clips=[{clips}];\nconst menus={json.dumps(menus)};\n' + t[b:]

    def sub(old, new):
        nonlocal t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    sub('<title>Working player</title>', '<title>Hush transitions: review player</title>')
    t = re.sub(r'<select id="part".*?</select>\s*<select id="clip".*?</select>', lambda _: '<select id="clip" aria-label="Move">' + ''.join(f'<option value="{i}">{x["title"]}</option>' for i, x in enumerate(info))
               + '</select>\n<select id="part" aria-label="Start point"></select>', t, flags=re.S)
    sub("$('clip').onchange=e=>load(+e.target.value);", "$('clip').onchange=e=>pickMove(+e.target.value);\n"
        "function pickMove(i){$('part').innerHTML=menus[i].map(m=>`<option value=\"${m[1]},${m[2]}\">${m[0]}</option>`).join('');from=0;to=9999;load(i)}")
    sub('load(0);\n', 'pickMove(0);\n')
    (M / 'Transitions-review-player.html').write_text(t, encoding='utf8', newline='\n')
    print('player', round(len(t) / 1e6, 1), 'MB')


if sys.argv[1] == 'render':
    render()
elif sys.argv[1] == 'film':
    for r in asked:
        film(r)
elif sys.argv[1] == 'chains':
    chains()
if sys.argv[1] in ('film', 'chains', 'player'):
    player()
