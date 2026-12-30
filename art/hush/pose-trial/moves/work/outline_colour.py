"""Outline colour options on one Quiet and one Landed frame. Stills only."""
import sys; sys.path.insert(0,'.')
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
from ground import shadow,BRUSH
BG=Path('../../sleep-transition/background'); back=Image.alpha_composite(Image.open(BG/'day.png').convert('RGBA'),Image.open(BG/'branch.png').convert('RGBA'))
font=ImageFont.truetype('C:/Windows/Fonts/segoeui.ttf',20)
FR=(('frames-quiet-2/quiet-layers/art/001.png','frames-quiet-2-ink/001.png'),('frames-11-ink/landed-layers/art/170.png','frames-11-ink/landed-layers/ink/170.png'))
i=np.asarray(Image.open(FR[0][1]).convert('RGBA')); print('ink colour',np.median(i[i[...,3]>250][:,:3],0),i[i[...,3]>250][:,:3].std(0).round(1))
def pic(k,c,inner):
    art,ink=(Image.open(p).convert('RGBA') for p in FR[k]); a=np.asarray(ink).copy()
    if inner: a[...,:3]=c
    fig=Image.new('RGBA',art.size); fig.alpha_composite(art); fig.alpha_composite(Image.fromarray(a))
    e=np.zeros((896,784,4),np.uint8); e[...,:3]=c; e[...,3]=nd.grey_dilation(np.asarray(fig)[...,3],footprint=BRUSH); e=Image.fromarray(e); e.alpha_composite(fig)
    b=back.copy(); b.alpha_composite(shadow(.375 if k else 0.)); b.alpha_composite(e,(196,0)); return b.convert('RGB').resize((588,448),Image.Resampling.BOX)
O=(('Now',(22,48,33),True),('A: slightly softer',(34,62,46),True),('B: soft green',(46,80,60),True),('C: warm brown',(62,52,40),True))
W=440; s=Image.new('RGB',(W*4,36+448+300),(22,26,33)); d=ImageDraw.Draw(s)
for n,(t,c,inner) in enumerate(O):
    q=pic(0,c,inner); s.paste(q.crop((74,0,74+W-4,448)),(n*W,36)); d.text((n*W+W//2,18),t,fill='white',font=font,anchor='mm')
    s.paste(pic(1,c,inner).crop((170,10,390,160)).resize((W-4,298),3),(n*W,486))
s.save('Outline-colours.png')
