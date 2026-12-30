"""Close-ups of marks that last 13 frames or fewer, on the finished colours, ringed in magenta."""
from pathlib import Path
import json
from PIL import Image, ImageDraw
W=Path(__file__).parent; L=W.parent/'frames-quiet/quiet-layers'
T=[t for t in json.load(open(W/'ink-marks-quiet.json')) if len(t)<=13]
P=Image.new('RGB',(10*190,-(-len(T)//10)*190))
for i,t in enumerate(T):
    f,x,y,n,w,h=t[len(t)//2]
    im=Image.new('RGBA',(784,896),(200,205,215,255))
    for k in('art','ink'): im.alpha_composite(Image.open(L/k/f'{f:03d}.png').convert('RGBA'))
    c=im.convert('RGB').crop((x-40,y-40,x+40,y+40)).resize((186,186),Image.Resampling.LANCZOS); d=ImageDraw.Draw(c)
    r=max(w,h)*1.2+9; d.ellipse((93-r,93-r,93+r,93+r),outline=(255,0,255)); d.text((4,2),f'{f} x{len(t)}',fill='white',stroke_width=2,stroke_fill='black')
    P.paste(c,(i%10*190,i//10*190))
P.save(W/'ink-view-quiet.png'); print(len(T),P.size)
