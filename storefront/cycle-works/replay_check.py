"""Compare production geometry with an independent, fresh build made from source."""
import os,sys,json,hashlib,struct
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verify import *
second=Path(sys.argv[-1]).resolve()
kit=second/'Product'/'Wheelhouse'
proof=second/'Product'/'Verification'
def fingerprint(name,source):
    load_native(name,source)
    cached={};items=[]
    for ob in sorted(ctx.scene.objects,key=lambda item:item.name):
        item=[ob.name,ob.type,[list(row) for row in ob.matrix_world],ob.parent.name if ob.parent else None,sorted(c.name for c in ob.users_collection)]
        if ob.type=='MESH':
            m=ob.data
            if m not in cached:
                value=hashlib.sha256()
                for coll,key,ty,count in [(m.vertices,'co',np.float32,3),(m.loop_triangles,'vertices',np.int32,3),
                      (m.loop_triangles,'material_index',np.int32,1),(m.loop_triangles,'use_smooth',np.bool_,1)]:
                    data=np.empty(len(coll)*count,dtype=ty)
                    coll.foreach_get(key,data)
                    value.update(data.tobytes())
                materials=[(j.name,j.get('wh_pigment'),list(j.diffuse_color),j.roughness,j.metallic) for j in m.materials]
                value.update(json.dumps(materials).encode('utf8'))
                cached[m]=value.hexdigest()
            item.append(cached[m])
        elif ob.type=='LIGHT':item.extend([ob.data.type,list(ob.data.color),ob.data.energy])
        elif ob.type=='CAMERA':item.extend([ob.data.type,ob.data.ortho_scale,ob.data.clip_start,ob.data.clip_end])
        items.append(item)
    return items
def check_files():
    results={}
    for fmt,n in [('.glb',86),('.html',4),('.csv',7),('.py',1),('.css',1),('.txt',4)]:
        paths=sorted(p.relative_to(kit) for p in kit.rglob('*'+fmt))
        assert len(paths)==n,(fmt,len(paths))
        bad=[str(path) for path in paths if sha(kit/path)!=sha(ROOT/path)]
        assert not bad,(fmt,bad[:6])
        results[fmt]=dict(count=n,byte_identical=n)
    return results
def main():
    reports=json.loads((proof/'Reopened.json').read_text())
    assert len(reports['glb'])==86 and len(reports['native'])==6
    assert len(json.loads((proof/'GLB-data.json').read_text())['files'])==86
    result={'source_geometry':'Independent build in an empty directory, including fresh CPU asset previews.',
       'byte_tests':check_files(),'native':{},'notes':'Blender saves can differ at the byte level. The fingerprint covers scene objects, parent and collection names, world transforms, local vertices, triangle indices, material assignments, smooth flags, base material values, camera projection and light values. UI data and regenerated preview pixels are excluded.'}
    for name in PLANS:
        a=fingerprint(name,ROOT);b=fingerprint(name,kit)
        if a!=b:
            for i,(u,v) in enumerate(zip(a,b)):
                if u!=v:
                    print('MISMATCH',i,u,v);break
        assert a==b,name
        h1,h2=[sha(dirname/'Scenes'/(name+'.blend')) for dirname in (ROOT,kit)]
        result['native'][name]=dict(production_sha256=h1,rebuild_sha256=h2,objects=len(a),matches=True,
            fingerprint_sha256=hashlib.sha256(json.dumps(a).encode('utf8')).hexdigest())
    (CHECK/'Clean-rebuild.json').write_text(json.dumps(result,indent=2)+'\n')
    print('Matched all native geometry, GLB files, HTML and tables')
if __name__=='__main__':main()

