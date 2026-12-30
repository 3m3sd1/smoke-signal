from PIL import Image
from ground import outlined
J=[('quiet-working-2',72),('quiet-working-2',85),('quiet-working-2',96),('working-2',254),('working-quiet-2',74),('working-quiet-2',86)]
p=Image.new('RGB',(3*784,2*896),(170,190,180))
for i,(n,f) in enumerate(J):
    D=f'frames-shine/{n}-layers'; x=outlined(Image.open(f'{D}/art/{f:03d}.png').convert('RGBA'),Image.open(f'{D}/ink/{f:03d}.png').convert('RGBA')); p.paste(x,(i%3*784,i//3*896),x)
p.save('work/working/pv.png')
