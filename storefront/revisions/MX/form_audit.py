"""Validate the finished native asset library before making the buyer archive.
Run using Blender --background --factory-startup --disable-autoexec --python-exit-code 1
--python form_audit.py -- RT [library.blend report.json]. Use LL, MX or MD for
other library types. This geometric check complements the manual close-up pass.
"""
from pathlib import Path
import os,sys,json,hashlib,collections
import bpy,bmesh
from mathutils.bvhtree import BVHTree
profile=sys.argv[sys.argv.index('--')+1]
args=sys.argv[sys.argv.index('--')+2:]
options={
 'RT': ('Room-to-Talk/Library/Catalogue.blend',400,24,'rt'),
 'LL': ('Lakeside-Life/Library/Catalogue.blend',400,24,'ll'),
 'MD': ('Market-Day/Scenes/Modules.blend',47,4,'md'),
 'MX': ('Market-Day/Scenes/Modules.blend',256,8,'md')
}
file,expected,cast,prefix=options[profile]
path,output=map(Path,args[:2]) if len(args)>=2 else (Path(os.environ['MD_OUT'])/file,Path(os.environ['MD_OUT'])/'Verification'/'Form-audit.json')
assert 'FINISHED' in bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
class Groups:
    def __init__(self,size):self.group=list(range(size))
    def root(self,i):
        while self.group[i]!=i:
            self.group[i]=self.group[self.group[i]]
            i=self.group[i]
        return i
    def connect(self,i,j):
        a,b=self.root(i),self.root(j)
        if a!=b:self.group[b]=a
def asset(root):
    points=[];faces=[];layers=[];data={};issues=[]
    key=root[prefix+'_code']
    for o in root.children:
        if o.type!='MESH':continue
        lay=o[prefix+'_layer']
        me=o.data
        off=len(points)
        bm=bmesh.new()
        bm.from_mesh(me)
        bad=sum(not e.is_manifold or not e.is_contiguous for e in bm.edges)
        data[lay]=dict(euler=len(me.vertices)-len(me.edges)+len(me.polygons),nonmanifold=bad,triangles=len(me.loop_triangles))
        if bad:issues.append(lay+' has an open, nonmanifold or inconsistent edge')
        bm.free()
        tr=root.matrix_world.inverted_safe()@o.matrix_world
        points.extend(tr@v.co for v in me.vertices)
        for t in me.loop_triangles:
            faces.append(tuple(j+off for j in t.vertices));layers.append(lay)
            if t.area<1e-14:issues.append(lay+' has a degenerate face')
    assert len(points)>0 and faces,key
    sets=Groups(len(points))
    for a,b,c in faces:sets.connect(a,b);sets.connect(b,c)
    shells=[sets.root(t[0]) for t in faces]
    shell_names={s:layers[i] for i,s in enumerate(shells)}
    count=collections.Counter(shell_names.values())
    for k in data:data[k]['shells']=count[k]
    human=bool(count['Left hand']+count['Right hand'] or count['Sleeves'])
    garments={'Left hand':1,'Right hand':1,'Sleeves':2}
    if profile=='RT':garments['Trousers']=1
    if human:
        for lay,n in garments.items():
            if count[lay]!=n or data[lay]['euler']!=2*n:issues.append(f'{lay} must have {n} closed, connected anatomical surface(s)')
    grid=BVHTree.FromPolygons(points,faces,all_triangles=True)
    crossed=collections.Counter()
    for i,j in grid.overlap(grid):
        if i>=j:continue
        a,b=shells[i],shells[j]
        if a!=b:sets.connect(a,b)
        if a==b or (human and layers[i] in garments and layers[i]==layers[j]):
            if set(faces[i]).isdisjoint(faces[j]):crossed[layers[i]]+=1
    if crossed:issues.append('within-surface triangle crossings')
    assemblies=len({sets.root(s) for s in shell_names})
    if human and assemblies!=1:issues.append('disconnected figure component or prop')
    return dict(is_figure=human,triangles=len(faces),layers=data,contact_groups=assemblies,
                self_crossings=dict(crossed),failures=sorted(set(issues)))
roots=[o for o in bpy.context.scene.objects if o.get(prefix+'_code') and any(c.type=='MESH' for c in o.children)]
results={}
for o in roots:
    key=o[prefix+'_code']
    assert key not in results,key
    row=results[key]=asset(o)
    if row['failures']:print('FAIL',key,row['failures'],row['self_crossings'],row['contact_groups'],flush=True)
    if len(results)%100==0:print('Inspected',len(results),flush=True)
people=sum(r['is_figure'] for r in results.values())
bad={k:r['failures'] for k,r in results.items() if r['failures']}
warnings={k:r['contact_groups'] for k,r in results.items() if not r['is_figure'] and r['contact_groups']>1}
passed=len(results)==expected and people==cast and not bad
doc=dict(library=file,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),version=bpy.app.version_string,
    profile=profile,expected=expected,parts=len(results),figures=people,figures_expected=cast,passed=passed,
    triangles=sum(r['triangles'] for r in results.values()),failure_count=len(bad),failures=bad,
    notes='Disconnected prop groups include nested liquids, paired objects and loose weights. Inspect these separately. Intended joins between separate solids are not classified as self-intersections. Manual visual inspection remains necessary.',
    inspect_separate_props=warnings,items=results)
output.parent.mkdir(exist_ok=True,parents=True)
output.write_text(json.dumps(doc,indent=1,sort_keys=True))
print('FORM',profile,len(results),'figures',people,'need repair',len(bad),'prop groups to inspect',len(warnings),'passed',passed,flush=True)
if not passed:raise ValueError('Review the reported surface failures before packaging any models.')

