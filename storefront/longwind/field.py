"""Folded, vein-bearing foliage, individually tapered stems and route markers."""
from fittings import *
P.update(Frost='81A98D',LightPine='648E69',Larch='9DA44C',Bleached='C1C765',Bog='647C46',Bole='865136',Tea='9C5B34',Lilac='AD7082',Petal='F6D2CE',Fresh='ADC650')
def blade(b,p,delta,width,col,normal=C,bow=.09,twist=0,band='Leaves',detail=None):
 k=b.lod if detail is None else detail
 length=norm(delta);u=unit(delta)
 if abs(dot(normal,u))>.985:normal=A if abs(u[0])<.8 else B
 v=unit(cross(normal,u));w=cross(u,v);v=mix(v,w,twist)if twist>=0 else mix(v,scale(w,-1),-twist);w=unit(cross(u,v));v=cross(w,u)
 # Tapered paper-thin blade with a rolled rib. Positive winding follows its top side.
 verts=[p];faces=[]
 steps=([(.245,.784),(.576,1.),(.837,.536)]if k==0 else[(.309,.94),(.746,.79)]if k==1 else[(.458,1.)])
 for i,(t,r) in enumerate(steps):
  q=plus(moved(p,delta,t),scale(w,4*bow*length*t*(1-t)))
  left=moved(q,v,-width*r);right=moved(q,v,width*r)
  ridge=moved(q,w,width*.268*r)
  a=len(verts);verts.extend([left,ridge,right])
  if not i:faces.extend([(0,a,a+1),(0,a+1,a+2)])
  else:faces.extend([(a-3,a,a+1,a-2),(a-2,a+1,a+2,a-1)])
 tip=len(verts);verts.append(plus(p,delta))
 faces.extend([(tip-3,tip,tip-2),(tip-2,tip,tip-1)])
 if k==3:
  # A two-triangle folded leaf still retains its original stem, tip and roll.
  # This preserves the fine outline without inflating or dropping whole boughs.
  verts=[verts[0],verts[1],verts[-1],verts[3]]
  faces=[(0,1,2),(0,2,3)]
 with b.at(layer=band):b.raw(verts,faces,col,True)
def floret(b,p,axis,r,petal='Milk',pollen='Gold',count=5):
 with b.at(p,axes=axes_z(axis)):
  for j in range(count):
   a=j*TAU/count
   with b.at(rot=a,layer='Leaves'):
    # Each rounded petal is a gently cupped fan, sharing a centre with the disc.
    points=[(.125,0,-.058),(.48,-.283,.017),(.83,-.278,.104),(1,-.109,.172),(.99,.146,.17),(.843,.286,.104),(.502,.257,.024)]
    if not b.med:points=points[0:6:2]+points[5:6]
    centre=(.604,0,-.02)
    b.raw([scale(centre,r)]+[scale(k,r) for k in points],[(0,1+i,1+(i+1)%len(points))for i in range(len(points))],petal,True)
  b.cyl((0,0,.041*r),.294*r,.225*r,pollen,8,r2=.216*r,b=.004)
def patch(b,p,h,number=8,colour=('Moss','Fern','Stem','LeafLight'),radius=.077):
 with b.at(p):
  for i in range(number):
   a=i*2.399963+.41;sz=.829+.171*sin(i*14.97)
   if not b.med and i%3==2:continue
   blade(b,moved(Z,ray(a),radius*(i%4)/3),plus(scale(ray(a),h*(.31+.54*(1-sz))),scale(C,h*sz)),h*(.087 if b.med else .112),colour[i%len(colour)],bow=.164,twist=.094*(i%5-2))
