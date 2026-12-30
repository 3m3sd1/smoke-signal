from PIL import Image, ImageChops
O='work/working/preview/'
a,b=(Image.open(O+n).convert('RGBA') for n in ('working-attention-060-115.png','call-116.png'))
print(a.size,b.size,ImageChops.difference(a,b).getbbox(),[round(sum(i*v for i,v in enumerate(h.histogram()))/a.size[0]/a.size[1],2) for h in ImageChops.difference(a,b).split()])
p=Image.new('RGB',(3*a.width,a.height),(190,205,200)); p.paste(a,(0,0),a); p.paste(b,(a.width,0),b); p.paste(ImageChops.difference(a,b).convert('RGB').point(lambda x:min(255,x*4)),(2*a.width,0)); p.thumbnail((1700,900)); p.save('work/working/att-join.png')
