"""Before (top) and after (bottom) of the clearest removals."""
from pathlib import Path
from PIL import Image, ImageDraw
W=Path(__file__).parent; O=W.parent
S=[(134,582,526),(136,521,454),(138,581,436),(141,432,380),(150,396,560),(150,372,423),(158,350,449),(171,454,356),(173,596,479),(182,330,432)]
P=Image.new('RGB',(1500,300))
for i,(f,x,y) in enumerate(S):
    for r,n in enumerate(('frames-6','frames-6-ink')):
        im=Image.new('RGBA',(784,896),(200,205,215,255))
        for k in('art','ink'): im.alpha_composite(Image.open(O/n/'landed-layers'/k/f'{f:03d}.png').convert('RGBA'))
        c=im.convert('RGB').crop((x-35,y-35,x+35,y+35)).resize((146,146),Image.Resampling.LANCZOS); ImageDraw.Draw(c).text((3,2),str(f),fill='white',stroke_width=2,stroke_fill='black'); P.paste(c,(i*150,r*150))
P.save(W/'ink-ba.png')
