from PIL import Image,ImageDraw
import sys
for n in ('quiet-working-060','working-quiet-060'):
    F=(61,65,68,71,74,77,80,83,86,89,92,96,100,105,110,115); p=Image.new('RGB',(8*235,2*268),(190,205,200)); d=ImageDraw.Draw(p)
    for i,f in enumerate(F):
        im=Image.open(f'work/working/r-{n}-{f:03d}.png').resize((235,268)); p.paste(im,(i%8*235,i//8*268),im); d.text((i%8*235+4,i//8*268+3),str(f-61),fill=(160,0,0))
    p.save(f'work/working/strip-{n}.png')
