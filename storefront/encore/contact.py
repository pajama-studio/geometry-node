# SPDX-License-Identifier: GPL-3.0-or-later
"""Measure contact from the evaluated blend. This does not infer contact from animation curves."""
from pathlib import Path
import sys,os
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check import *
from motion_test import Net
from collections import Counter,defaultdict
import bmesh,math

class Solid:
    def __init__(self,obj):
        self.ob=obj
        self.net=Net(obj.data,obj.name)
        bm=bmesh.new();bm.from_mesh(obj.data)
        self.stats={'triangles':len(self.net.tri),'components':self.net.pieces,'nonmanifold':sum(not e.is_manifold for e in bm.edges),
            'reversed':sum(not e.is_contiguous for e in bm.edges),'flat':sum(t.area<1e-14 for t in obj.data.loop_triangles)}
        bm.free()
        self.sample()
        self.stats['self_intersections']=self.net.folded(self.tree)
        self.stats['islands']=self.contacts()
    def sample(self):
        self.v=read_mesh(self.ob);self.bb=box(self.v);self.native=None
    @property
    def tree(self):
        if self.native is None:self.native=self.net.tree(self.v)
        return self.native
    def contacts(self):
        n=self.net
        maps={p:p for p in n.grp}
        def root(p):
            while p!=maps[p]:
                p=maps[p];maps[p]=maps[maps[p]]
            return p
        for i,j in self.tree.overlap(self.tree):
            if i>=j:continue
            a,b=root(n.grp[i]),root(n.grp[j]);maps[a]=b
        entries=defaultdict(set)
        for i,tri in enumerate(n.tri): entries[root(n.grp[i])].update(tri)
        items=sorted(entries.items(),key=lambda z:-len(z[1]))
        self.loose=[]
        for k,subset in items[1:]:
            x=self.v[list(subset)]
            t=n.grp.index(k)
            self.loose.append((self.ob.data.materials[self.ob.data.polygons[n.face[t]].material_index].name,list(np.round(x.mean(axis=0),5))))
        return len(entries)
    def overlap(self,other):
        return self.tree.overlap(other.tree) if joined(self.bb,other.bb)else []
