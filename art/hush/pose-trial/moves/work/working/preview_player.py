"""Looping player for the plain preview of the moves in and out of Working. Run from moves/."""
import base64
import re
from pathlib import Path
t = Path('Working-player.html').read_text(encoding='utf8')
clip = base64.b64encode(Path('Quiet-Working-Quiet-preview.mp4').read_bytes()).decode()
a, b = t.index('const clips=['), t.index("const $=")
t = t[:a] + f'const clips=["data:video/mp4;base64,{clip}"];\n' + t[b:]
t = t.replace('<title>Working player</title>', '<title>Quiet, Working, Quiet: preview player</title>')
# preview.py: 15 frames of Quiet, 55 in, 243 writing, 55 out, 15 of Quiet, at 30 fps
t = re.sub(r'<select id="part".*?</select>', '<select id="part" aria-label="Part to play"><option value="0,99">Whole clip</option><option value="0.4,2.5">Picking up the brush</option>'
           '<option value="10.3,12.4">Putting it back</option><option value="2.3,10.4">Writing</option></select>', t, flags=re.S)
t = re.sub(r'<select id="clip".*?</select>', '<select id="clip" aria-label="Clip" hidden><option value="0">Preview</option></select>', t, flags=re.S)
Path('Quiet-Working-Quiet-preview-player.html').write_text(t, encoding='utf8', newline='\n')
print('player written', len(t))
