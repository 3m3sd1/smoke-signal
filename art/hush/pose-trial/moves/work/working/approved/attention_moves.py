"""Working -> Attention and back. The accepted moves between Quiet and Working (working_moves.py) with the accepted arm raise (the lift) on top.

blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P attention_moves.py -- NAME [draft ['{"take": [8, 18]}']]
NAME is working-attention-060 or attention-working-060. Writes work/working/reach-NAME.blend. working_moves.py itself is not changed.

At any frame Attention is Quiet plus a raised left arm, a turned head and wider eyes, so only those are added:
leaving Working he looks up (big eyes), puts scroll and brush down, and springs up while the arm shoots up exactly as in the accepted lift;
going back the hand gives a small lift, drops fast, and the pickup follows with the user's slower grabs.
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
path = HERE / 'working_moves.py'
text = path.read_text(encoding='utf8')


def swap(old, new):
    global text
    assert text.count(old) == 1, (text.count(old), old)
    text = text.replace(old, new)


swap("ENTER = name.startswith('quiet')", "ENTER = name.startswith('attention')")
swap("LSOFT = (.5 if ENTER else 1.,)", '''LSOFT = (.5 if ENTER else 1.,)
# face: 1 is Attention's head and eyes, 0 the desk's. RAISE: the frame where the accepted lift's arm (its frame 137) begins.
if ENTER:
    T.update(face_off=(4, 9), drop=(1, 10), rise_a=(0, 3), look_pot=(3, 8))
else:
    T.update(lift=(0, 5), slide=(8, 22), desk=(7, 18), desk_off=(20, 27), take=(8, 18), handL=(18, 29), carry=(17, 27), pot=(19, 27), dip=(25, 30),
             handR=(31, 43), pot_off=(33, 41), up=(34, 40), up_off=(40, 51), look_desk=(8, 13), look_desk_off=(18, 23), look_pot=(17, 22), look_pot_off=(30, 35),
             hey=(0, 4), hey_off=(8, 13), face=(30, 36))
RAISE = 30.
BLINKS = (6,) if ENTER else (9, 31)      # with the quick head turns
POPS = () if ENTER else ((1, 3, 6, 11), (31, 34, 40, 51))      # eyes: grow from, full by, full until, back by''')
swap("QUIET, WORK = read(HERE / 'work/shine/quiet.blend', FR), read(W / 'grip-B4.blend', FR)", '''QUIET, WORK = read(HERE / 'work/shine/quiet.blend', FR), read(W / 'grip-B4.blend', FR)
CALL, LIFT = read(HERE / 'work/shine/attention.blend', FR), read(HERE / 'work/shine/lift.blend', range(120, 163))
LEFT = [b + '.L' for b in ('Shoulder', 'Elbow', 'Hand')]


def lifted(g):
    """The accepted lift's left arm at any moment, relative to the chest."""
    g = min(162., max(120., g))
    a = min(161, int(g))
    return {b: mix(LIFT[a][b], LIFT[a + 1][b], g - a) for b in LEFT}


for f in FR:
    u = f - FR[0]
    if ENTER:           # up to the lift's highest point, then its path backwards
        arm = lifted(150 - 14 * burst(u, 'drop'))
        near_loop, w = CALL[f], 1 - burst(u, 'rise_a')
        end, v = QUIET[f], burst(u, 'drop')
    else:
        arm = lifted(137 + u - RAISE)
        near_loop, w = CALL[f], ease((u - RAISE - 12) / (54 - RAISE - 12))
        end, v = QUIET[f], 1 - ease((u - RAISE) / 3)
    for b in LEFT:
        QUIET[f][b] = mix(mix(arm[b], end[b], v), near_loop[b], w)
HEADS = {}
store = W / f"heads-{(HERE / 'work/shine/attention.blend').stat().st_mtime_ns}.pickle"
if store.exists():
    HEADS = pickle.loads(store.read_bytes())
else:
    bpy.ops.wm.open_mainfile(filepath=str(HERE / 'work/shine/attention.blend'))
    light(bpy.context.scene)
    B = bpy.context.scene.objects[RIG].pose.bones
    for f in FR:
        bpy.context.scene.frame_set(f)
        HEADS[f] = {b: [list(r) for r in B[b].matrix] for b in ('Neck', 'Head')} | {k: float(B['Head'][k]) for k in ('Gaze X', 'Gaze Y', 'Surprise', 'Concerned', 'Blink')}
    store.write_bytes(pickle.dumps(HEADS))


