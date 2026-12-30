"""Key poses: Kling above, ours below, same scale."""
from pathlib import Path
import subprocess, numpy as np
from PIL import Image, ImageDraw
O=Path(__file__).resolve().parents[1]
def fr(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',str(p),'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,448,588,3)
k,b=fr(O.parent/'kling/landed/take-2/C-day.mp4'),fr(O/'Landed-rough-7.mp4')
P=Image.new('RGB',(6*300,2*330))
for i,(x,y) in enumerate(((18,21),(22,31),(24,34),(28,40),(34,53),(46,64))):
    for r,(a,f) in enumerate(((k,x),(b,y))):
        c=Image.fromarray(a[f]).crop((180,0,480,330)); d=ImageDraw.Draw(c); d.text((4,4),('Kling ' if r==0 else 'ours ')+str(f),fill='black')
        for g in range(50,330,50): d.line((0,g,300,g),fill=(255,0,255) if g==150 else (170,170,190))
        P.paste(c,(i*300,r*330))
P.save(O/'work/keys.png')
