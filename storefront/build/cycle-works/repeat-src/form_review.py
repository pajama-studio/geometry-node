"""Inspect indexed native surfaces, disassembly and deliberate failure samples."""
import sys,os,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verify import *
from test_cast import surfaces
def controls():
    rejects=[]
    clean()
    def broken(kind,b):
        meshes=anchored(b,kind)
        g=Audit(rawdata(meshes))
        assert g.issues or g.disconnected,(kind,g.report())
        rejects.append([kind,g.issues,g.disconnected])
    b=Builder()
    b.geometry('Brass',[(0,0,0),(1,0,0),(0,1,0)],[(0,1,2)])
    broken('Missing faces',b)
    b=Builder()
    b.pipe('RedLight',[(-.22,0,.0),(.22,0,.38),(-.22,0,.38),(.22,0,.0)],.021,12)
    broken('Folded closed tube',b)
    assert any('surface crossing' in x for x in rejects[-1][1])
    b=Builder()
    b.box('Clay',0,0,.075,.13,.13,.15)
    b.oval('Brass',0,0,.23,.017,.017,.017)
    broken('Floating badge',b)
    assert rejects[-1][-1]
    return rejects
def clothing():
    roots={o.get('wh_code'):o for o in load_native('First-Ring',ROOT)}
    group={k:Audit(surfaces(roots[k])) for k in (SERVICE,STAND,SEATCODE,RATCHET,MAE,OTIS)}
    pairs={}
    for k,first in group.items():
        assert not first.issues and not first.disconnected,(k,first.issues,first.disconnected)
    for i,(k,g) in enumerate(group.items()):
        for k2,h in list(group.items())[i+1:]:
            hits=g.collisions(h)
            if hits:pairs[k+' / '+k2]=dict(Counter(a[0]+' / '+b[0] for a,b in hits))
    expect={SERVICE+' / '+STAND:'Saddle / Jaw',SERVICE+' / '+RATCHET:'Drive / Socket',
        SERVICE+' / '+MAE:'Bell / Right hand',SERVICE+' / '+OTIS:'Rear guard / Left hand',
        SEATCODE+' / '+OTIS:'Seat / Trousers',RATCHET+' / '+OTIS:'Handle / Right hand'}
    assert set(pairs)==set(expect)
    assert all(list(pairs[k])==[s] for k,s in expect.items()),pairs
    touched={}
    for name in ACTORS:
        g=group[name]
        touched[name]={a+' / '+b:len(v) for (a,b),v in g.hits.items()}
        for (a,b),rows in g.hits.items():
            if not ('hand' in a or 'hand' in b):continue
            assert 'Sleeves' in (a,b) or (name==MAE and set((a,b))=={'Left hand','Face'}),(name,a,b)
        assert not any('Hair and headwear' in (a,b) and 'hand' in a+b for a,b in g.hits)
        assert g.details['Footwear']['bad_edges']==0
    return dict(supported_pairs=pairs,layer_pairs=touched,shop_worn_copy=group[SERVICE].report())
def forms():
    roots=load_native('Modules',ROOT)
    records={};without={};wheel_marks={}
    prop_contacts={}
    for o in roots:
        key=o['wh_code']
        g=Audit(localdata(o))
        assert not g.issues,(key,g.issues)
        assert len(g.groups)==(2 if key in ('Loop-pair','Bike-stencil') else 1),(key,len(g.groups),g.disconnected[:4])
        records[key]=g.report()
        if key in HOUSES or key==SHED:
            without[key]={}
            prop_contacts[key]={a+' / '+b:len(v) for (a,b),v in g.hits.items()
                                if a.startswith(('Room','Roof')) or b.startswith(('Room','Roof'))}
            for label,disabled in [('Open roof',('Roof · ',)),('Unfurnished',('Room · ',)),('Empty shell',('Room · ','Roof · '))]:
                f=Audit((name,m,tr) for name,m,tr in localdata(o) if not name.startswith(disabled))
                without[key][label]=dict(groups=len(f.groups),unseated=f.disconnected,issues=f.issues)
                print('LAYERS',key,label,len(f.groups),f.disconnected[:4],f.issues[:2],flush=True)
                assert len(f.groups)==1 and not f.issues,(key,label,f.disconnected,f.issues)
        if key in BIKES:
            c=Fit(BIKES[key])
            wheel_marks[key]={}
            for name in ('Rear wheel','Front wheel','Crankset'):
                pivot=Vector(c.origins[name])
                p=next(ch for ch in o.children if ch.get('wh_layer')==name)
                assert (p.location-pivot).length<.000001
                wheel_marks[key][name]=list(round(x,6) for x in p.location)
        print('SHELL',key,len(g.single),len(g.fs),len(g.groups),flush=True)
    assert len(records)==len(PARTS)
    return dict(modules=records,disassembly=without,pivots=wheel_marks,furnishings=prop_contacts,
          contact_group_notes={'Loop-pair':'Two parallel straightaways cut for the opposing sides of the test track.',
          'Bike-stencil':'Two painted islands, the cycle symbol and its pointing chevron.'})
