# SPDX-License-Identifier: GPL-3.0-or-later
"""Bake deform joints and wheel motion into self-contained glTF 2.0 files."""
from pathlib import Path
import sys,os,copy
sys.path.insert(0,str(Path(__file__).resolve().parent))
from play import *
from exchange import glb,pigments
from bank import C,IC,transform,save_glb,load_glb,Bank,sha,np
from mathutils import Quaternion
GLBS=DEST/'GLB'; PIECES=GLBS/'Cast-and-Set'
MAPS=[('Mabel','059-Preschool-Teacher','Hold the thought',57),('Sam','066-Firefighter','Copycat',57),
     ('Biscuit','Biscuit','One more turn',25),('Paper-Moon','Paper Moon | Ground','Two pushes',0),('The-Landing','Landing | Move the scenery','',0)]
class Take:
    add=Bank.add
    def __init__(self,entry):
        filename,name,title,skin=entry
        self.out=PIECES/(filename+'.glb');self.root=r=ctx.scene.objects[name]
        self.code=filename
        self.title=title
        self.position=r.matrix_world.copy()
        self.height=tuple(r.scale)
        self.location=tuple(r.location);self.euler=tuple(r.rotation_euler)
        r.location=(0,0,0);r.rotation_euler=(0,0,0)
        ctx.view_layer.update()
        wanted=[r,*r.children_recursive]
        for o in wanted:o.hide_set(False);o.hide_select=False
        glb(wanted,WORKING/(filename+'-bind.glb'),bool(skin))
        self.d,self.buf=load_glb(WORKING/(filename+'-bind.glb'))
        d=self.d;self.nodes=nodes=d['nodes'];self.skin=skin
        assert not d.get('animations')and not d.get('images')and not d.get('textures')and not d.get('extensionsRequired')
        assert len(d['scenes'])==1 and len(d['scenes'][0]['nodes'])==1
        self.origin=d['scenes'][0]['nodes'][0]
        print('Bind',filename,'parts',len(d['meshes']),'root',nodes[self.origin]['name'],flush=True)
        for node in nodes:
            # Remove rig-only data. Native constraints and custom properties have no portable counterpart.
            node.pop('extras',None)
        for m in d['meshes']:m.pop('extras',None)
        for m in d['materials']:m.pop('extras',None)
        if skin:
            self.ids=d['skins'][0]['joints']
            assert len(self.ids)==skin
            self.pose={i:r.pose.bones[nodes[i]['name']] for i in self.ids}
            self.parent={j:i for i in self.ids for j in nodes[i].get('children',[])}
            self.offset={};glob={}
            for i in self.ids:
                mat=transform(nodes[i])
                if i in self.parent:mat=glob[self.parent[i]]@mat
                glob[i]=mat
                self.offset[i]=self.pose[i].bone.matrix_local.inverted()@IC@mat
        elif title:
            self.wheel=next(o for o in wanted if o.animation_data)
            self.ids=[next(i for i,k in enumerate(nodes) if k['name']==self.wheel.name)]
        else:self.ids=[]
        self.tracks={i:{key:[]for key in ('translation','rotation','scale')}for i in self.ids}
        self.ref={}
        r.location=self.location;r.rotation_euler=self.euler
        ctx.view_layer.update()
    def snap(self):
        glob={}
        for i in self.ids:
            if self.skin:
                world=C@self.pose[i].matrix@self.offset[i]
                glob[i]=world
                sample=(glob[self.parent[i]].inverted()@world if i in self.parent else world)
            else:sample=C@self.wheel.matrix_local@IC
            pos,rot,scale=sample.decompose()
            if i in self.ref and rot.dot(self.ref[i])<0:rot.negate()
            self.ref[i]=rot
            self.tracks[i]['translation'].append(tuple(pos))
            self.tracks[i]['rotation'].append((rot.x,rot.y,rot.z,rot.w))
            self.tracks[i]['scale'].append(tuple(scale))
    def finish(self):
        count=DUR+1
        sam=[];ch=[]
        if self.ids:
            times=self.add(np.arange(count)/24.,'SCALAR')
            for i in self.ids:
                node=self.nodes[i]
                for path,dtype,defaults in [('translation','VEC3',(0,0,0)),('rotation','VEC4',(0,0,0,1)),('scale','VEC3',(1,1,1))]:
                    data=np.array(self.tracks[i][path])
                    assert data.shape[0]==count
                    ref=np.asarray(node.get(path,defaults))
                    if path=='rotation':
                        data/=np.linalg.norm(data,axis=1)[:,None]
                        if np.dot(data[0],ref)<0:data*=-1
                        assert np.min((data[:-1]*data[1:]).sum(axis=1))>0
                    if np.max(np.abs(data-ref))<.00000135:continue
                    assert np.max(np.abs(data[-1]-data[0]))<.000012,(self.code,path,node['name'])
                    data[-1]=data[0]
                    val=self.add(data,dtype)
                    ch.append(dict(sampler=len(sam),target=dict(node=i,path=path)))
                    sam.append(dict(input=times,output=val,interpolation='LINEAR'))
            assert ch
            self.d['animations']=[dict(name=self.title,channels=ch,samplers=sam,extras={'fps':24})]
        self.d['scenes'][0]['name']=self.code
        self.d['asset']={'version':'2.0','generator':'Pajama Miniatures','copyright':'2026 Pajama Miniatures'}
        save_glb(self.out,self.d,self.buf)
        print('ASSET',self.code,len(ch),self.out.stat().st_size,flush=True)
