"""Check the closed shape at frame 72 and the resting fault at frame 0.
Detached components at 36 are deliberate and kept as detachable groups.
"""
from anatomy import *
def report(ids):
 d,st,fun=coords(9);v=paths(9)[0]/'Verification';book=[]
 for j in ids:
  for l in[0,1]:
   b=fun(j,st[j-1][2],l)
   g=json.loads((v/'Geometry'/f'{j:03}--{l}.json').read_text())
   for t in [0.,.25,.5]:
    rec=next((s for s in g['samples']if s['t']==t),None)
    if rec is None:raise RuntimeError('Run anatomy.py 9 with 0,25,50,68,87')
    verts=transform(b,t)
    z=min(p[:,2].min()for p in verts.values())
    parts={name:[np.round(p.min(axis=0),5).tolist(),np.round(p.max(axis=0),5).tolist()]for name,p in verts.items()}
    count=1+sum(rec['separate'].values());bad=count>1 if t!=.25 else count!=len(b.loose)+1
    if t==.25:
     rr=run(b,verts,key='states'+str(os.getpid()))
     def owner(k):
      while k not in b.loose and k!=b.root:k=b.nodes[k]['par']
      return k
     memberships=[{owner(rr['solids'][i]['layer'])for i in g}for g in rr['components']]
     assert set.union(*memberships)==set(b.loose+[b.root])
     if any(len(g)>1 for g in memberships):bad=True;print(j,l,memberships,flush=True)
    unsafe=bad or bool(rec['zeroArea']or rec['selfContacts']or rec['openOrReversed'])or z<-.0001 or z>.0005
    if unsafe:print(j,l,t,round(z,5),count,rec['separate'],rec['selfContacts'],flush=True)
    book.append(dict(id=j,level=l,pose=t,loose=b.faults,anchors=b.loose,components=count,extents=parts,floor=z,review=bool(unsafe)))
 if len(ids)==100:
  dump(v/'Resting.json',book)
  assert not any(r['review']for r in book)
  print('Checked',len(book),'pose and level combinations,',sum(len(r['anchors']) for r in book if r['pose']==.25 and r['level']==0),'detachable groups.')
if __name__=='__main__':report(parse(sys.argv[1]) if len(sys.argv)>1 else range(1,101))

