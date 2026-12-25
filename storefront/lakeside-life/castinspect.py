from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from grips import *

def cast_intersections(roots):
    report={}
    for ob in roots:
        if ob['ll_code'] not in NAMES:continue
        parts={c['ll_layer']:c for c in ob.children}
        src=parts['Carried goods']
        report[ob['ll_code']]={}
        v,t,bvh=details(src)
        for layer in ('Sleeves','Work clothes','Portrait'):
            hits=bvh.overlap(details(parts[layer])[2])
            if hits:
                materials=Counter((src.data.materials[src.data.loop_triangles[i].material_index].name[5:],parts[layer].data.materials[parts[layer].data.loop_triangles[j].material_index].name[5:]) for i,j in hits)
                report[ob['ll_code']][layer]=[list(key)+[n] for key,n in materials.items()]
                print(ob['ll_code'],layer,materials)
    return report
if __name__=='__main__':
    clean()
    roots=create([rec(k) for k in NAMES])
    rows=certify_people(roots)
    check=cast_intersections(roots)
    (WORK/'people-test.json').write_text(json.dumps(dict(part_contact=check,people=rows),indent=2))
    print(len(rows),'people checked')

