"""Copy only the private, reproducible production sources. Nothing in this script modifies a buyer file."""
from pathlib import Path
import hashlib,os,subprocess,ast,sys,json,shutil,tempfile,re
D=Path(__file__).resolve().parents[1]
verification=Path(os.environ['SQA'])
reference=Path(os.environ['TX'])/'Verification'
approved=reference/'Source' if (reference/'Source').is_dir() else D/'town-at-work'
studio=Path(os.environ['TV'])/'Review/Source'
kitten=Path(os.environ['EDIR'])/'Verification/Source'
repair='cast_reel.py motion_cards.cjs make_reel.py complete_motion.py motion_index.html motion_index.py motion_paths.py motion_ui.cjs compare_performance.cjs QA.md'
duets='Album.txt Assemble.js Duets.css Duets.html Duets.js Library.js Motion.js Notes.txt README.md Rights.txt Stage.js Supplement.css album.py album_test.cjs bounds.py browser_test.cjs build.py check.py compare.cjs examples.py fallback.cjs native.py native_check.py sight.py verify.cjs'
encore='ART-LICENCE.txt Guide.template.html Notes.txt Player.js README.md biscuit.py bundle.py check.py contact.py film.py foley.py master.py play.py portable.py setting.py verify_glb.py viewcheck.cjs'
director='Director.txt First-steps.txt Licence.txt Performance-notes.txt Production.md README.md camera_check.py compile_director.py contacts.py direct_check.py exchange_soles.py foot_check.py full_steps.py gallery.css gallery.js half_steps.py install_test.py match.py media_check.py pack.py precision.py prepare.py preserve.py readback.py reel_camera.py retakes.cjs score_points.py sounds.py steps_chart.cjs story_camera.py story_list.py story_stage.py story_test.cjs studio.css studio.html studio.js studio_test.cjs take_two.py town_duets.template.py two_cards.cjs two_film.py report.py proof_index.py blocking.cjs proof_test.cjs nested.py'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def listing(src,directory):
    result={}
    for name in src.split():
        f=D/directory/name
        assert f.exists()and f.is_file() and not f.is_symlink(),f
        result[directory+'/'+name]=f
    return result
def validate(table):
    counts={'py':0,'js':0}
    for k,p in table.items():
        assert not p.is_symlink()and p.is_file()
        assert p.suffix in {'.txt','.cjs','.css','.js','.json','.py','.html','.md'},k
        s=p.read_text(encoding='utf-8-sig')
        assert not re.search(r'/Users/[a-zA-Z0-9_.-]+/|[\w.+-]+@gmail\.com',s),k
        if p.suffix=='.py':
            # The Director template contains unquoted injection markers.
            if p.name=='town_duets.template.py':
                s=(Path(os.environ['ARENA'])/'Director/town_duets.py').read_text()
                assert (D/'director/compile_director.py').exists()
            ast.parse(s,filename=k)
            compile(s,k,'exec')
            counts['py']+=1
        if p.suffix=='.json':json.loads(s)
        if p.suffix in {'.cjs','.js'}:
            subprocess.run(['node','--check',str(p)],check=True,capture_output=False)
            counts['js']+=1
    return counts
def snapshot(target,table):
    counts=validate(table)
    records={k:sha(p)for k,p in sorted(table.items())}
    expected=''.join(h+'  '+k+'\n'for k,h in records.items())
    if target.exists():
        assert not target.is_symlink()
        assert (target/'Source.sha256').read_text()==expected,'Existing snapshot differs. Use a new output directory.'
    else:
        target.parent.mkdir(parents=True,exist_ok=True)
        with tempfile.TemporaryDirectory(dir=target.parent,prefix='validated-')as tmp:
            tmp=Path(tmp)/'Source'
            for k,p in table.items():
                dest=tmp/k
                dest.parent.mkdir(exist_ok=True,parents=True)
                shutil.copyfile(p,dest)
                assert sha(dest)==records[k]
            (tmp/'Source.sha256').write_text(expected)
            tmp.rename(target)
    fs=[f for f in target.rglob('*')if f.is_file()and f.name!='.DS_Store']
    assert len(fs)==len(records)+1 and not any(p.is_symlink()for p in target.rglob('*'))
    verify=subprocess.run(['shasum','-a','256','-c','Source.sha256'],cwd=target,capture_output=True,text=True,check=True)
    assert verify.stdout.count(': OK')==len(table)
    return dict(files=len(records),bytes=sum(f.stat().st_size for f in fs),sha256=sha(target/'Source.sha256'),syntax=counts,checked=True)
def main():
    original={}
    for f in approved.iterdir():
        if f.name.startswith('.')or not f.is_file():continue
        assert sha(f)==sha(D/'town-at-work'/f.name)
        original['town-at-work/'+f.name]=f
    assert len(original)==72
    k=original|listing(encore,'encore')
    if 'encore' in sys.argv:
        print(snapshot(kitten,k))
        return
    inputs=k|listing(repair,'repair')|listing(duets,'duets')|listing(director,'director')
    inputs.update({'README.md':D/'director/Production.md','AGENTS.md':D/'AGENTS.md','reference/Unpacked-scenes.json':reference/'Unpacked-scenes.json'})
    if 'test' in sys.argv:
        print('PRIVATE SOURCE',len(inputs),validate(inputs))
        return
    proof=dict(original_files=72,encore=snapshot(kitten,k),production=snapshot(studio,inputs))
    (verification/'Source.json').write_text(json.dumps(proof,indent=1))
    print(proof)
if __name__=='__main__':main()