def turn_by(q, w):
    """Part of a turn, the short way round."""
    return Quaternion().slerp(-q if q.w < 0 else q, w)


def bump(u, pop):
    a, b, c, d = pop
    return ease((u - a) / (b - a)) * (1 - ease((u - c) / (d - c)))


def eyes(u, f, facing):
    """Blink, surprise and concern for this frame."""
    call = HEADS[f]
    blink = max([FACE[f]['Blink'] * (1 - facing) + call['Blink'] * facing] + [max(0., 1 - abs(u - b) / 3) for b in BLINKS])
    return dict(Blink=min(1., blink), Concerned=call['Concerned'] * facing,
                Surprise=max([FACE[f]['Surprise'] * (1 - facing) + call['Surprise'] * facing] + [bump(u, p) for p in POPS]))''')
swap("bpy.ops.wm.open_mainfile(filepath=str(W / f'{name}.blend'))", "bpy.ops.wm.open_mainfile(filepath=str(W / f\"{name.replace('attention', 'quiet')}.blend\"))")
swap("base = {}\n", "base, FACE = {}, {}\n")
swap("DOCK = QUIET[61]", '''    FACE[f] = {k: float(P['Head'].get(k, 0)) for k in ('Blink', 'Surprise')}
DOCK = QUIET[61]''')
swap("    away = Quaternion((0, 1, 0), radians(13 * window(u, 'pot')))\n", '''    away = Quaternion((0, 1, 0), radians(13 * window(u, 'pot')))
    facing = 1 - burst(u, 'face_off') if ENTER else max(window(u, 'hey'), burst(u, 'face'))
    toward = {b: turn_by(Matrix(HEADS[f][b]).to_quaternion() @ b0[b.lower() + 'q'].inverted(), facing) for b in ('Neck', 'Head')}
    q = toward['Neck'] @ q
''')
swap("    now = P['Head'].matrix.copy()\n    p, q = at(now)\n", '''    now = P['Head'].matrix.copy()
    p, q = at(now)
    q = toward['Head'] @ toward['Neck'].inverted() @ q
''')
swap("neck=P['Neck'].matrix_basis.copy(),", "neck=P['Neck'].matrix_basis.copy(), neckq=P['Neck'].matrix.to_quaternion(), headq=P['Head'].matrix.to_quaternion(),")
swap("    gx, gy = b0['gaze']\n", '''    gx, gy = (a * (1 - facing) + HEADS[f][k] * facing for a, k in zip(b0['gaze'], ('Gaze X', 'Gaze Y')))
    look_at = eyes(u, f, facing)
''')
swap("            if bent <= 30:\n", "            if bent <= 30 or on == 0:      # a raised or resting hand keeps its accepted wrist\n")
swap("grip=close, gaze=", "eyes=look_at, grip=close, gaze=")
swap("or 'Gaze' in c.data_path]", "or any(k in c.data_path for k in ('Gaze', 'Blink', 'Surprise', 'Concerned'))]")
swap("    for o in (scroll, brush):\n        o.location = k['tools']", '''    for n, v in k['eyes'].items():
        P['Head'][n] = float(v)
        P['Head'].keyframe_insert(f'["{n}"]', frame=f)
    for o in (scroll, brush):
        o.location = k['tools']''')
swap("ready.translation += Vector((-.05, .02, .13)) * hover", "ready.translation += Vector((-.05, .02, .13) if ENTER else (-.12, -.09, .07)) * hover      # with his head up the cuff needs more room from the scarf")
swap("ROOM = (.31, .09)", "ROOM = (.31, .09 if ENTER else .14)")
swap("else (5, 11, 36, 44)", "else (0, 4, 35, 42)")
swap("print('SAVED', name)", '''f = FR[0] if ENTER else FR[-1]
s.frame_set(f)
for b in ('Neck', 'Head'):
    off = P[b].matrix.to_quaternion().rotation_difference(Matrix(HEADS[f][b]).to_quaternion()).angle
    print('JOIN', f, b, 'off by', round((P[b].matrix.translation - Matrix(HEADS[f][b]).translation).length, 4), round(degrees(min(off, 2 * pi - off)), 2), 'degrees',
          {k: round(P['Head'][k] - HEADS[f][k], 3) for k in ('Gaze X', 'Gaze Y', 'Surprise', 'Concerned', 'Blink')} if b == 'Head' else '')
print('SAVED', name)''')
exec(compile(text, str(path), 'exec'), {'__name__': 'attention_moves', '__file__': str(path)})