def study():
    path=Path(os.environ.get('SOURCE',BLEND))
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
    s=ctx.scene;s.frame_set(1)
    work={o.name.split(' | ')[-1]:Solid(o) for o in s.objects if o.type=='MESH'and not o.get('tw_layer')and o.name!='Paper floor'}
    cat={n:q for n,q in work.items()if q.ob.parent and q.ob.parent.name=='Biscuit'}
    wheel=work['Paddle wheel'];hull=work['Funnel, cabin and cradle']
    for n,q in work.items():
        print('Mesh',n,q.stats,flush=True)
        if q.loose:print('Detached',n,q.loose[:12],flush=True)
    assert len(cat)==9
    faults=defaultdict(list);raw=defaultdict(list);used=Counter()
    def issue(name,f):faults[name].append(float(f))
    fur=Counter()
    fore=cat['Reach'];claw=cat['Mitten'];tail=cat['Striped tail']
    gear=work['Paddle wheel']
    face=cat['Whiskers'];body=cat['Apron and bell']
    endpoint={n:q.v.copy()for n,q in {**cat,'Wheel':wheel}.items()}
    minz=1.;looptop=0.;maxgap=0.;highest=0.
    skip=int(os.environ.get('GAP','1'))
    frames=sorted({*range(1,DUR+2,skip),*range(37,48),*range(119,128),144,159,1,DUR+1})
    finger=[];pad_tracks={};apex=[]
    for f in frames:
        s.frame_set(f)
        for n,q in [*cat.items(),('Wheel',wheel)]:
            q.sample()
            if n in ('Reach','Striped tail')and q.net.folded(q.tree):issue('skin fold '+n,f)
            if n!='Wheel':
                if q.bb[0][2]<-.00002:issue('ground '+n,f)
                minz=min(q.bb[0][2],minz)
                if q.overlap(hull):issue('touches hull '+n,f)
                if n!='Mitten' and q.overlap(gear):issue('stray wheel contact '+n,f)
            if f==DUR+1:looptop=max(looptop,float(np.linalg.norm(q.v-endpoint[n],axis=1).max()))
        for (a,b) in combinations(cat.keys(),2):
            if cat[a].overlap(cat[b]):used[' + '.join(sorted([a,b]))]+=1
        for a,b in [('Reach','Mitten'),('Reach','Apron and bell'),('Striped tail','Apron and bell'),('Whiskers','Apron and bell'),*[(n,'Whiskers')for n in ('Eye.L','Eye.R','Ear.L','Ear.R')]]:
            if not cat[a].overlap(cat[b]):issue('gap '+a+' and '+b,f)
        for ia,ib in fore.overlap(face):
            mat=face.ob.data.materials[face.ob.data.polygons[face.net.face[ib]].material_index].name
            fur[mat]+=1
        if claw.overlap(body)or claw.overlap(face):issue('paw outside sleeve',f)
        if abs(body.bb[0][2])>.00002:issue('body above stone',f)
        hub=gear.ob.matrix_world.translation
        # Recover the centre from the antipodes of the first sphere's north and south poles.
        xyz=(claw.v[0]+claw.v[36*23+1])*.5
        r=np.linalg.norm(claw.v[0]-xyz)
        nearest,normal,tri,distance=gear.tree.find_nearest(xyz)
        delta=(distance-r)*1000
        radius=(np.linalg.norm(np.array(nearest)[[0,2]]-np.array(hub)[[0,2]]))
        hits=claw.overlap(gear)
        active=any(a<=f<=b for a,b,_,_ in CUTS)
        if active:
            # Track one material point on the mitten in the wheel's local frame.
            pole=claw.v[1+11*36]
            grip=np.array(gear.ob.matrix_world.inverted()@Vector(pole))
            t=next(a for a,b,_,_ in CUTS if a<=f<=b)
            if t not in pad_tracks:pad_tracks[t]=grip
            drift=float(np.linalg.norm(grip-pad_tracks[t]))*1000
            if drift>.02:issue('paw slide',f)
            apex.append(drift)
            finger.append({'frame':f,'clearance_mm':round(float(delta),5),'radius_m':round(float(radius),6),'surface_pairs':len(hits),'relative_slide_mm':round(drift,6)})
            maxgap=max(maxgap,abs(delta))
            if abs(delta)>.26 or abs(radius-RADIUS)>.00025 or not hits:issue('target',f)
        elif hits or delta<-.05:issue('early or late contact',f)
        if f%36==0:print('Tap',f,flush=True)
        highest=max(highest,float(claw.bb[0][2]))
    print('Fur',fur,flush=True)
    print('Measured',dict(used),flush=True)
    print('Contacts',finger,flush=True)
    print('Loop',looptop*1000,'Minimum ground',minz,'highest',highest,flush=True)
    print('REPORT',[(k,x[:8],len(x)) for k,x in faults.items()],flush=True)
    record=dict(sha256=sha(path),tested_frames=len(frames),surfaces={n:q.stats for n,q in work.items()},contacts=finger,
        max_material_point_slide_mm=max(apex),max_pad_lift_m=highest,lowest_point_m=minz,loop_delta_mm=looptop*1000,shell_contacts=dict(used),faults=faults)
    folder=OUTPUT/'Verification' if skip==1 else WORKING/'log'
    (folder/'Biscuit.json').write_text(json.dumps(record,indent=2,default=float))
    assert not faults and looptop*1000<.002 and set(fur)<={'TW | Fur'} and len(finger)==10
    for n,q in work.items():
        assert not any(q.stats[k]for k in ('nonmanifold','reversed','flat','self_intersections'))and q.stats['islands']==1,n
if __name__=='__main__':study()

