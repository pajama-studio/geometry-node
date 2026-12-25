"""Check all like-for-like equipment choices in common hand space, plus
head and clothing matches. Combinations are assessed in the unkeyed pose."""
import os,sys,math,time,hashlib,collections,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from production import *
from hands import zone
from mathutils.bvhtree import BVHTree
from motion_test import sha
from itertools import product
from types import SimpleNamespace
def tree(mesh,transform):
    pts=[transform@v.co for v in mesh.vertices]
    tri=[tuple(t.vertices)for t in mesh.loop_triangles]
    return BVHTree.FromPolygons(pts,tri,all_triangles=True)
def inverse(raw):return Matrix([raw[i:i+4]for i in range(0,16,4)]).inverted()
def model(root):
    n=root['tw_number'];p=entries[n-1]
    head=inverse(root['tw_head_matrix'])
    socket=inverse(root['tw_socket_matrix'])
    m={o['tw_layer']:o.data for o in root.children}
    base={k:tree(m[k],Matrix.Identity(4)) for k in ['Coat','Neck','Sleeves','Trousers','Left hand','Right hand','Equipment']}
    h={k:tree(m[k],head) for k in ['Face','Hair and hat']}
    fits={k:tree(me,socket) for k,me in m.items()}
    turned=tree(m['Equipment'],Matrix.Rotation(math.pi,4,'Z')@socket) if n in (54,72) else None
    fingers={lab:[zone(me,t.polygon_index)for t in me.loop_triangles]for lab,me in m.items() if lab.endswith(' hand')}
    return SimpleNamespace(n=n,p=p,h=h,base=base,fits=fits,zones=fingers,turned=turned)
def grips(all_options):
    tally=collections.Counter()
    allowed={};issues=[]
    ids=[p for p in all_options]
    for a in ids:
        hands=['Left hand','Right hand'] if a.p.hand==0 else ['Left hand']if a.p.hand==1 else ['Right hand']
        allowed[a.n]=[]
        for b in ids:
            if a.p.fit!=b.p.fit:continue
            tally[a.p.fit]+=1
            v=b.turned if b.turned and a.p.hand!=b.p.hand else b.fits['Equipment']
            fail=[];zones={}
            for key,x in a.fits.items():
                if key=='Equipment':continue
                if key in hands:
                    hits=x.overlap(v)
                    seen={a.zones[key][i] for i,j in hits}
                    zones[key]=sorted(seen)
                    if len(seen)<2:fail.append('grip '+key)
                elif x.overlap(v):fail.append(key)
            if fail:
                issues.append((a.n,b.n,fail,zones))
            else:allowed[a.n].append(b.n)
    assert sum(tally.values())==2658
    return dict(breakdown=dict(tally),inspected=sum(tally.values()),unavailable=issues,allowed=allowed)
def hats(people):
    # Cap and hair geometry shares the crown envelope and skull transform.
    blocks=[];notouch=[]
    for b in people:
        h=b.h['Hair and hat']
        for sign in (-1,1):
            # Confirm there is no hair in front of the eye or the brow line.
            for z in (-.007,.0,.011):
                for dx in (-.01,.0,.01):
                    if h.ray_cast(Vector((.07*sign+dx,-.4,z)),Vector((0,1,0)),.256)[0] is not None:
                        blocks.append((b.n,sign,z,dx))
        for a in people:
            if not h.overlap(a.h['Face']):notouch.append((a.n,b.n))
    return dict(inspected=len(people)**2,clearance=blocks,detached=notouch)
def coats(people):
    failures=[];allowed={}
    for a in people:
        allowed[a.n]=[]
        for b in people:
            C=b.base['Coat']
            bad=[]
            for layer in ('Sleeves','Neck','Trousers'):
                if not a.base[layer].overlap(C):bad.append(layer+' gap')
            for layer in ['Left hand','Right hand','Equipment']:
                if a.base[layer].overlap(C):bad.append(layer)
            if bad:failures.append((a.n,b.n,bad))
            else:allowed[a.n].append(b.n)
    return dict(inspected=len(people)**2,unavailable=failures,allowed=allowed)
def test():
    start=time.monotonic()
    data=[];cases={}
    for i in range(1,11):
        roots=open_roles(i)
        for r in roots:data.append(model(r))
        cases[team(i)]=sha(source(entries[(i-1)*10]))
        print('COLLECTED',i,round(time.monotonic()-start,2),flush=True)
    result={'source_teams':cases}
    for test in [grips,hats,coats]:
        item=test(data)
        result[test.__name__]=item
        (CHECK/'Combinations.json').write_text(json.dumps(result,indent=1))
        notes={k:len(v) for k,v in item.items() if isinstance(v,list)}
        print('CHECK',test.__name__,item['inspected'],notes,round(time.monotonic()-start,2),flush=True)
if __name__=='__main__':test()

