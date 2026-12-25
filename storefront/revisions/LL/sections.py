"""Inspect detachable layers in all assembly presets. Store elevations in metres."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from district import *
from kit import room_recipes
from overpaint import audit
def report():
    data={}
    clean()
    for code in dict.fromkeys(steps[0][0] for steps in room_recipes().values()):
        root=create([rec(code)],lighting=False)[0]
        levels={}
        for child in root.children:
            if child.type!='MESH':continue
            name=child['ll_layer']
            z=[(child.matrix_world@v.co).z for v in child.data.vertices]
            levels[name]=[round(min(z),5),round(max(z),5)]
        data[code]=levels
        assert 'Roof' in levels
        print(code,' / '.join(n+' '+str(h) for n,h in levels.items() if n in CANOPY|{'Upper floor','Front','Walls'}),flush=True)
        if code=='Palm-House':
            assert levels['Trusses'][0]>3.47 and levels['Walls'][0]<.14
        if code=='Lakeside-Inn':
            print('Inn joint audit',audit(root),flush=True)
            assert not audit(root)
            # Fixed balcony braces extend 405 mm below the guest floor.
            assert levels['Upper floor'][0]>INN_LEVEL-.41 and levels['Front'][1]>3.58
            # Check all four copper couplings. Both halves must meet the same
            # centreline and the upper must stop in the lower flange.
            end={}
            for key in ('Front','Upper floor'):
                child=next(c for c in root.children if c.get('ll_layer')==key)
                mesh=child.data
                indices={v for f in mesh.polygons if mesh.materials[f.material_index].name=='LL | Copper' for v in f.vertices}
                end[key]={}
                for x in [.862,11.175,12-.862,12-11.175]:
                    y=.406 if x in [.862,11.175] else 9-.406
                    z=[(mesh.vertices[i].co).z for i in indices if (mesh.vertices[i].co.xy-Vector((x,y))).length<.105]
                    h=(max if key=='Front' else min)(z)
                    end[key][str(x)]=round(h,5)
                    assert abs(h-(INN_LEVEL-.12-(key=='Upper floor')*.001))<.0001,(x,y,h)
            data['Inn-couplings']=end
    dump(data,'Detachable-layers')
if __name__=='__main__':report()
