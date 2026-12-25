"""Single source for the optional Blender builder, offline scene planner and acceptance tests."""
import sys,os,pprint,shutil,hashlib,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from district import *
SPORT={'Concert-Pavilion':'Concert Pavilion'}
WORK_LABELS={'Post':'Telegraph office','Books':'Bindery','Mill':'Bread workshop','Photo':'Camera workshop','Tailor':'Pressing room'}
def room_recipes():
    rooms={}
    for k in SETS:
        source=vignette(k)
        rows=recipe(source)
        for r in source:
            if r.code not in BUILDINGS+['Concert-Pavilion'] or r.code in rooms:continue
            # Restore the southwest pivot, including for the rotated signal hut.
            parts=[]
            for n,x,y,a,z,zone in rows:
                if zone==r.code or (r.code=='Silverlight' and n in PEOPLE) or (r.code=='Concert-Pavilion' and n in ('Conrad-Conductor','Alma-Soloist')):
                    parts.append(turned(rec(n,x-r.x,y-r.y,a,z-r.z),0,0,-r.yaw))
            rooms[r.code]=recipe(parts)
    for k in WALLS:rooms[k]=recipe(address(k))
    for k in SHOPS:rooms['Annex-'+k]=recipe(address(COACH,0,0,0,k))
    assert len(rooms)==21 and set(BUILDINGS)<=set(rooms)
    return rooms

def payload():
    info=get('Build')
    data=dict(labels={SHORT[k]:caption(k) for k in SETS},presets=LAYOUTS,
        blocks=district_recipes(),sets={SHORT[k]:recipe(vignette(k)) for k in SETS},rooms=room_recipes(),
        annex={'Annex-'+k:title for k,title in WORK_LABELS.items()},
        people=PEOPLE,parts={k:[SHORT[t.set],t.kind,t.note] for k,t in PARTS.items()},
        lights={k:[list(t) for t in v.lights] for k,v in PARTS.items() if v.lights},
        buildings=sorted(HOUSE_IDS),roof_layers=sorted(CANOPY),upper=INN_LEVEL)
    data['scene_labels']=dict(data['labels'],H=caption(HARBOUR))
    data['sets']['H']=[list(s[:5])+[s.zone] for s in steps_for(HARBOUR)]
    assert all(v for v in data['rooms'].values())
    for k,v in data['rooms'].items():
        assert v[0][1:5]==[0,0,0,0],(k,v[0])
    return data

def build_tools():
    data=payload()
    output=KIT/'Add-on'
    output.mkdir(exist_ok=True)
    template=(ROOT/'lakeside_life.template.py').read_text()
    matrix=(ROOT/'layout.py').read_text()
    src=template.replace('# RECIPE ENGINE',matrix).replace('DATA = {}', 'DATA = '+pprint.pformat(data,sort_dicts=False,width=128))
    compile(src,'lakeside_life.py','exec')
    (output/'lakeside_life.py').write_text(src)
    shutil.copyfile(ROOT/'GPL-3.0-or-later.txt',output/'GPL-3.0-or-later.txt')
    dump(data,'Recipes')
    print('Parts',len(data['parts']),'districts',len(data['blocks']),'room assemblies',len(data['rooms']),flush=True)
if __name__=='__main__':build_tools()
