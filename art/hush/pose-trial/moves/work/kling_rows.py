"""Consecutive drawings around Kling's pull, to see with my own eyes whether the fist goes up again."""
from pathlib import Path
import subprocess, numpy as np
from PIL import Image, ImageDraw
O=Path(__file__).resolve().parents[1]
raw=subprocess.run(['ffmpeg','-v','error','-i',str(O.parent/'kling/landed/take-2/C-day.mp4'),'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
a=np.frombuffer(raw,np.uint8).reshape(-1,448,588,3)
P=Image.new('RGB',(6*260,2*250))
for i,f in enumerate(range(20,44,2)):
    c=Image.fromarray(a[f]).crop((200,95,460,345)); ImageDraw.Draw(c).text((4,4),f'{f} {f/24:.2f}s',fill='black'); P.paste(c,(i%6*260,i//6*250))
P.save(O/'work/kling-rows.png')
