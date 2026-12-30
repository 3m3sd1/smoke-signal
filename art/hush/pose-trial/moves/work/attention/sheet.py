from PIL import Image,ImageDraw
import sys
def pic(n,f,new):
    m=Image.new('RGBA',(784,896),(200,205,215,255)); d=f'frames-attention/{n}-layers'
    for p in(f'{d}/art/{f:03d}.png',f'frames-attention-ink/{n}/{f:03d}.png' if new else f'{d}/ink/{f:03d}.png'): m.alpha_composite(Image.open(p).convert('RGBA'))
    return m.convert('RGB')
J=[('attention',f) for f in(8,17,47,108,128,150,167,190,234,239,247,257,262)]+[('bridge',f) for f in(124,126,127,129,138,145,150,158)]
o=Image.new('RGB',(7*250,6*138)); d=ImageDraw.Draw(o)
for i,(n,f) in enumerate(J):
    for k in(0,1): o.paste(pic(n,f,k).crop((405,345,530,413)).resize((248,136),3),(i%7*250,(i//7*2+k)*138))
    d.text((i%7*250+3,i//7*276+2),f'{n[0]}{f}',fill='red')
o.save('work/attention/marks2.png')
t=Image.new('RGB',(6*290,2*200)); 
for i,f in enumerate((129,130,131,144,145,146)):
    for k in(0,1): t.paste(pic('bridge',f,k).crop((140,370,284,470)).resize((288,200),3),(i*290,k*200))
t.save('work/attention/tails.png')