def combine(jobs):
    # Root nodes retain their bind scale. Give each actor one transform in the shared stage.
    arrays=['nodes','meshes','skins','materials','accessors','bufferViews']
    d={key:[]for key in arrays}
    d.update(asset=jobs[0].d['asset'],scene=0,scenes=[dict(name='One More Turn',nodes=[])],buffers=[dict(byteLength=0)])
    blob=bytearray();sam=[];ch=[]
    material_ids={};seen=set()
    for job in jobs:
        src=copy.deepcopy(job.d)
        assert not set(src)-set(arrays+['scenes','scene','buffers','asset','animations','extensionsUsed']),src.keys()
        for elem in src.get('extensionsUsed',[]):
            if elem not in d.setdefault('extensionsUsed',[]):d['extensionsUsed'].append(elem)
        off={k:len(d[k])for k in arrays}
        while len(blob)%4:blob+=b'\0'
        start=len(blob);blob+=job.buf
        for row in src['bufferViews']:row['byteOffset']=start+row.get('byteOffset',0)
        for a in src['accessors']:
            assert 'sparse'not in a
            a['bufferView']+=off['bufferViews']
        ids={}
        for i,m in enumerate(src['materials']):
            code=json.dumps(m,sort_keys=True)
            if code not in material_ids:material_ids[code]=len(d['materials']);d['materials'].append(m)
            ids[i]=material_ids[code]
        for me in src['meshes']:
            for p in me['primitives']:
                for key in p['attributes']:p['attributes'][key]+=off['accessors']
                p['indices']+=off['accessors'];p['material']=ids[p['material']]
        for sk in src.get('skins',[]):
            sk['joints']=[j+off['nodes'] for j in sk['joints']]
            sk['inverseBindMatrices']+=off['accessors']
            sk['name']=job.code+' | Skeleton'
            if 'skeleton'in sk:sk['skeleton']+=off['nodes']
        for i,n in enumerate(src['nodes']):
            if 'skin'in n:n['skin']+=off['skins']
            if 'mesh'in n:n['mesh']+=off['meshes']
            if 'children'in n:n['children']=[j+off['nodes']for j in n['children']]
            if job.skin and i in job.ids:n['name']=job.code+'/'+n['name']
            assert n['name']not in seen,n['name']
            seen.add(n['name'])
        root=src['nodes'][job.origin]
        pos,rot,scale=(C@job.position@IC).decompose()
        root['translation']=list(pos);root['scale']=list(scale);root['rotation']=[rot.x,rot.y,rot.z,rot.w]
        d['scenes'][0]['nodes'].append(off['nodes']+job.origin)
        for action in src.get('animations',[]):
            count=len(sam)
            for sample in action['samplers']:
                sample['input']+=off['accessors'];sample['output']+=off['accessors'];sam.append(sample)
            for entry in action['channels']:
                entry['target']['node']+=off['nodes'];entry['sampler']+=count;ch.append(entry)
        for k in arrays:
            if k!='materials':d[k].extend(src.get(k,[]))
    d['animations']=[dict(name='One more turn',channels=ch,samplers=sam,extras={'fps':24})]
    out=GLBS/(TITLE+'.glb')
    save_glb(out,d,blob)
    print('ASSET',out.name,'joints',[len(s['joints'])for s in d['skins']],'meshes',len(d['meshes']),'materials',len(d['materials']),'channels',len(ch),out.stat().st_size,flush=True)
def build():
    bpy.ops.wm.open_mainfile(filepath=str(BLEND),load_ui=False,use_scripts=False)
    s=ctx.scene;s.frame_set(1)
    # The second camera edit shares the entire cast. Only export one instance.
    edit=bpy.data.scenes['02 | One More Turn']
    assert s!=edit and set(s.objects)==set(edit.objects)
    bpy.data.scenes.remove(edit)
    pigments()
    jobs=[Take(entry)for entry in MAPS]
    for f in range(1,DUR+2):
        s.frame_set(f)
        for job in jobs:job.snap()
    for job in jobs:job.finish()
    combine(jobs)
    doc={job.out.name:{'host':job.root.name,'translation_m_z_up':job.location,'rotation_radians_xyz':job.euler,'skin':job.skin,'clip':job.title,'sha256':sha(job.out)}for job in jobs}
    (OUTPUT/'Verification/Placement.json').write_text(json.dumps(doc,indent=2))
if __name__=='__main__':build()

