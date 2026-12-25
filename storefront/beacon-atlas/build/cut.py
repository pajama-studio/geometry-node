from pathlib import Path
p=Path('plan.py');s=p.read_text();s='\n'.join(l for l in s.splitlines() if 'Wood Lane' not in l and 'Moor Passage' not in l)+'\n'
s=s.replace("  steps.append(dict(name=name,width=width,ps=obj.intervals(.71),stair=abs(A[2]-B[2])>3 and not pier,ocean=pier))", """  ps=obj.intervals(.681)
  if not pier:
   # Leave an entry landing where the link reaches the edge of each road.
   for n in range(len(ps)):
    x1,y1,z1=ps[n];ps[n]=(x1,y1,lerp(A[2],B[2],max(0,min(1,(obj.length*n/(len(ps)-1)-2.172)/(obj.length-4.344)))))
  steps.append(dict(name=name,width=width,ps=ps,stair=abs(A[2]-B[2])>4.8 and not pier,ocean=pier))""")
p.write_text(s)
p=Path('terrain.py');s=p.read_text()
s=s.replace('  cuts.append(dict(name=',"""  road=(a['roads']+a['links'])[site['index']]
  stop=road['width']*.5-.104
  end=tuple(lerp(cc,ee,stop/xylen((u,v),p)) for cc,ee in zip((u,v,q),p))
  cuts.append(dict(name=""").replace('Route([p,(u,v,q)],False)','Route([p,end],False)')
s=s.replace('  w=site[\'w\'];d=site[\'d\'];pos','  w=site[\'w\'];d=site[\'d\'];pos')
s=s.replace("   for k in (-r,0,r):","   for k in (-r-.079,-r*.5,0,r*.5,r+.079):")
s=s.replace(' shore=np.array(boundary)', ' shore=np.array(boundary)')
s=s.replace(' anchors=np.array(hard);hardtree=',""" def excluded(pts):
  mask=np.zeros(len(pts),dtype=bool)
  for lot in a['lots']:
   if lot['ocean']:continue
   x,y,z=lot['loc'];rot=lot['rot'];v=pts[:,0]-x;t=pts[:,1]-y
   mask|=(np.abs(v*cos(rot)+t*sin(rot))<lot['w']/2+.514)&(np.abs(t*cos(rot)-v*sin(rot))<lot['d']/2+.514)
  return mask
 shore=shore[~excluded(shore)]
 anchors=np.array(hard);hardtree=""")
s=s.replace('good=(rd>1.042)&(sd>.93)','good=(rd>1.202)&(sd>.93)&(~excluded(bg))')
s=s.replace("cloud=np.vstack([np.array(cutpts),anchors,shore3,bg,corners])","cloud=np.vstack([np.array(cutpts),anchors,shore3,bg,corners])")
p.write_text(s)
