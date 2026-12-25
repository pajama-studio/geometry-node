def mounting_plate(h,cy,zlo,zhi,w,d,r,e,mat):
 # Four closed bores align with the full-thickness drill lands in the plank.
 e=min(e,(zhi-zlo)*.42);lut={};verts=[];faces=[];soft=[]
 def v(x,y,z):
  key=round(x,6),round(y,6),round(z,6)
  if key not in lut:lut[key]=len(verts);verts.append((x,y+cy,z))
  return lut[key]
 def f(q,s):
  faces.append(tuple(q));soft.append(s)
 for a,b in ((1,1),(-1,1),(-1,-1),(1,-1)):
  def section(t,z):
   x=w*.5-t;y=d*.5-t;rad=r-t
   arc=[(x-rad+rad*cos(i*pi/8),y-rad+rad*sin(i*pi/8)) for i in range(5)]
   points=[(0,0),(x,0),(x,17),(x,25)]+arc+[(16,y),(8,y),(0,y),(0,25),(0,17)]
   return [v(a*i,b*j,z) for i,j in points]
  rows=[section(t,z) for t,z in ((e,zlo),(0,zlo+e),(0,zhi-e),(e,zhi))]
  def hole(z):
   ring=[]
   for k in rows[0]:
    xx,yy,_=verts[k]
    u=atan2(yy-cy-b*HALF,xx-a*BOLT)
    ring.append(v(a*BOLT+3.18*cos(u),b*HALF+3.18*sin(u),z))
   return ring
  bores=[hole(zhi),hole(zlo)]
  for layer,(low,high) in enumerate(zip(rows+bores,rows[1:]+bores+rows[:1])):
   for j in range(1,11) if layer<3 else range(14):
    k=(j+1)%14
    q=(low[j],low[k],high[k],high[j])
    f(q if a*b==1 else q[::-1],layer in (0,1,2,4))
 h.raw(verts,faces,mat,soft)

