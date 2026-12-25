"""Shared paths and placements for the customer-facing files."""
import os,sys,csv,json,hashlib,uuid
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from measure import *
VERS='1.0.0'
STEMS={k:t.replace(' ','-') for k,t in zip(SETS,TITLES)}
NATIVES={k:f'Sets/{i:02d}-'+STEMS[k] for i,k in enumerate(SETS)}
MASTER='Willow-House'
ALTERNATE='Garden-Practice'
LIBRARY='Catalogue'
FOCUS='First-Visit'
KEYS=[FOCUS,MASTER,ALTERNATE,*THEMES,'Kit',LIBRARY]
PEOPLE=[k for k,r in PARTS.items() if r.kind=='People']
BUILDINGS=[k for k,r in PARTS.items() if r.kind=='Shell']
def caption(key):
    return TITLES[SETS.index(key)] if key in SETS else {FOCUS:'First Visit',MASTER:'Willow House',ALTERNATE:'Garden Practice',LIBRARY:'The full catalogue'}[key]
def rel(key):
    return NATIVES[key]+'/'+STEMS[key] if key in SETS else ('Library/' if key==LIBRARY else 'Practice/')+key
def path(key,ext):
    return KIT/(rel(key)+'.'+ext)
def item(k):
    return KIT/NATIVES[PARTS[k].set]/'Parts'/(k+'.glb')
def alignment(k):return ANCHORS.get(k,'Floor under feet' if PARTS[k].kind=='People' else 'Local base')
def family(k):return TITLES[SETS.index(PARTS[k].set)]
def categories():
    for i,s in enumerate(SETS):
        title=f'{i:02d} '+TITLES[i]
        uid=str(uuid.uuid5(uuid.NAMESPACE_DNS,'Pajama-Miniatures.RT.'+s))
        yield s,title,uid
def ensure_parent(path):
    path.parent.mkdir(parents=True,exist_ok=True)
    return path
def dump(obj,name):
    out=CHECK/(name+'.json')
    temp=out.with_suffix('.tmp')
    temp.write_text(json.dumps(obj,indent=2,ensure_ascii=True)+'\n')
    temp.replace(out)
def get(name):
    return json.loads((CHECK/(name+'.json')).read_text())
def asset_pose(k):
    return rec(k)
def scene_index():
    return {'version':VERS,'sets':SETS,'titles':TITLES,'keys':KEYS,
        'stems':STEMS,'folders':NATIVES,'path':{k:rel(k) for k in KEYS},'short':SHORT,
        'labels':{k:caption(k) for k in KEYS}}
def gallery(index):
    # Put all parts on a nine-section contact sheet using measured bounding boxes.
    layouts={}
    span=24
    for groupname in SETS:
        keys=[k for k in PARTS if PARTS[k].set==groupname]
        positions=[]
        x=y=row=0
        def priority(k):
            u=index[k]
            w,d,h=u['extent']
            return (u['site'] is None,-d,-w,k)
        for k in sorted(keys,key=priority):
            r=index[k]
            w,d,h=r['extent']
            gap=.401+min(.62,h*.13)
            if x+w>span and x>0:
                y+=row+.441
                row=x=0
            positions.append(rec(k,x-r['minimum'][0],y-r['minimum'][1],z=-r['minimum'][2]))
            x+=w+gap
            row=max(row,d)
        layouts[groupname]=(positions,y+row)
    order=SETS
    rows=[]
    heights=[max(layouts[t][1] for t in order[j:j+3]) for j in [0,3,6]]
    for i,k in enumerate(order):
        by=-sum(heights)/2-2.21+sum(heights[:i//3])+2.21*(i//3)
        bx=(i%3-1.5)*(span+2.41)+1.205
        rows.extend(group(layouts[k][0],bx,by,0))
    assert len({r.code for r in rows})==len(rows)==400
    return rows
