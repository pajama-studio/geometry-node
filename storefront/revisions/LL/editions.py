"""Shared paths and placements for the customer-facing files."""
import os,sys,csv,json,hashlib,uuid
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from measure import *
VERS='1.0.2'
STEMS={k:t.replace(' ','-') for k,t in zip(SETS,TITLES)}
NATIVES={k:f'Sets/{i:02d}-'+STEMS[k] for i,k in enumerate(SETS)}
MASTER='Lakeside-Town'
HARBOUR='Harbour-Walk'
ALTERNATE='Weekend-by-Rail'
LIBRARY='Catalogue'
KEYS=[HARBOUR,MASTER,*THEMES,'Common',ALTERNATE,LIBRARY]
WALLS=['Rose-Cottage','Tide-House','Alder-Pair','Coach-House','Park-Lodge']
POST_IDS=['Garden-Fence-3m','Garden-Gate-3m','Seat-Wall-3m','Bunting-6m','Clipped-Hedge-3m']
PEOPLE=[k for k,r in PARTS.items() if r.kind=='People']
BUILDINGS=[k for k,r in PARTS.items() if r.kind=='Building']
def caption(key):
    return TITLES[SETS.index(key)] if key in SETS else {HARBOUR:'Harbour Walk',MASTER:'Lakeside Town',ALTERNATE:'Weekend by Rail',LIBRARY:'The full catalogue'}[key]
def rel(key):
    return NATIVES[key]+'/'+STEMS[key] if key in SETS else ('Library/' if key==LIBRARY else 'Town/')+key
def path(key,ext):
    return KIT/(rel(key)+'.'+ext)
def item(k):
    return KIT/NATIVES[PARTS[k].set]/'Parts'/(k+'.glb')
def alignment(k):
    if k in SURF:return 'Southwest corner at paving level'
    if PARTS[k].lot:return 'Southwest corner of placement area'
    if k in POST_IDS:return 'Left end of run along X'
    if k=='Rowing-Skiff' or k in ('Pond-Yacht','Mallard','Mute-Swan'):return 'Waterline'
    if k in ('Rail-stop','Lake-Railcar'):return 'Rail height'
    if k=='Darkroom-Booth':return 'Southwest corner'
    return 'Local base'
def family(k):return TITLES[SETS.index(PARTS[k].set)]
def categories():
    for i,s in enumerate(SETS):
        title=f'{i:02d} '+TITLES[i]
        uid=str(uuid.uuid5(uuid.NAMESPACE_DNS,'Pajama-Miniatures.LL.'+s))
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
    # Real sizes. Place the five larger homes and the common terrain on their own shelves.
    layouts={}
    span=35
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
            positions.append(rec(k,x-r['minimum'][0],y-r['minimum'][1]))
            x+=w+gap
            row=max(row,d)
        layouts[groupname]=(positions,y+row)
    order=['Railway','Mill','Inn','Glasshouse','Common','Photo','Post','Books','Tailor']
    rows=[]
    heights=[max(layouts[t][1] for t in order[j:j+3]) for j in [0,3,6]]
    for i,k in enumerate(order):
        by=-sum(heights)/2-2.21+sum(heights[:i//3])+2.21*(i//3)
        bx=(i%3-1.5)*(span+2.41)+1.205
        rows.extend(group(layouts[k][0],bx,by,0))
    assert len({r.code for r in rows})==len(rows)==400
    return rows