def cone(b,p,r=.088,h=.22,angle=0):
 with b.at(p,rot=angle):
  b.turned([(0,r*.34),(.14*h,.77*r),(.396*h,.84*r),(.754*h,.58*r),(.93*h,.35*r),(h,r*.065)],'Bark',9)
  keep=b.med or b.n==18
  for j in range(5 if keep else 3):
   count=(6 if keep else 4)
   for i in range(count):
    a=TAU*i/count+j*1.89
    with b.at(rot=a):
     t=(j+.371)/(5 if keep else 3);step=sin(.687+2.265*t)
     blade(b,(r*step*.562,0,h*(t-.061)),(r*step*.676,0,h*.313),r*(.395 if b.med else .414 if keep else .51),('Cedar','Wood','Teak')[(i+j)%3],normal=A,bow=.117)
def tree(b):
 """Two new local silhouettes. All level choices sit on the same branch map."""
 fir=b.n==2;h=5.14 if fir else 4.68
 top=(-.163 if fir else 1.059,.069 if fir else -.127,h)
 def point(t):
  return (top[0]*t*t+.067*sin(t*4.572),top[1]*t-.0567*sin(t*5.241),h*t)
 sections=[(0,.273),(.21,.219),(.53,.155),(.785,.084),(.956,.041),(1,.012)]
 if not fir:sections=[(t,r*.674)for t,r in sections]
 def rad(t):
  for (t0,r0),(t1,r1)in zip(sections,sections[1:]):
   if t<=t1:return lerp(r0,r1,(t-t0)/(t1-t0))
  return .009
 def bole(t):
  return tuple(mix(point(i),point(j),(t-i)/(j-i))for (i,r),(j,s)in zip(sections,sections[1:])if i<=t<=j)[0]
 ns=(13,10,8)[b.lod]
 bark=['Bark','Bole','Teak','Mocha','Cocoa','Bark']
 b.loft([[plus(bole(t),v)for v in ring(r,0,ns,.052*t)]for t,r in sections],[[bark[i%len(bark)]for i in range(ns)]for q in sections[1:]],True)
 for j in range(6):
  a=j*2.39+.14;u=ray(a);v=across(a);base=scale(u,rad(0)+.181+.021*sin(j*6.79))
  b.loft([[plus(anchor,plus(scale(u,t*e),scale(v,k*f)))for t,k in ring2(6)]for anchor,e,f in [(base,.129,.083),(mix(base,bole(.069),.499),.134,.086),(moved(bole(.136),u,rad(.136)*.88),.041,.022)]],'Bole')
 if b.med:
  for i in range(29 if b.close else 11):
   a=i*2.399;s=(.141+i*.228)%1
   if .066<s<.351 and sin(a)<-.616:continue
   v=ray(a);p=moved(bole(s),v,rad(s)*.981)
   b.bar(p,moved(bole(min(.99,s+.045)),v,rad(s)*1.002),.014,'Tea'if i%3 else 'Mocha',5,.004)
 count=0;spikes=0
 for j in range(9):
  count_j=6 if j<5 else 5 if j<7 else 4
  for k in range(count_j):
   idx=j*count_j+k;g=random.Random(stable((b.n,j,k,'map')))
   t=(.351 if fir else .287)+(.069 if fir else .077)*j+g.uniform(-.024,.021)
   q=TAU*(k+.08+g.uniform(-.088,.083))/count_j+j*1.946
   p=bole(t)
   extent=((1.427 if fir else 1.208)*(1-.088*j))*g.uniform(.816,1.036)
   reach=plus(scale(ray(q),extent),(.031 if fir else extent*.361,0,extent*(-.038 if fir else .131)+.073*j/8))
   branch=[p,plus(moved(p,reach,.403),(0,0,.089)),plus(moved(p,reach,.746),(0,0,-extent*.064)),plus(p,reach)]
   b.rope(branch,(.043 if fir else .031)*(1.-.057*j),'Bark',6 if b.med else 4,taper=.0098)
   count+=1
   def on(t):
    # interpolate the actual segment, including the final elbow
    ix=0 if t<.403 else 1 if t<.746 else 2
    a,d=[0,.403,.746,1][ix:ix+2]
    return mix(branch[ix],branch[ix+1],(t-a)/(d-a))
   for sidx in range(9):
    side=-1 if sidx%2==0 else 1
    start=on((.114+.089*sidx)if sidx<8 else .85)
    a=q+(.06 if sidx==8 else side*(1.132-.045*sidx))+g.uniform(-.174,.164)
    length=(.584 if fir else .509)*(.87+.152*cos(sidx*1.411))*(1.-.047*j)*g.uniform(.879,1.134)
    tilt=(g.uniform(-.295,.228)if fir else g.uniform(-.184,.391))+(.121 if sidx%3 else -.212)+.021*j
    direction=plus(ray(a),(.021 if fir else .255,0,tilt));delta=scale(direction,length)
    tip=plus(start,delta)
    shade=['Juniper','Fir','Needle','LightPine','Spruce','InkLeaf'] if fir else ['Fern','Larch','Moss','Bog','Fresh','Olive']
    tint=(j+2*k+3*sidx)%len(shade)
    if b.med:b.bar(start,tip,.017*length+.004,'Bark',5,.0034)
    else:b.bar(start,tip,.0128,'Bark',3,.0071)
    for shoot in range(11 if fir else 10):
     seed=random.Random(stable((b.n,j,k,sidx,shoot)))
     if b.lod==1 and shoot in(2,5,8):continue
     if b.lod==2 and shoot in(2,5,8):continue
     f=.094+.082*shoot;root=moved(start,delta,f)
     angle=a+(-1 if shoot%2 else 1)*(.603+seed.random()*.764)
     dir=plus(ray(angle),(.017 if fir else .352,0,.127+tilt+seed.uniform(-.44,.498)+(0 if fir else .135)))
     sz=length*(.719-.261*f)*seed.uniform(.788,1.322)
     mat=shade[tint] if shoot%3 else shade[(tint+2)%len(shade)]
     blade(b,root,scale(dir,sz),sz*(.151,.182,.187)[b.lod],mat,bow=.081,twist=seed.uniform(-.366,.246),band='Needles',detail=b.lod+1)
     spikes+=1
    blade(b,mix(start,tip,.726),scale(direction,length*.529),length*(.102,.129,.133)[b.lod],shade[(tint+3)%len(shade)],bow=.056,band='Needles',detail=b.lod+1)
    spikes+=1
 for j in range(16):
  a=j*2.3999;p=bole(.936+.058*j/16)
  blade(b,p,plus(scale(ray(a),.176-.005*j),(.023 if fir else .148,0,.187+.103*(j%3))),.068,'LightPine' if fir else 'Larch',bow=.077,band='Needles')
  spikes+=1
 b.info.update(branches=count,needles=spikes,grounded=True)
 if fir:
  # Shaved sapwood, paired cuts, channel, and an amber-filled bail bucket.
  with b.at((.053,-.249,.759),tilt=-.048):
   taper(b,Z,[(0,.124,.025,0,0),(.091,.245,.043,0,.002),(.592,.263,.056,.014,.005),(.705,.135,.045,.022,.006)],'Inner',.014)
   for i in range(5):
    for s in SIDES:
     b.timber((s*.008,-.025,.108+i*.096),(s*.114,-.025,.187+i*.096),.014,.019,'Gum')
   b.rope([(0,-.031,.077),(.013,-.031,.354),(.011,-.032,.563)],.011,'Honey',5)
  with b.at((.054,-.333,.815),tilt=.221):
   b.box(Z,(.107,.237,.027),'Steel',.006)
   for t in SIDES:b.box((t*.055,0,.018),(.013,.229,.043),'Zinc',.004)
  b.rope([(.049,-.202,.736),(.049,-.309,.694),(.049,-.416,.687),(.049,-.432,.722)],.019,'Iron',7)
  bucket(b,(.049,-.416,.256),.166,.289,'Tin','Gum')
  if b.close:orb(b,(.054,-.445,.764),.014,'Gold',7,1.62)
