from PIL import Image
I=[Image.open(f'work/working/z{k}-{f:03d}.png').convert('RGBA') for k,F in (('O',(64,66,69,81)),('B',(63,64,65,66))) for f in F]
p=Image.new('RGB',(4*480,2*560),(190,205,200))
for i,x in enumerate(I): x.thumbnail((480,560)); p.paste(x,(i%4*480,i//4*560),x)
p.save('work/working/att-zoom.png')
