from PIL import Image
o=Image.new('RGB',(1500,1200),(200,205,215))
for j,k in enumerate(('142_0','142_1','1_0','1_1')):
  for i,y in enumerate((0,60,120,180,-60)):
    m=Image.open(f'work/quiet-loop/collar/{k}_{y}.png'); o.paste(m,(i*300,j*300),m)
o.save('work/quiet-loop/collar.png')
