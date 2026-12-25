from city import *
from scipy.spatial import ConvexHull
from PIL import Image, ImageDraw, ImageFont
from collections import Counter
font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',13)
lib=models();im=Image.new('RGB',(1410,930),'#fffef8');d=ImageDraw.Draw(im)
def uv(x,y):return (round(705+x*21),round(465-21*y))
d.ellipse([uv(-RX,RY),uv(RX,-RY)],fill='#f6dbb1')
d.ellipse([uv(-RX+2.28,RY-2.28),uv(RX-2.28,-RY+2.28)],fill='#ede6d2')
for i in range(-33,34):
 m='#d1c7ae' if i%5 else '#998f7a'
 d.line([uv(i,22),uv(i,-22)],fill=m)
 d.line([uv(-33,i),uv(33,i)],fill=m)
 if i%5==0:
  d.text(uv(i,21.4),str(i),'#271824',font=font,anchor='mm')
  d.text(uv(-32,i),str(i),'#271824',font=font,anchor='mm')
for j,o in enumerate(layout()):
 n=o['mesh'];p=o['at']
 if n in [11,12,13,2,3,4,5,6,18] or p[2]<DECK-.41:continue
 b=lib[n];vs=[uv(*plus(p,qvec(o['q'],v))[:2]) for obj in b.layers.values() for v in obj.v]
 hull=ConvexHull(vs).vertices
 clr=['#E6C193','#a9bbae','#edb66a','#cb8367','#efab91','#e9cf8e','#cabecb','#74b5b4','#c2aa9b','#9bb673'][int((n-1)//10)]
 d.polygon([vs[k] for k in hull],fill=clr,outline='#3e5149')
 c=tuple(int(sum(v[t] for v in vs)/len(vs)) for t in range(2))
 d.text(c,str(n),'#271824',font=font,anchor='mm')
im.save(W/'preview'/'map.png')
