"""Looping player for the plain preview of the moves between Working and Attention. Run from moves/."""
import base64
import re
from pathlib import Path
t = Path('Working-player.html').read_text(encoding='utf8')
clip = base64.b64encode(Path('Working-Attention-Working-preview.mp4').read_bytes()).decode()
a, b = t.index('const clips=['), t.index("const $=")
t = t[:a] + f'const clips=["data:video/mp4;base64,{clip}"];\n' + t[b:]
t = t.replace('<title>Working player</title>', '<title>Working, Attention, Working: preview player</title>')
# att_preview.py: 45 frames of Working, 55 out, 243 calling, 55 back, 45 of Working, at 30 fps
t = re.sub(r'<select id="part".*?</select>', '<select id="part" aria-label="Part to play"><option value="0,99">Whole clip</option><option value="1.3,3.7">Stopping to call you</option>'
           '<option value="11.2,13.5">Going back to work</option><option value="3.3,11.4">Calling</option></select>', t, flags=re.S)
t = re.sub(r'<select id="clip".*?</select>', '<select id="clip" aria-label="Clip" hidden><option value="0">Preview</option></select>', t, flags=re.S)
Path('Working-Attention-Working-preview-player.html').write_text(t, encoding='utf8', newline='\n')
print('player written', len(t))
