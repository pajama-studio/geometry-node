"""Generate editable Godot scenes from the same metric data as the meshes."""
import json,math,os,sys,shutil
from pathlib import Path
from layouts import plans
K=Path(os.environ['K']);G=K/'Godot';O=Path(os.environ['O']);W=Path(os.environ['W'])
HERE=Path(__file__).resolve().parent
def v(a):
    return ', '.join(str(round(x,6)) for x in a)
def coords(x,y,z):return x,z,-y
def emit(part):
    key=part['key']
    path=G/'Parts'/(key+'.tscn')
    path.parent.mkdir(parents=True,exist_ok=True)
    sub='';children=''
    for j,c in enumerate(part['collision']):
        ident='Body_%02d'%j
        if 'box' in c:
            x,y,z,w,d,h=c['box']
            sub+=f'[sub_resource type="BoxShape3D" id="{ident}"]\nsize = Vector3({v([w,h,d])})\n\n'
        else:
            x=y=z=0
            vals=[n for p in c['hull'] for n in coords(*p)]
            sub+=f'[sub_resource type="ConvexPolygonShape3D" id="{ident}"]\npoints = PackedVector3Array({v(vals)})\nmargin = 0.001\n\n'
        children+=f'[node name="Hull{j:02d}" type="CollisionShape3D" parent="."]\nposition = Vector3({v(coords(x,y,z))})\nshape = SubResource("{ident}")\n\n'
    kind='StaticBody3D' if children else 'Node3D'
    led=' groups=["Paint"]' if not children else ''
    path.write_text(f'[gd_scene format=3]\n\n[ext_resource type="PackedScene" path="res://Assets/Parts/{key}.glb" id="1_geo"]\n\n'+sub+
        f'[node name="{key}" type="{kind}"{led}]\n\n[node name="Mesh" parent="." instance=ExtResource("1_geo")]\n\n'+children)
def course(row,version='A'):
    code=row['key']+('-B' if version=='B' else '')
    path=G/'Courses'/(code+'.tscn');path.parent.mkdir(parents=True,exist_ok=True)
    types={}
    body=f'[node name="{code}" type="Node3D"]\n\n'
    for i,place in enumerate(row['parts']):
        key=place['id']
        if place['mode'] and place['mode']!=version:continue
        ident=types.setdefault(key,f'{len(types)+1}_geo')
        x,y,z=[place[k] for k in ('x','y','z')]
        body+=f'[node name="{key}_{i:02d}" parent="." instance=ExtResource("{ident}")]\nposition = Vector3({v(coords(x,y,z))})\n'
        if place['turn']:body+=f'rotation = Vector3(0, {math.radians(place["turn"]):.8f}, 0)\n'
        body+='\n'
    for marker,loc in [('Spawn',row['start']),('Goal',row['finish'][:2])]:
        body+=f'[node name="{marker}" type="Marker3D" parent="."]\nposition = Vector3({v(coords(*loc,0))})\n'
        if marker=='Goal':body+=f'metadata/half_width = {row["finish"][2]}\n'
        body+='\n'
    path.write_text('[gd_scene format=3]\n\n'+''.join(f'[ext_resource type="PackedScene" path="res://Parts/{key}.tscn" id="{ident}"]\n' for key,ident in types.items())+'\n'+body)
def assemble():
    G.mkdir(parents=True,exist_ok=True)
    data=json.loads((K/'Data'/'Modules.json').read_text())
    for part in data:emit(part)
    levels=plans()
    assert levels==json.loads((K/'Data'/'Courses.json').read_text())
    for row in levels:course(row)
    course(levels[0],'B');course(levels[5],'B');course(levels[6],'B')
    for f in (HERE/'game').iterdir():
        if f.is_file() and f.suffix in ('.tscn','.gd','.svg','.godot','.tres'):shutil.copy2(f,G/f.name)
    info=[{k:v for k,v in r.items() if k not in ['parts','overview','start','finish','bounds']} for r in levels]
    (G/'experiments.gd').write_text('extends RefCounted\n\nconst TABLE = '+json.dumps(info,indent='\t')+'\n')
    if '--test' in sys.argv:
        stage=W/'Test'
        shutil.copytree(G,stage,dirs_exist_ok=True,copy_function=shutil.copy2)
    print(len(data),'modules',len(levels),'courses')
if __name__=='__main__':assemble()
