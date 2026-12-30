"""One line per start point, and what is new or worse compared with the accepted 060."""
import re
from pathlib import Path
from starts import OUT, BACK, TO_WORK, TO_QUIET
W = Path(__file__).resolve().parent


def nums(line):
    return [float(x) for x in re.findall(r'(?<![\w.])-?\d+(?:\.\d+)?(?![\w.])', line)]


def read(n):
    log = (W / f'reach-{n}.log').read_text(encoding='utf8', errors='replace')
    chk = (W / f'check-{n}.log').read_text(encoding='utf8', errors='replace')
    r = dict(hits={m[1].strip(): eval(m[2]) for m in re.finditer(r'HIT (.*?) (\[[\d, ]*\])', chk)}, done='SAVED' in log and 'SPEED elbow.R' in chk)
    for d in 'LR':
        r['turn' + d] = nums(re.search(rf"BEND \.{d} upper arm turning (.*)", log)[1])
        r['bend' + d] = nums(re.search(rf"BEND \.{d} ([\d ]+)\n", log)[1])
        r['wrist' + d] = nums(re.search(rf"WRIST \.{d} (.*)", log)[1])
        r['short' + d] = float(re.search(rf"SHORT \.{d} grips miss by ([\d.]+)", log)[1])
        r['step' + d] = nums(re.search(rf'STEP Hand\.{d} (.*)', chk)[1])
    r['glove'] = nums(re.search(r'HANDLE into glove (.*)', chk)[1])
    r['wrap'] = nums(re.search(r'HANDLE wrapped, of 12 directions (.*)', chk)[1])
    r['join'] = [x for m in re.finditer(r'JOIN .*', log) for x in map(float, re.findall(r"(?::|by) (-?[\d.]+)", m[0]))]
    r['strap'] = max(max(nums(m[1])) for m in re.finditer(r'percent of points under the cloth (.*)', chk))
    r['off'] = [max(map(int, m.split())) for m in re.findall(r"OFFBODY '.*?' ([\d ]+)", chk)]
    return r


def spikes(v, floor):
    """Single frames that stand far above both neighbours: a flip, not a burst."""
    return [i for i in range(1, len(v) - 1) if v[i] > floor and v[i] > 2.2 * max(v[i - 1], v[i + 1])]


for group in (OUT, BACK, TO_WORK, TO_QUIET):
    ref = read(next(n for n in group if n.endswith('060')))
    print('\n', group[0][:-4], '| accepted: turn', [max(ref['turn' + d]) for d in 'LR'], 'wrist', [max(ref['wrist' + d]) for d in 'LR'], 'short', ref['shortL'], ref['shortR'], 'glove', max(ref['glove']))
    for n in group:
        try:
            r = read(n)
        except Exception as e:
            print(n, 'NOT READY', repr(e)[:80]); continue
        new = {k: v if len(v) < 9 else f'{v[0]}-{v[-1]} ({len(v)})' for k, v in r['hits'].items() if k not in ref['hits'] or len(v) > len(ref['hits'][k]) + 3}
        print(n, 'ok' if r['done'] else 'UNFINISHED', '| turn', [max(r['turn' + d]) for d in 'LR'], 'flips', {d: spikes(r['turn' + d], 350) for d in 'LR'}, '| bend jump', [max(abs(a - b) for a, b in zip(r['bend' + d], r['bend' + d][1:])) for d in 'LR'],
              '| wrist', [max(r['wrist' + d]) for d in 'LR'], '| short', r['shortL'], r['shortR'], '| glove', max(r['glove']), '| join', max(map(abs, r['join'])), '| strap', r['strap'], '| strap off body', r['off'], '| hand step', [max(r['step' + d]) for d in 'LR'], '| new', new)
