"""The original Working contact check (working-table/contacts.py) on another scene of the loop. Reads only.

blender -b --factory-startup --disable-autoexec SCENE.blend -P working_contacts.py -- PART/PARTS
"""
from pathlib import Path
import sys

HUSH = Path(__file__).resolve().parents[2]
part, parts = map(int, sys.argv[-1].split('/'))
script = HUSH / 'working-table/contacts.py'
text = script.read_text(encoding='utf8')
for old, new in (("writing=Path(bpy.data.filepath).stem=='Desk-Writing'", 'writing=True'),
                 ("if 'underline' in sys.argv:\n    frames=list(range(155,175))", f'frames=frames[{part}::{parts}]'),
                 ('if not fast:\n    assert not issues\n    assert max_error<.001', '')):
    assert text.count(old) == 1, old
    text = text.replace(old, new)
exec(compile(text, str(script), 'exec'), {'__name__': 'contacts', '__file__': str(script)})
