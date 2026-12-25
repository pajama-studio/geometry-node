# SPDX-License-Identifier: GPL-3.0-or-later
"""Load the 3D scene and the five pieces from disk, compare both directions in world space."""
from pathlib import Path
import sys,os,json,hashlib
sys.path.insert(0,str(Path(__file__).resolve().parent))
from portable import *
from check import read_mesh
import numpy as np
from mathutils.kdtree import KDTree

def validate(path):
    d,buf=load_glb(path)
    assert not d.get('images')and not d.get('extensionsRequired') and 'uri'not in d['buffers'][0]
    assert all('matrix'not in n for n in d['nodes'])
    arrays=[]
    for a in d['accessors']:
        size={'SCALAR':1,'VEC3':3,'VEC4':4,'MAT4':16}[a['type']]
        t={5121:'u1',5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']]
        view=d['bufferViews'][a['bufferView']]
        assert 'byteStride'not in view
        off=view.get('byteOffset',0)+a.get('byteOffset',0)
        raw=np.frombuffer(buf,dtype=t,count=a['count']*size,offset=off).reshape(-1,size)
        assert np.isfinite(raw).all()and raw.nbytes+a.get('byteOffset',0)<=view['byteLength']
        if 'max'in a:assert np.allclose(raw.max(axis=0),a['max'])
        if 'min'in a:assert np.allclose(raw.min(axis=0),a['min'])
        arrays.append(raw)
    triangles=count=0;small=100.;joints=[len(sk['joints'])for sk in d.get('skins',[])]
    for n in d['nodes']:
        if 'mesh' not in n:continue
        for pr in d['meshes'][n['mesh']]['primitives']:
            assert pr.get('mode',4)==4 and pr['material']<len(d['materials'])
            att={k:arrays[v]for k,v in pr['attributes'].items()};v=att['POSITION'].astype(float)
            ix=arrays[pr['indices']].astype(np.int32).reshape(-1,3)
            assert 0<=ix.min()<=ix.max()<len(v)
            area=.5*np.linalg.norm(np.cross(v[ix[:,1]]-v[ix[:,0]],v[ix[:,2]]-v[ix[:,0]]),axis=1)
            small=min(small,float(area.min()));triangles+=len(ix);count+=len(v)
            assert area.min()>1e-12,(n['name'],area.min())
            assert np.max(np.abs(np.linalg.norm(att['NORMAL'],axis=1)-1))<.001
            if 'skin'in n:
                assert 'JOINTS_1'not in att and 'WEIGHTS_1' not in att
                assert int(att['JOINTS_0'].max())<joints[n['skin']]
                assert np.max(abs(att['WEIGHTS_0'].sum(axis=1)-1))<.0001 and att['WEIGHTS_0'].min()>=0
    channels=0
    for anim in d.get('animations',[]):
        links=set()
        for c in anim['channels']:
            target=c['target'];code=(target['node'],target['path'])
            assert code not in links
            links.add(code)
            sam=anim['samplers'][c['sampler']]
            assert sam.get('interpolation','LINEAR')=='LINEAR'
            assert np.max(abs(arrays[sam['input']].ravel()-np.arange(DUR+1)/24))<.000001
            data=arrays[sam['output']]
            assert len(data)==DUR+1 and np.array_equal(data[0],data[-1])
            if code[1]=='rotation':
                assert max(abs(np.linalg.norm(data,axis=1)-1))<.00001
                assert ((data[1:]*data[:-1]).sum(axis=1)>0).all()
            channels+=1
    assert (len(d.get('animations',[]))==0 if path.stem=='The-Landing' else len(d['animations'])==1)
    return dict(file=path.name,sha256=sha(path),bytes=path.stat().st_size,meshes=len(d['meshes']),joints=joints,
        vertices=count,triangles=triangles,minimum_area_m2=small,animation_channels=channels,
        clips=[c['name']for c in d.get('animations',[])])
def neighbours(v,p):
    b=KDTree(len(v))
    for i,x in enumerate(v):b.insert(x,i)
    b.balance()
    return np.fromiter((b.find(x)[1]for x in p),np.int32,len(p))
def error(ref,points,index):
    d=ref[index]-points
    ss=np.einsum('ij,ij->i',d,d)
    bad=np.flatnonzero(ss>1e-8)
    if len(bad)and len(bad)<25:
        # Recheck split coincident corners using the nearest surface point on this frame.
        q=neighbours(ref,points[bad]);de=ref[q]-points[bad]
        ss[bad]=np.einsum('ij,ij->i',de,de)
    return float(np.sqrt(ss.max())*1000),len(bad)
def native(path,frames):
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
    s=ctx.scene
    assert s.name=='01 | The Landing'
    cut=bpy.data.scenes['02 | One More Turn']
    assert set(cut.objects)==set(s.objects)
    for f in range(1,DUR+1):
        cut.frame_set(f)
        assert cut.camera.name.startswith(shot(f)+' |'),(f,cut.camera.name,shot(f))
    objs={o.name:o for o in s.objects if o.type=='MESH' and o.name!='Paper floor'}
    assert len(objs)==38
    assert len([o for o in s.objects if o.type=='ARMATURE'])==3
    samples={}
    for f in frames:
        s.frame_set(f)
        assert s.camera.name.startswith('A |')
        samples[f]={key:read_mesh(o).astype('f')for key,o in objs.items()}
    return samples
def compare(path,ref,frames,relative=None):
    stats=validate(path)
    clean()
    ctx.scene.render.fps=24;ctx.scene.render.fps_base=1.
    assert 'FINISHED' in bpy.ops.import_scene.gltf(filepath=str(path),import_shading='NORMALS',bone_heuristic='BLENDER',disable_bone_shape=True)
    s=ctx.scene
    rigs=[o for o in s.objects if o.type=='ARMATURE']
    assert sorted(len(o.data.bones)for o in rigs)==sorted(stats['joints'])
    actions=[o.animation_data.action for o in s.objects if o.animation_data and o.animation_data.action]
    if stats['clips']:
        assert actions,path
        assert all(np.allclose(list(a.frame_range),[0,DUR],atol=.001) for a in actions),[(a.name,list(a.frame_range))for a in actions]
    objs={o.name:o for o in s.objects if o.type=='MESH'}
    assert len(objs)==stats['meshes'] and set(objs)<=set(ref[1]),set(objs)-set(ref[1])
    if relative:
        rot=Euler(relative['rotation_radians_xyz'],'XYZ')
        matrix=np.array(rot.to_matrix()).T
        t=np.array(relative['translation_m_z_up'])
    print('Import check',path.name,len(objs),len(rigs),len(actions),flush=True)
    remap={};worst=(0.,None,None);total=changed=0;high={}
    selected=frames if stats['clips'] else [1]
    for f in selected:
        s.frame_set(f-1)
        for k,obj in objs.items():
            v=read_mesh(obj)
            if relative:v=v@matrix+t
            source=ref[f][k]
            if k not in remap:remap[k]=neighbours(v,source),neighbours(source,v)
            a,c=error(v,source,remap[k][0])
            b,d=error(source,v,remap[k][1])
            err=max(a,b);high[k]=max(high.get(k,0),err)
            changed+=c+d;total+=len(v)+len(source)
            if err>worst[0]:worst=err,k,f
            if err>.15:
                print('FAIL',k,f,err,'bounds',v.min(0),v.max(0),source.min(0),source.max(0),flush=True)
                raise ValueError('Surface deviation')
    stats.update(frames_checked=len(selected),correspondence_changes=changed,point_comparisons=total,
                 max_error_mm=worst[0],worst_mesh=worst[1],worst_frame=worst[2],worst_per_mesh_mm=high)
    print('Verified',stats['file'],len(selected),total,changed,worst,flush=True)
    return stats
def run():
    root=Path(os.environ.get('UNPACKED',DEST))
    file=root/BLEND.name
    step=int(os.environ.get('GAP','1'))
    frames=sorted({*range(1,DUR+2,step),*range(40,46),*range(122,126),134,144,154,165,DUR+1})
    samples=native(file,frames)
    mapping=json.loads((OUTPUT/'Verification/Placement.json').read_text())
    jobs=[compare(root/'GLB'/(TITLE+'.glb'),samples,frames)]
    for k,v in mapping.items():
        p=root/'GLB'/'Cast-and-Set'/k;assert sha(p)==v['sha256']
        jobs.append(compare(p,samples,frames,v))
    assert sum(a['meshes']for a in jobs[1:])==jobs[0]['meshes']==38
    assert sum(a['triangles']for a in jobs[1:])==jobs[0]['triangles']
    assert jobs[0]['joints']==[57,57,25]
    doc=dict(source=file.name,sha256=sha(file),frames=len(frames),software=bpy.app.version_string,camera_checks=DUR,
          comparisons=sum(x['point_comparisons']for x in jobs),max_error_mm=max(x['max_error_mm']for x in jobs),files=jobs)
    t=OUTPUT/'Verification' if step==1 else WORKING/'log'
    (t/'Interchange.json').write_text(json.dumps(doc,indent=2,allow_nan=False))
    print('REPORT surface',doc['comparisons'],doc['max_error_mm'],flush=True)
if __name__=='__main__':run()

