"""working_base.py for any start point, also across the loop's seam (frame 298 to 1). working_base.py itself is not changed.

blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P start_base.py -- NAME
NAME is quiet-working-NNN or working-quiet-NNN; the move starts on loop frame NNN + 1. Frames in the new scene always run on (259 to 313);
frame 299 is the loop's frame 1.
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
path = HERE / 'working_base.py'
text = path.read_text(encoding='utf8')


def swap(old, new, times=1):
    global text
    assert text.count(old) == times, (text.count(old), old)
    text = text.replace(old, new)


swap("HERE = Path(__file__).resolve().parent\n", "HERE = Path(__file__).resolve().parent\nwrap = lambda f: (f - 1) % 298 + 1\n")
swap("    clip = next(c for c in bridges if (c['source'], c['target'], c['start']) == (source, target, int(start)))\n",
     "    clip = dict(source=source, target=target, start=int(start), end=(int(start) + 54) % 298, frames=55)\n")
swap("    frames = tuple(f for f, _ in module['Desk'](s).bake(clip))\n", "    real = tuple(f for f, _ in module['Desk'](s).bake(clip))\n    frames = tuple(range(real[0], real[0] + 55))\n")
swap("    assert frames == tuple(range(frames[0], frames[0] + len(frames))), 'choose a move that does not cross the loop seam'\n", "    assert real == tuple(map(wrap, frames))\n")
swap("    s.frame_set(f)\n    values[f]", "    s.frame_set(wrap(f))\n    values[f]")
swap("    s.frame_set(f)\n    C['transfer_body']", "    s.frame_set(wrap(f))\n    C['transfer_body']")
swap("shape.eval_time = 10 * f\n", "shape.eval_time = 10 * wrap(f)\n")
swap("for part in ('Crossbody \\u2022 front', 'Crossbody \\u2022 rear', 'Buckle'):\n    shape = s.objects[part].data.shape_keys\n",
     "for part in ('Crossbody \\u2022 front', 'Crossbody \\u2022 rear', 'Buckle', *(('Scarf \\u2022 fold', 'Scarf \\u2022 windward') if frames[-1] > 298 else ())):\n"
     "    shape = s.objects[part].data.shape_keys\n    if part.startswith('Scarf'):      # a driver runs these on the frame number, which stops at 298\n        shape.driver_remove('eval_time')\n")
exec(compile(text, str(path), 'exec'), {'__name__': 'start_base', '__file__': str(path)})
