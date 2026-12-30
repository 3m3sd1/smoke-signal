"""Erase hand-picked stray ink marks from the frames of Landed rough 7 that differ from rough 6. Copies frames-7 to frames-7-ink; originals stay. Run work/ink_find7.py first, then finish.py 7-ink."""
from pathlib import Path
import json
import shutil

import numpy as np
from PIL import Image
from scipy import ndimage as nd

OUT = Path(__file__).resolve().parent
A, B = OUT / 'frames-7/landed-layers', OUT / 'frames-7-ink/landed-layers'
# first frame and position of each stray mark or run of marks: glove, sleeve, satchel strap, scarf edge
STRAY = {(120, 568, 546), (123, 310, 435), (135, 426, 387), (140, 433, 384), (150, 373, 423), (150, 396, 560)}
runs = [t for t in json.loads((OUT / 'work/ink-marks-7.json').read_text()) if tuple(t[0][:3]) in STRAY]
assert len(runs) == len(STRAY), (len(runs), len(STRAY))
shutil.copytree(A, B, dirs_exist_ok=True)
marks = {}
for m in sum(runs, []):
    marks.setdefault(m[0], []).append(m)
for f, items in sorted(marks.items()):
    ink = np.asarray(Image.open(A / f'ink/{f:03d}.png').convert('RGBA')).copy()
    solid = ink[..., 3] > 60
    lab, n = nd.label(solid, np.ones((3, 3)))
    size = nd.sum(solid, lab, range(1, n + 1))
    boxes = nd.find_objects(lab)
    drop = np.zeros_like(solid)
    for _, x, y, px, *_ in items:
        hit = [i for i, (r, c) in enumerate(boxes) if size[i] == px and int((c.start + c.stop) / 2) == x and int((r.start + r.stop) / 2) == y]
        assert len(hit) == 1, (f, x, y, hit)
        drop |= lab == hit[0] + 1
    # soft rim of the mark, but never the rim of a neighbouring line
    rim = nd.binary_dilation(drop, np.ones((3, 3)), 2) & ~nd.binary_dilation(solid & ~drop, np.ones((3, 3)))
    gone = drop | (rim & ~solid)
    ink[gone] = 0
    Image.fromarray(ink).save(B / f'ink/{f:03d}.png')
print(len(runs), 'marks removed on', len(marks), 'frames:', *sorted(marks))
