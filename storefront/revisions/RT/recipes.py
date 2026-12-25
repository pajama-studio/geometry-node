"""Generate placements in local metres. Data is shared by both optional layout editors."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from editions import *
def rows_as_list(rows):
    return [[r.code,round(r.x,6),round(r.y,6),round(r.yaw,6),round(r.z,6)] for r in rows]
def presets():
    menu={}
    for key in (MASTER,ALTERNATE,FOCUS,'Kit'):
        rows=plans(key)
        menu[key]=dict(plots=list(PLOTS[key].values()),extra=[v+[name] for v,plot,name in zip(rows_as_list(rows),TABLES[key],LAYERS[key]) if plot==-1])
    items={k:[p.set,p.kind] for k,p in PARTS.items()}
    library={}
    for j,key in enumerate(THEMES):
        library[key]=dict(inside=rows_as_list(RECORDS[key]),walls=rows_as_list([rec(EAST),rec(CLOSURES[j])]),back=rows_as_list(outside(j)),roof=TOPS[j],box=BOXES[j])
    data=dict(version=VERS,labels={k:caption(k) for k in KEYS},themes=THEMES,sets=SETS,parts=items,rooms=library,presets=menu,
        door=rows_as_list([rec(LEAF,DOOR,-2.91)])[0],roof_at=WALLH,spacing=6,people=ACTORS,lane=LANE,corridorRoof=LANELID)
    dump(data,'Recipes')
    used=set()
    for key in [MASTER,ALTERNATE,FOCUS,*THEMES,'Kit']:used.update(r.code for r in plans(key))
    print('Modules used',len(used),'Catalogue spares',sorted(set(PARTS)-used))
if __name__=='__main__':presets()
