"""Finalize a local product. This module has no publication or account features."""
from pathlib import Path
import json,os,sys,csv,shutil,subprocess,re,hashlib,zipfile
from collections import Counter
from urllib.parse import unquote
from html.parser import HTMLParser
import listing,report,pack
from pack import O,V,W,K,Z,E,sha,han
SCRIPTS="""assimp_check.py ART-LICENCE.txt GPL-3.0-or-later.txt README.txt STUDIO-SOFTWARE.txt actors.py book.css build.py builder.html compare.py contacts.py district.py fittings.py form_review.py glb_audit.py goods.py ground.py guide.py hands.py houses.py icons.py inspection.py join.py library.js manual_join.py map_pick.py measure.py mechanics.py media.cjs model.frag model.vert outside.py pack.py photos.py pick.js sheet.cjs shells.py start-body.html studio.py sun.frag sun.vert tailoring.py test_cast.py test_generated.py test_install.py test_pages.cjs test_viewer.cjs tour.py tour_browser.cjs tour_movie.cjs town_lab.py typecase.py verify.py viewer.js web_data.py wheelhouse.py rebuild.py Gallery.tsv Listing-EN.md Seller-notes.md listing.py replay_check.py report.py review.html test_review.cjs REBUILD.md release.py""".split()
T=Path(__file__).resolve().parent
L=O/'Listing'
S=V/'Sources'
def snapshot():
    S.mkdir(exist_ok=True)
    assert len(SCRIPTS)==len(set(SCRIPTS))
    for name in SCRIPTS:
        p=T/name
        assert p.is_file() and '/' not in name
        if p.suffix=='.py':compile(p.read_text(),name,'exec')
        if p.suffix in ('.cjs','.js'):subprocess.run(['node','--check',str(p)],check=True)
        if p.resolve()!=(S/name).resolve():shutil.copyfile(p,S/name)
    assert {p.name for p in S.iterdir()}==set(SCRIPTS)
    (V/'Source-SHA256.txt').write_text(''.join(sha(S/n)+'  Sources/'+n+'\n' for n in sorted(SCRIPTS)))
def check_text():
    texts=('.html','.md','.csv','.tsv','.txt','.py','.css','.js','.frag','.vert','.json','.cjs')
    for path in O.rglob('*'):
        assert not path.is_symlink()
        if not path.is_file():continue
        assert not path.name.startswith('.') and '__pycache__' not in path.parts,path
        if path.suffix in texts:
            t=path.read_text()
            assert not han.search(t),path
            # Check real user paths without flagging generic defensive test strings in pack.py.
            assert not re.search(r'/Users/[A-Za-z0-9][a-zA-Z0-9_./-]*|/private/var/[a-zA-Z0-9]|[\w.\-]+@(?:gmail|hotmail)\.com',t,re.I),path
            if L in path.parents:
                assert '%%' not in t and 'file:///' not in t
                if path.name in ['Listing-EN.md','Product-body.html','Review.html']:
                    assert not any(s in t for s in ('Verification/','Sources/','@gmail','Seller-notes','drive.google','/Users/'))
                    assert all(s in t for s in ['US$5','80 reusable','86 GLBs','6 editable','personal and commercial','GPL-3.0-or-later','AI assisted','fixed poses'])
            if path.suffix=='.md':
                for ref in re.findall(r'\]\(([^)\n]+)\)',t):
                    if ref.startswith('https://'):continue
                    assert (path.parent/unquote(ref.split('#')[0])).exists(),(path,ref)
    assert set(f for f in O.iterdir() if not f.name.startswith('.'))=={L,V,Z,K}
    assert {f.suffix for f in (L/'Media').iterdir()}=={'.jpg','.png'}
    indexed=list(csv.DictReader((L/'Media-index.csv').open()))
    assert len(indexed)==30
    assert all(sha(L/r['Relative file'])==r['SHA-256'] for r in indexed)
    return len(indexed)
def summarize():
    thumb=V/'Sources'
    joined=(V/'Manual-GLB-streets.json').exists()
    clip=(V/'Tour.json').exists()
    a=report.read('Archive')
    assert sha(Z)==a['sha256'] and Z.stat().st_size==a['bytes']
    extra=dict(source_files=len(SCRIPTS),kit_version='1.0.0',product_number='006',buyer_archive=Z.name,buyer_sha256=a['sha256'],buyer_bytes=a['bytes'],
     buyer_entries=a['entries'],listing_images=check_text(),cross_product_tests=joined,seller_movie_verified=clip,delivery='Local files only',
     separate_record=(V/'Channels.md').exists(),independent_geometry_rebuild=(V/'Clean-rebuild.json').exists())
    groups={}
    for k,base in [('Buyer loose files',K),('Seller material',L),('Rebuild sources',S)]:
        fs=[p for p in base.rglob('*') if p.is_file()]
        groups[k]=dict(files=len(fs),bytes=sum(p.stat().st_size for p in fs))
    extra['groups']=groups
    (V/'Handoff.json').write_text(json.dumps(extra,indent=2)+'\n')
    out=V/'Delivery-SHA256.txt'
    files=sorted(f for f in O.rglob('*') if f.is_file() and f!=out)
    out.write_text(''.join(sha(f)+'  '+f.relative_to(O).as_posix()+'\n' for f in files))
    for line in out.read_text().splitlines():
        h,p=line.split('  ',1)
        assert sha(O/p)==h
    print('Delivered',len(files),'verified entries plus the checksum list.',flush=True)
    print(json.dumps(extra,indent=2))
if __name__=='__main__':
    assert O!=W and Z.is_file()
    pack.attest()
    if shutil.which('assimp'):
        subprocess.run([sys.executable,str(T/'assimp_check.py')],env={**os.environ,'WH_TEST_KIT':str(E)},check=True,cwd=T)
    snapshot()
    listing.make()
    subprocess.run(['node',str(T/'test_review.cjs')],check=True,cwd=T)
    report.run()
    summarize()

