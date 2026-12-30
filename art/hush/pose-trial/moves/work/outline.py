"""Outline choice, and the ground shadow on the ground, in the air."""
import sys; sys.path.insert(0,'.')
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy import ndimage as nd
from ground import shadow,LANDED_RISE
BG=Path('../../sleep-transition/background'); back=Image.alpha_composite(Image.open(BG/'day.png').convert('RGBA'),Image.open(BG/'branch.png').convert('RGBA')); font=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',20)
disk=np.array([[0,0,1,0,0],[1]*5,[1]*5,[1]*5,[0,0,1,0,0]],bool)
def pic(art,ink,rise=0,thick=False):
    fig=Image.new('RGBA',(784,896)); fig.alpha_composite(Image.open(art).convert('RGBA')); fig.alpha_composite(Image.open(ink).convert('RGBA'))
    b=back.copy(); b.alpha_composite(shadow(rise))
    if thick:
        e=nd.grey_dilation(np.asarray(fig)[...,3],footprint=disk); l=np.zeros((896,784,4),np.uint8); l[...,:3]=(22,48,33); l[...,3]=e; b.alpha_composite(Image.fromarray(l),(196,0))
    b.alpha_composite(fig,(196,0)); return b.convert('RGB').resize((588,448),Image.Resampling.BOX)
q=('frames-quiet-2/quiet-layers/art/001.png','frames-quiet-2-ink/001.png')
o=Image.new('RGB',(1180,484),(22,26,33)); d=ImageDraw.Draw(o)
for i,(t,k) in enumerate((('Now',False),('With the old, thicker outline',True))): o.paste(pic(*q,thick=k),(i*592,36)); d.text((294+i*592,18),t,fill='white',font=font,anchor='mm')
o.save('Quiet-outline-choice.png')
L='frames-11-ink/landed-layers/%s/%03d.png'; s=Image.new('RGB',(588*3,448))
for i,f in enumerate((165,170,176)): s.paste(pic(L%('art',f),L%('ink',f),LANDED_RISE.get(f,0)),(i*588,0))
s.crop((0,200,1764,448)).save('work/quiet-loop/air.png')
