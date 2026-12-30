"""The soft ground shadow of the earlier Quiet export, as a layer to lay under the art. Same recipe as
sleep-transition/player/quiet_export.py, with one addition: a boot's shadow fades and spreads while Hush is in the air."""
from functools import lru_cache
import numpy as np
from PIL import Image
from scipy import ndimage as nd

# height of the boots in Landed, in scene units, by scene frame (work/feet.py)
LANDED_RISE = {167: .15, 168: .263, 169: .338, 170: .375, 171: .375, 172: .338, 173: .263, 174: .15,
               181: .054, 182: .09, 183: .108, 184: .108, 185: .09, 186: .054}


@lru_cache(None)
def shadow(rise=0.):
    y, x = np.mgrid[:896, -196:980]
    r = np.clip(((x - 398) / 690) ** 2 + ((y - 328) / 760) ** 2, 0, 1)
    wash = np.array([255, 240, 207]) - r[..., None] * [16, 37, 48]
    e = lambda cx, cy, sx, sy: np.exp(-.5 * (((x - cx) / sx) ** 2 + ((y - cy) / sy) ** 2))
    s = .17 * e(424, 760, 201, 51) + .13 * e(440, 784, 186, 28)
    a, b = np.deg2rad(19), np.deg2rad(11)
    for wx, wy in [(-1.918, -2.469), (-1.918, -1.267), (1.016, -2.469), (1.016, -1.267), (-.63, 0), (.63, 0)]:
        boot = wy == 0
        px = 392 + (np.cos(a) * wx - np.sin(a) * wy) * 896 / 6.94
        py = 448 + (2.47 * np.cos(b) - np.sin(b) * (np.sin(a) * wx + np.cos(a) * wy)) * 896 / 6.94
        k, w = (max(0., 1 - 1.8 * rise), 1 + rise) if boot else (1., 1.)
        s += k * (.29 * e(px, py, (44 if boot else 23) * w, 6 * w) + .22 * e(px, py, (37 if boot else 14) * w, 2.7 * w))
    k = np.array([153, 147, 123.])
    black = np.clip(s * (k * wash).sum(-1) / (wash ** 2).sum(-1), 0, 1)
    layer = np.zeros((896, 1176, 4), np.uint8)
    layer[..., 3] = np.rint(black * 255)
    return Image.fromarray(layer)


LINE = (34, 62, 46)      # softer than the old (22, 48, 33); the user chose it on 28 December 2026
BRUSH = np.array([[0, 0, 1, 0, 0], [1] * 5, [1] * 5, [1] * 5, [0, 0, 1, 0, 0]], bool)


def outlined(art, ink):
    """Art and ink with the bold outline of the earlier Quiet export (layers/ink/quiet/comp.py, brush), all lines in LINE."""
    lines = np.asarray(ink).copy()
    lines[..., :3] = LINE
    ink = Image.fromarray(lines)
    figure = Image.new('RGBA', art.size)
    figure.alpha_composite(art)
    figure.alpha_composite(ink)
    edge = np.zeros((*art.size[::-1], 4), np.uint8)
    edge[..., :3] = LINE
    edge[..., 3] = nd.grey_dilation(np.asarray(figure)[..., 3], footprint=BRUSH)
    edge = Image.fromarray(edge)
    edge.alpha_composite(figure)
    return edge
