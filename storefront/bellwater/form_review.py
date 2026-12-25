"""Inspect indexed native surfaces, disassembly and deliberate failure samples."""
import sys,os,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from opened import *
from check_house import probes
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
    roots={o['bw_code']:o for o in native('Last-Turn') if o['bw_code']!=PAD}
    group={k:Audit(surfaces(o)) for k,o in roots.items()}
    pairs={}
    for k,first in group.items():
        assert not first.issues and not first.disconnected,(k,first.issues,first.disconnected)
    for i,(k,g) in enumerate(group.items()):
        for k2,h in list(group.items())[i+1:]:
            hits=g.collisions(h)
            if hits:pairs[k+' / '+k2]=dict(Counter(a[0]+' / '+b[0] for a,b in hits))
    expect={'Inez / Winder':{'Right hand / Crank'},
            'Robin / Line-out':{'Right hand / Branch grip','Left hand / Feed grip'},
            'Robin / Field-chest':{'Trousers / Gear chest'},'Winder / Line-out':{'Take-up reel / Hose'}}
    assert {k:set(v) for k,v in pairs.items()}==expect,pairs
    touched={}
    for name in ACTORS:
        g=group[name]
        touched[name]={a+' / '+b:len(v) for (a,b),v in g.hits.items()}
        for (a,b),rows in g.hits.items():
            if not ('hand' in a or 'hand' in b):continue
            assert 'Sleeves' in (a,b),(name,a,b)
        assert g.details['Footwear']['bad_edges']==0
    return dict(supported_pairs=pairs,layer_pairs=touched)
def forms():
    roots=native('Modules')
    records={};without={};wheel_marks={}
    prop_contacts={}
    for o in roots:
        key=o['bw_code']
        g=Audit(localdata(o))
        print('SHELL',key,len(g.single),len(g.fs),len(g.groups),g.issues,g.disconnected[:4],flush=True)
        assert not g.issues,(key,g.issues)
        assert len(g.groups)==(2 if key=='Boots' else 1),(key,len(g.groups),g.disconnected[:4])
        records[key]=g.report()
        if key in HOUSES:
            without[key]=q=probes(key,list(localdata(o)),True)
            assert not (q['missing_roof'] or q['missing_floor'] or q['misses'])
            assert all(v[0]==1 and not v[1] for v in q['layer_sets'].values())
            prop_contacts[key]={a+' / '+b:len(v) for (a,b),v in g.hits.items()
                                if a.startswith(('Room','Roof')) or b.startswith(('Room','Roof'))}
        if key in TRUCKS:
            c=Fit(TRUCKS[key])
            marks=wheel_marks[key]={}
            for child in o.children:
                name=child['bw_layer']
                if ' wheel ' not in name:continue
                marks[name]=list(round(x,6) for x in child.location)
                assert abs(child.location.z-.45)<1e-6
                assert abs(child.location.x-(0. if name.startswith('Front') else -c.wb))<1e-6
            assert len(marks)==4
    assert set(records)==set(PARTS)
    return dict(modules=records,disassembly=without,pivots=wheel_marks,furnishings=prop_contacts,
          contact_group_notes={'Boots':'Two separate unworn boots on the same floor.'})
if __name__=='__main__':
    result=dict(catalogue_sha256=sha(path_for('Modules')),negative_controls=controls(),interaction=clothing())
    result.update(forms())
    save_json('Native-surfaces.json',result)
    print('SURFACE CHECK',len(result['modules']),sum(x['shells'] for x in result['modules'].values()),flush=True)
