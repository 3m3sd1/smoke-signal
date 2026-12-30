"""Where two parts meet with no ink between them, in samples of both sleep clips: python -B bare_edges.py"""
import subprocess
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from PIL import Image
from scipy import ndimage as nd

from sleep_line import H, K, comp9, raw

NAMES = ['none', 'satchel', 'scarf', 'hood', 'robe', 'glove', 'cuff', 'trouser', 'boot', 'sword', 'strap', 'blade']
B = 'C:/Program Files/Blender Foundation/Blender 4.3/blender.exe'
PICK = {'loop': range(1, 109, 9), 'gag': range(1, 227, 9)}


def shoot(j):
    c, i = j
    d = H / f'sleep-line/parts/{c}'
    d.mkdir(parents=True, exist_ok=True)
    f = [f for f in list(PICK[c])[i::2] if not (d / f'{f:03d}.png').exists()]
    if f:
        subprocess.run([B, '-b', '-t', '2', '--factory-startup', '--disable-autoexec', str(K / f'm8/{c}.blend'), '-P', str(H / 'ids_parts.py'), '--', str(d), *map(str, f)], capture_output=True, check=True)


if __name__ == '__main__':
    with ThreadPoolExecutor(4) as p:
        list(p.map(shoot, [(c, i) for c in PICK for i in (0, 1)]))
    found = defaultdict(list)
    for c in PICK:
        for f in PICK[c]:
            a = np.asarray(Image.open(H / f'sleep-line/parts/{c}/{f:03d}.png'))
            g = np.where(a[..., 3] > 128, np.rint(a[..., 0] / 16).astype(int), -1)
            d = 'solid' if c == 'gag' and 138 <= f <= 143 else 'notrail' if c == 'gag' and 90 <= f <= 93 else 'main'
            ink = np.asarray(Image.open(raw(c, f) / f'{d}-ink' / f'{f:03d}.png'))[..., 3] / 255
            ink = nd.maximum_filter(ink, 5) > .4
            for i in range(1, 12):
                near = nd.binary_dilation(g == i)
                for j in range(i + 1, 12):
                    e = (near & (g == j)).reshape(896, 2, 1176, 2).max((1, 3)) & ~ink
                    lab, n = nd.label(e, np.ones((3, 3)))
                    if n:
                        size = nd.sum(e, lab, range(1, n + 1))
                        k = int(size.argmax())
                        if size[k] >= 10:
                            y, x = nd.center_of_mass(e, lab, k + 1)
                            found[f'{NAMES[i]} / {NAMES[j]}'].append((c, f, int(size[k]), int(x), int(y)))
    for k, v in sorted(found.items(), key=lambda x: -max(y[2] for y in x[1])):
        print(k, len(v), 'samples of', sum(map(len, PICK.values())), 'longest', sorted(v, key=lambda x: -x[2])[:4])