def expand():
    clean()
    with bpy.data.libraries.load(str(ROOT/'Scenes'/'Modules.blend'),link=False,assets_only=True) as (src,dst):
        dst.collections=['WH | '+k for k in ('Loop-end','Loop-pair','Cycle-lane')]
    orig={g.name[5:]:next(o for o in g.objects if o.get('wh_code')) for g in dst.collections}
    def measured(plan):
        group=col('Rearrange')
        placed=[]
        for p in plan:
            r=orig[p.code]
            n=r.copy();n.location=(p.x,p.y,p.z);heading(n,p.code,p.yaw)
            group.objects.link(n)
            placed.append(n)
            for c in r.children:
                child=c.copy();child.parent=n;group.objects.link(child)
        ctx.view_layer.update()
        return Measured(placed)
    rows=[]
    for length in (0,1,4):
        count=0
        extra=length*3
        items=[at_site('Loop-end',0,0)]+[at_site('Loop-pair',6+3*i,0) for i in range(length)]+[at_site('Loop-end',6+extra,0,180)]
        m=measured(items)
        assert not list(conflicts(m,items))
        t=m.pick(range(len(items)))
        heights=[]
        def sample(x,y):
            hit=t.ray_cast((x,y,.045),(0,0,-1),.1)[0]
            assert hit,(length,x,y)
            heights.append(hit.z)
        for a in np.linspace(-pi/2,pi/2,87):
            for x,s in [(6,-1),(6+extra,1)]:
                for width in (LANE-.78,LANE,LANE+.78):sample(x+width*cos(a)*s,4.5+width*sin(a))
        for x in np.linspace(6,6+extra,1+length*96):
            for j in (-1,1):
                for d in (-.78,0,.78):sample(x,4.5+LANE*j+d)
        for i in range(length+1):
            for j in (-1,1):
                for delta in (-.00033,.00033):sample(6+i*3+delta,4.5+LANE*j)
        assert min(heights)>.0077 and max(heights)<.0102
        rows.append(dict(straight_pieces=length,nominal_plot_m=[12+extra,9],samples=len(heights),max_z=max(heights),min_z=min(heights)))
    line=[at_site('Cycle-lane',0,y,90) for y in (0,3,6)]
    l=measured(line);assert not list(conflicts(l,line))
    t=l.pick(range(len(line)))
    for x in (1.,1.5,2.):
        for y in np.arange(.003,9,.023):
            loc=t.ray_cast((x,y,.051),(0,0,-1),.1)[0]
            assert loc and .0077<loc.z<.0102
    return dict(test_track=rows,northbound_strip_m=9,rotated_tiles=3)
if __name__=='__main__':
    result=dict(catalogue_sha256=sha(ROOT/'Scenes'/'Modules.blend'),negative_controls=controls(),interaction=clothing())
    result.update(forms())
    result['additional_assemblies']=expand()
    (CHECK/'Native-surfaces.json').write_text(json.dumps(result,indent=1))
    print('SURFACE CHECK',len(result['modules']),sum(x['shells'] for x in result['modules'].values()),flush=True)

