"""Rebuild the 400 modules, 13 layouts and tool data in isolation from a copy of the production source."""
from finish import source_files
from atlas import *
from pathlib import Path
import sys,subprocess,hashlib
EXACT=('world_bounds_m','parts','mesh_count','stored_meshes','placed_triangles','stored_triangles','placements')
def rebuild(blender):
    build=read('Build')
    work=WORK/'Regeneration'
    source=work/'Source'
    scratch=work/'Scratch'
    dest=work/'Release'
    work.mkdir(exist_ok=False)
    source.mkdir();scratch.mkdir()
    for p in source_files():
        shutil.copyfile(p,source/p.name)
    shutil.copytree(WORK/'icons',scratch/'icons')
    assert len(list((scratch/'icons').glob('*.png')))==400
    (scratch/'.lakeside-life-1').write_text(str(dest.resolve())+'\n')
    subprocess.run([sys.executable,str(source/'rebuild.py'),'--work',str(scratch),'--out',str(dest),
        '--blender',blender,'--threads','3','--begin','models','--end','atlas'],check=True,cwd=source)
    return audit(dest,source)
def audit(dest,source):
    alt=dest/'Lakeside-Life'
    book=read('Build')
    trial=json.loads((dest/'Verification/Build.json').read_text())
    assert trial['keys']==book['keys'] and len(trial['keys'])==13
    assert set(trial['library'])==set(book['library'])
    def compare(a,b,ignore):
        return {k:v for k,v in a.items() if k not in ignore}=={k:v for k,v in b.items() if k not in ignore}
    for name,row in book['library'].items():
        assert compare(row,trial['library'][name],{'bytes'}),name
    for key in book['keys']:
        assert all(book[key][prop]==trial[key][prop] for prop in EXACT),key
    assert read('Recipes')==json.loads((dest/'Verification/Recipes.json').read_text())
    match=0
    for q in sorted(alt.rglob('*.glb')):
        if hashfile(q)==hashfile(KIT/q.relative_to(alt)):match+=1
    locations=0
    for key in book['keys']:
        q=book['path'][key]+'.csv'
        assert hashfile(alt/q)==hashfile(KIT/q),q
        locations+=1
    panel=hashfile(alt/'Add-on/lakeside_life.py')==hashfile(KIT/'Add-on/lakeside_life.py')
    total=len(list(alt.rglob('*.glb')))
    assert total==413 and locations==13
    snapshot={p.name:hashfile(p) for p in sorted(source.iterdir()) if p.is_file()}
    report=dict(matched_parts=len(trial['library']),matched_scenes=locations,all_plan_csv_match=True,recipes_match=True,
       catalogue_icons_reused=400,glb_bytes_match=match,glbs=total,blender_panel_bytes_match=panel,
       stages=['models','tools','atlas'],source_sha256=snapshot)
    print('Isolated regeneration', {k:v for k,v in report.items() if k!='source_sha256'},flush=True)
    save('Regeneration',report)
if __name__=='__main__':
    if sys.argv[1:]==['--audit']:
        audit(WORK/'Regeneration/Release',WORK/'Regeneration/Source')
    else:rebuild(sys.argv[1])
