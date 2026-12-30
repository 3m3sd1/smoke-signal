"""Quiet -> Working and Working -> Quiet from any start point: the accepted moves, with the corrections made for the Attention routes.

blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P quiet_moves.py -- NAME [draft '{}' over]
NAME is quiet-working-NNN or working-quiet-NNN. The user accepted 060; it is not rebuilt here. Takes attention_moves.py and leaves out
everything that belongs to Attention: the raised arm, the turned head, the wide eyes and the changed timing. Neither script is changed.
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
path = HERE / 'attention_moves.py'
text = path.read_text(encoding='utf8')


def cut(start, stop, new=''):
    """Replace from start up to, not including, stop."""
    global text
    assert text.count(start) == 1, (text.count(start), start)
    a = text.index(start)
    b = text.index(stop, a + len(start))
    text = text[:a] + new + text[b:]


def swap2(old, new):
    global text
    assert text.count(old) == 1, (text.count(old), old)
    text = text.replace(old, new)


swap2('''"ENTER = name.startswith('attention')")''', '''"ENTER = name.startswith('quiet')\\nassert not name.endswith('060'), 'accepted: leave it alone'")''')
cut("if ENTER:\n    T.update(face_off", "RAISE = 30.\n")                       # the accepted timing stays
swap2("BLINKS = (6,) if ENTER else (9, 31)", "BLINKS = ()")
swap2("POPS = () if ENTER else ((1, 3, 6, 11), (31, 34, 40, 51))", "POPS = ()")
cut("for f in FR:\n    u = f - FR[0]\n    if ENTER:           # up to", "HEADS = {}\nstore")      # the left arm stays Quiet's
swap2("facing = 1 - burst(u, 'face_off') if ENTER else max(window(u, 'hey'), burst(u, 'face'))", "facing = 0.")
cut("swap(\"print('SAVED', name)\"", "swap(\"    P['Satchel'].matrix")
# Leaving Working from 099 or 159 the left elbow would swing in within one frame: hold it a little further forward while the scroll goes down
OUTWARD = {'working-quiet-099': (0, -.2, 0), 'working-quiet-159': (0, -.2, 0)}
import os
import sys
nudge = [float(x) for x in os.environ['NUDGE'].split(',')] if 'NUDGE' in os.environ else OUTWARD.get(sys.argv[sys.argv.index('--') + 1])
if nudge:
    swap2("# Other start points than the accepted one", f"""swap("        S = mix(chest @ q0['Shoulder' + d]", "        e.translation += Vector({tuple(nudge)}) * (4 * take * (1 - take)) if d == '.L' else Vector()\\n        S = mix(chest @ q0['Shoulder' + d]")
# Other start points than the accepted one""")
exec(compile(text, str(path), 'exec'), {'__name__': 'quiet_moves', '__file__': str(path)})
