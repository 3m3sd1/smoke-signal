"""Working -> Attention and back. The accepted moves between Quiet and Working (working_moves.py) with the accepted arm raise (the lift) on top.

blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P attention_moves.py -- NAME [draft ['{"take": [8, 18]}']]
NAME is working-attention-NNN or attention-working-NNN; the move starts on loop frame NNN + 1 (start_base.py makes its base scene). The user accepted 060. Writes work/working/reach-NAME.blend. working_moves.py itself is not changed.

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
swap("QUIET, WORK = read(HERE / 'work/shine/quiet.blend', FR), read(W / 'grip-B4.blend', FR)", '''LOOP = range(1, 299)
QUIET, WORK, CALL = ({f: d[wrap(f)] for f in FR} for d in (read(q, LOOP) for q in (HERE / 'work/shine/quiet.blend', W / 'grip-B4.blend', HERE / 'work/shine/attention.blend')))
LIFT = read(HERE / 'work/shine/lift.blend', range(120, 163))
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
store = W / f"headsall2-{(HERE / 'work/shine/attention.blend').stat().st_mtime_ns}.pickle"
if store.exists():
    HEADS = pickle.loads(store.read_bytes())
else:
    bpy.ops.wm.open_mainfile(filepath=str(HERE / 'work/shine/attention.blend'))
    light(bpy.context.scene)
    B = bpy.context.scene.objects[RIG].pose.bones
    for f in LOOP:
        bpy.context.scene.frame_set(f)
        HEADS[f] = {b: [list(r) for r in B[b].matrix] for b in ('Neck', 'Head', 'Torso')} | {k: float(B['Head'][k]) for k in ('Gaze X', 'Gaze Y', 'Surprise', 'Concerned', 'Blink')}
    store.write_bytes(pickle.dumps(HEADS))
SWAY = {f: HEADS[f]['Torso'] for f in range(61, 116)}
BAGS = W / f"bags-{(HERE / 'work/shine/quiet.blend').stat().st_mtime_ns}.pickle"
if not BAGS.exists():
    bpy.ops.wm.open_mainfile(filepath=str(HERE / 'work/shine/quiet.blend'))
    light(bpy.context.scene)
    seen = {}
    for f in range(61, 116):
        bpy.context.scene.frame_set(f)
        seen[f] = [list(r) for r in bpy.context.scene.objects[RIG].pose.bones['Satchel'].matrix]
    BAGS.write_bytes(pickle.dumps(seen))
BAGS = pickle.loads(BAGS.read_bytes())
HEADS = {f: HEADS[wrap(f)] for f in FR}


def turn_by(q, w):
    """Part of a turn, the short way round."""
    return Quaternion().slerp(-q if q.w < 0 else q, w)


def bump(u, pop):
    a, b, c, d = pop
    return ease((u - a) / (b - a)) * (1 - ease((u - c) / (d - c)))


def eyes(u, f, facing):
    """Blink, surprise and concern for this frame."""
    call = HEADS[f]
    mine = [b for b in BLINKS if not any(FACE[FR[0] + v]['Blink'] > .5 for v in range(max(0, b - 6), min(55, b + 7)))]      # not on top of the loop's own
    blink = max([FACE[f]['Blink'] * (1 - facing) + call['Blink'] * facing] + [max(0., 1 - abs(u - b) / 3) for b in mine])
    return dict(Blink=min(1., blink), Concerned=call['Concerned'] * facing,
                Surprise=max([FACE[f]['Surprise'] * (1 - facing) + call['Surprise'] * facing] + [bump(u, p) for p in POPS]))''')
swap("bpy.ops.wm.open_mainfile(filepath=str(W / f'{name}.blend'))", "bpy.ops.wm.open_mainfile(filepath=str(W / f\"{name.replace('attention', 'quiet')}.blend\"))")
swap("FR = range(61, 116)\n", "START = int(name[-3:]) + 1\nFR = range(START, START + 55)\nwrap = lambda f: (f - 1) % 298 + 1\n")
swap("f'read-{path.stem}", "f'readall-{path.stem}")
text = text.replace("QUIET[61]", "QUIET[FR[0]]")
swap("PAGE[str(f)]", "PAGE[str(wrap(f))]")
swap("key_blocks[f]\n        assert abs(block.frame - 10 * f)", "key_blocks[wrap(f)]\n        assert abs(block.frame - 10 * wrap(f))")
swap("base = {}\n", "base, FACE = {}, {}\n")
swap("DOCK = QUIET[FR[0]]", '''    FACE[f] = {k: float(P['Head'].get(k, 0)) for k in ('Blink', 'Surprise')}
DOCK = QUIET[FR[0]]''')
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
swap("ready.translation += Vector((-.05, .02, .13)) * hover", "ready.translation += Vector((-.05, .02, .13) if ENTER else (-.12, -.09, .07) if START == 61 else (-.05, 0, .13)) * hover      # with his head up the cuff needs more room from the scarf")
swap("ROOM = (.31, .09)", "ROOM = (.31, .09 if ENTER else .14) if name.endswith('060') else (.37, .15)")
swap("else (5, 11, 36, 44)", "else (0, 4, 35, 42)")
swap("print('SAVED', name)", '''f = FR[0] if ENTER else FR[-1]
s.frame_set(f)
for b in ('Neck', 'Head'):
    off = P[b].matrix.to_quaternion().rotation_difference(Matrix(HEADS[f][b]).to_quaternion()).angle
    print('JOIN', f, b, 'off by', round((P[b].matrix.translation - Matrix(HEADS[f][b]).translation).length, 4), round(degrees(min(off, 2 * pi - off)), 2), 'degrees',
          {k: round(P['Head'][k] - HEADS[f][k], 3) for k in ('Gaze X', 'Gaze Y', 'Surprise', 'Concerned', 'Blink')} if b == 'Head' else '')
print('SAVED', name)''')
swap("    P['Satchel'].matrix = bag @ b0['satchel']\n", "    P['Satchel'].matrix = bag @ (mix(b0['satchel'], Matrix(BAGS[61 + u]), sway) if sway else b0['satchel'])\n")
swap("        block.data.foreach_get('co', v)\n        v = v.reshape(-1, 3)\n        both", '''        block.data.foreach_get('co', v)
        if sway:
            v += (HOME[o.name][u] - v) * sway
        v = v.reshape(-1, 3)
        both''')
swap("hang = {}\n", '''hang, HOME = {}, {}
if START != 61:                  # where straps and buckle are in the accepted move, before anything is changed
    for n in ('Crossbody \u2022 front', 'Crossbody \u2022 rear', 'Buckle'):
        HOME[n] = []
        for u in range(55):
            block = s.objects[n].data.shape_keys.key_blocks[61 + u]
            assert abs(block.frame - 10 * (61 + u)) < .1
            v = np.empty(len(block.data) * 3)
            block.data.foreach_get('co', v)
            HOME[n].append(v)
''')
# Other start points than the accepted one (060): same move, two corrections. Both are nothing at 060.
swap("    P['Pelvis'].matrix = move @ b0['pelvis']\n", '''    # he sways differently in every part of the loop: while he leans in, his chest goes where it is in the accepted move, so the reaches match
    k = min(1., window(u, 'pot') + window(u, 'desk')) if START != 61 else 0.
    P['Pelvis'].matrix = move @ (mix(b0['torso'], Matrix(SWAY[61 + u]), k) @ b0['torso'].inverted() @ b0['pelvis'] if k else b0['pelvis'])
    sway = k                                         # satchel, straps and buckle go there with him
    if sway:
        block = s.objects['Buckle'].data.shape_keys.key_blocks[wrap(f)]
        v = np.empty(len(block.data) * 3)
        block.data.foreach_get('co', v)
        block.data.foreach_set('co', v + (HOME['Buckle'][u] - v) * sway)
''')
swap("        pen = q0['world ' + BRUSH].copy()\n", '''        pen = q0['world ' + BRUSH].copy()
    pen.translation += Vector((-.5, 0, .87)) * OVER[u]      # up and out to his right, away from the hood
''')
swap("    close = ease((onR - .8) / .2)", '''    if held and (any(TIP[u]) or any(PUSH[u])):
        c = pen @ Vector((0, 0, hold))
        turn_away = Vector(TIP[u])
        pen = Matrix.Translation(c + Vector(PUSH[u])) @ (Quaternion(turn_away.normalized(), turn_away.length) if turn_away.length > 1e-6 else Quaternion()).to_matrix().to_4x4() @ Matrix.Translation(-c) @ pen
        gripR, k = grip_arm(armR, rest, pen, hold)
    close = ease((onR - .8) / .2)''')
swap("    scroll.matrix_world, brush.matrix_world = sheet, pen\n", '''    scroll.matrix_world, brush.matrix_world = sheet, pen
    needs.append(through(sheet, pen) if held else 0.)
    tilt, push = off_hood(pen, hold) if held and air > .5 else (Vector(), Vector())
    tips.append(list(tilt))
    pushes.append(list(push))
''')
swap("hidden = light(s)\n", '''s.frame_set(FR[0])
bpy.context.view_layer.update()
from mathutils.bvhtree import BVHTree
REAL_HOOD = []
for n in ('Pine hood', 'Face wrap'):
    e = s.objects[n].evaluated_get(bpy.context.evaluated_depsgraph_get())
    e.data.calc_loop_triangles()
    m = (rig.matrix_world @ rig.pose.bones['Head'].matrix).inverted() @ e.matrix_world
    k = sum(len(a) for a, _ in REAL_HOOD)
    REAL_HOOD.append(([m @ v.co for v in e.data.vertices], [tuple(k + i for i in x.vertices) for x in e.data.loop_triangles]))
REAL_HOOD = BVHTree.FromPolygons([v for a, _ in REAL_HOOD for v in a], [x for _, b in REAL_HOOD for x in b], all_triangles=True)
inv = s.objects[SCROLL].matrix_world.inverted()
roll = np.array([inv @ s.objects['Upper | Rolled vellum'].matrix_world @ v.co for v in s.objects['Upper | Rolled vellum'].data.vertices])
ROLL_X, ROLL_AT = (roll[:, 0].min(), roll[:, 0].max()), (roll[:, 1:].max(0) + roll[:, 1:].min(0)) / 2
ROLL_R = float((roll[:, 1:].max(0) - roll[:, 1:].min(0)).max() / 2)
hidden = light(s)
''')
swap("bends, wrists = {d: []", '''OVERS = W / f'over-{name}.json'
learnt = json.loads(OVERS.read_text()) if OVERS.exists() and START != 61 else dict(over=[0.] * 55, tip=[[0.] * 3] * 55, push=[[0.] * 3] * 55)
OVER, TIP, PUSH = learnt['over'], learnt['tip'], learnt['push']
needs, tips, pushes = [], [], []


def off_hood(pen, hold):
    # what the brush, where it really ended up, still needs to stay off his head: a tilt about the hand, and a push of the hand
    c, h = HOOD
    head = P['Head'].matrix

    def near(point, room):
        d = head.inverted() @ point
        hit, normal, _, far = REAL_HOOD.find_nearest(d)
        way = (d - hit).normalized()
        if way.dot(d - c) < 0:          # inside the hood
            way, far = -way, -far
        return max(0., room - far), (head.to_3x3() @ way).normalized()

    at = pen @ Vector((0, 0, hold))
    tilt = Vector()
    for z in (1.94, 1.8, 1.6, 1.4, 1.2):
        need, way = near(pen @ Vector((0, 0, z)), .085)
        axis = (pen.to_quaternion() @ Vector((0, 0, 1))).cross(way)
        if need and axis.length > 1e-3 and need / (z - hold) > tilt.length:
            tilt = axis.normalized() * min(.35, need / (z - hold))
    need, way = near(at, .26)
    return tilt, way * min(.2, need)


print('ROLL at', ROLL_X, ROLL_AT, 'radius', ROLL_R)


def through(sheet, pen):
    # how far the brush must rise from the page to clear the top roll and the paper
    m, worst = sheet.inverted() @ pen, 0.
    for z in np.linspace(.0, 1.9, 77):
        x, y, h = m @ Vector((0, 0, z))
        r = .02 + .03 * min(1., z / .15) if z < .5 else .055
        if not ROLL_X[0] - r < x < ROLL_X[1] + r:
            continue
        far = ROLL_R + r + .012
        dy = y - ROLL_AT[0]
        if abs(dy) < far:
            worst = max(worst, (far * far - dy * dy) ** .5 - (h - ROLL_AT[1]))
        elif -.9 < dy < 0:
            worst = max(worst, r * .4 - h)
    return worst if worst < .8 else 0.      # deeper means it is already down beside the scroll


bends, wrists = {d: []''')
swap("if 'draft' in sys.argv:\n    raise SystemExit", '''print('HOOD tilt left', ' '.join(f'{degrees(Vector(x).length):.0f}' for x in tips), '| push left', ' '.join(f'{100 * Vector(x).length:.0f}' for x in pushes), '| tilted', ' '.join(f'{degrees(Vector(x).length):.0f}' for x in TIP))
print('THROUGH', ' '.join(f'{100 * x:.0f}' for x in needs), '| lifted', ' '.join(f'{100 * x:.0f}' for x in OVER))
if 'over' in sys.argv:              # add what is still missing, as a smooth swell; nothing at both ends, where the loops take over
    v = np.array(needs)
    wide = np.array([v[max(0, i - 2):i + 3].max() for i in range(55)])
    k = np.exp(-.5 * (np.arange(-5, 6) / 2.) ** 2)
    ends = [ease(min(i, 54 - i) / 5) for i in range(55)]
    soft = lambda x: np.convolve(np.pad(x, 5, mode='edge'), k / k.sum(), 'valid')
    more = lambda old, new: ((np.array(old) + np.stack([soft(c) for c in np.array(new).T], 1) * 1.3) * np.array(ends)[:, None]).tolist()
    OVERS.write_text(json.dumps(dict(over=((np.array(OVER) + soft(wide) * 1.05) * ends).tolist(), tip=more(TIP, tips), push=more(PUSH, pushes))))
if 'draft' in sys.argv:
    raise SystemExit''')
swap("(3, 7, 28, 38) if ENTER", "((3, 7, 28, 38) if START == 61 else (3, 7, 44, 53)) if ENTER")
exec(compile(text, str(path), 'exec'), {'__name__': 'attention_moves', '__file__': str(path)})
