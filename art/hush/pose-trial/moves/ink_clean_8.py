"""Erase hand-picked stray ink marks from Landed rough 8. Copies frames-8 to frames-8-ink; originals stay. Run work/ink_find8.py first, then finish.py 8-ink."""
from pathlib import Path
import json
import shutil

import numpy as np
from PIL import Image
from scipy import ndimage as nd

OUT = Path(__file__).resolve().parent
A, B = OUT / 'frames-8/landed-layers', OUT / 'frames-8-ink/landed-layers'
# first frame and position of each stray mark or run of marks: glove, sleeve, satchel strap, scarf edge
STRAY = {(123, 569, 546), (126, 302, 421), (128, 391, 580), (131, 316, 449), (136, 443, 378), (136, 453, 371), (137, 420, 383), (150, 372, 443), (150, 376, 443),
         (150, 394, 579), (152, 352, 465), (155, 338, 462), (162, 496, 589), (164, 362, 460), (166, 487, 424), (169, 457, 350), (169, 454, 352), (169, 449, 353),
         (170, 458, 347), (171, 449, 349), (171, 445, 350), (173, 596, 479), (177, 347, 464), (179, 320, 443), (179, 612, 628), (181, 323, 418), (183, 344, 413),
         (184, 402, 552), (186, 308, 415)}
runs = [t for t in json.loads((OUT / 'work/ink-marks-8.json').read_text()) if tuple(t[0][:3]) in STRAY]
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
