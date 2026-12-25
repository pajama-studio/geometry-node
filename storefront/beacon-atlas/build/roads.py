from groundcheck import *
a=json.loads((W/'map.json').read_text());t=Surface()
ll=a['roads']+a['links']+a['aprons']
for m in ll:
 if m.get('ocean'):continue
 ps=m['ps'];errors=[]
 for j,p in enumerate(ps):
  s=ps[max(0,j-1)];v=ps[min(j+1,len(ps)-1)];az=atan2(v[1]-s[1],v[0]-s[0])
  for z in (-.487,-.25,0,.25,.487):
   x,y,h=plus(p,xy(m['width']*z,az));g=h-t.height(x,y)
   if g<.018 or g>(.808 if m.get('stair') else .54):errors.append((g,j,z,x,y,h))
 if not errors:continue
 print(m['name'],str(m.get('stair')),len(errors),len(ps))
 for g,j,z,x,y,h in [min(errors),max(errors)]:
  print(j,z,*(round(u,3) for u in (g,x,y,h)),[(k['name'],round(q[2]-h,2)) for k in ll if k!=m for q in [min(k['ps'],key=lambda d:xylen(d,(x,y)))] if xylen(q,(x,y))<k['width']/2+1], [(l['id'],round(l['loc'][2]-h,2)) for l in a['lots'] if inside(x,y,l,.52)])
