"""Reuse version 1's scripts, its unchanged Quiet and Attention scenes, their screens and rendered frames."""
from pathlib import Path
import shutil

OUT = Path(__file__).resolve().parent
OLD = OUT.parent / 'timing-01'
(OUT / 'work').mkdir(exist_ok=True)
for name in ('check.py', 'run_checks.py', 'screen_all.py', 'render.py', 'render_all.py', 'finish.py'):
    if not (OUT / name).exists():
        shutil.copy2(OLD / name, OUT / name)
for r in ('quiet', 'attention'):
    shutil.copy2(OLD / f'{r}-context.blend', OUT / f'{r}-context.blend')
    shutil.copytree(OLD / f'frames/{r}-layers', OUT / f'frames/{r}-layers', dirs_exist_ok=True)
p = OUT / 'finish.py'
s = p.read_text(encoding='utf8')
s = s.replace("'Blender before', other(f, 0)", "'Blender version 1', earlier(f)").replace("'Blender new timing, belt fixed'", "'Blender version 2'").replace('Quiet-to-Attention-lively.mp4', 'Quiet-to-Attention-v2.mp4')
s = s.replace("def new(f):\n    d = OUT / 'frames'", "def new(f, base=OUT):\n    d = base / 'frames'")
s = s.replace("def other(f, panel):", "def earlier(f):\n    return new(f, TRIAL / 'timing-01')\n\n\ndef other(f, panel):")
p.write_text(s, encoding='utf8')
print('ready')
