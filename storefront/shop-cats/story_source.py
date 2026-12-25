"""Assemble the private set archive. Never append its contents to the media-only export."""
from pathlib import Path
import ast,hashlib,os,json,zipfile,shutil
c=Path.cwd()
sg=Path(os.environ['SG'])
st=Path(os.environ['ST']);w=st.parent
s=sg/'Source';k=Path(os.environ['K']);out=Path(os.environ['OUT'])
v=sg/'Verification'
def digest(p):
    h=hashlib.sha256()
    with p.open('rb')as f:
        for b in iter(lambda:f.read(1<<20),b''):h.update(b)
    return h.hexdigest()
def place(src,dst):
    if not dst.is_file() or digest(src)!=digest(dst):
        dst.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(src,dst)
def prepare():
    todo={'stories.py','stories_check.py','story_pickups.py','story_macros.py','story_landing.py','story_preview.py'}
    found=set()
    while todo:
        fn=todo.pop()
        found.add(fn)
        for r in ast.walk(ast.parse((c/fn).read_text())):
            if isinstance(r,ast.ImportFrom) and r.module and (c/(r.module+'.py')).is_file() and r.module+'.py' not in found:todo.add(r.module+'.py')
    found.update(f.name for f in c.glob('story_*.cjs'))
    found.update(['stories.json','story_gallery.css','story_gallery.html','story_gallery.js','studio/mark.svg'])
    for fn in sorted(found):place(c/fn,s/'Code'/fn)
    rows=json.loads((c/'stories.json').read_text())
    cast=[];clips=set()
    for r in rows:
        shot=r['scene']
        place(st/'casts'/(shot+'.blend'),s/'Scenes'/(shot+'.blend'))
        data=json.loads((st/'qa'/(shot+'.json')).read_text())
        assert data['frames']==r['frames'] and not data['offscreen']
        assert set(r['model'].split(' & '))=={p['name']for p in data['players']}
        assert set(r['motion'].split(' / '))=={a for p in data['players']for a in p['action'].split(' + ')}
        clips.update(r['motion'].split(' / '));cast.extend(data['cast'])
    assert len(set(cast))==len(cast)==11
    for fn in ['mark.svg','Pajama.css','FONT-LICENCES.txt']:place(k/'Studio'/fn,s/'Inputs'/'Studio'/fn)
    for font in sorted((w/'temp').glob('*.ttf')):place(font,s/'Inputs'/'Fonts'/font.name)
    place(k/'Studio'/'FONT-LICENCES.txt',s/'Inputs'/'Fonts'/'FONT-LICENCES.txt')
    place(k/'ART-LICENCE.txt',s/'Inputs'/'ART-LICENCE.txt')
    place(k/'SOFTWARE-LICENCE.txt',s/'Inputs'/'SOFTWARE-LICENCE.txt')
    place(c/'story_run.sh',s/'render.sh')
    for src,dst in [('story_source.py','story_source.py'),('story_seal.py','story_seal.py'),('story_qa.py','story_qa.py')]:
        if (c/src).is_file():place(c/src,s/'Archive-tools'/dst)
    if (c/'story_build.md').is_file():place(c/'story_build.md',s/'README.md')
    fn=out/'Shop-Cats-v1.0.0.zip'
    h=digest(fn)
    assert fn.stat().st_size==876423989 and h=='ed239d41c9e27e0919ae70808ba1e582deba60e0e5615f2309c72c81ebecd3c9',(h,fn.stat().st_size)
    receipt=dict(retailArchive=fn.name,archiveBytes=fn.stat().st_size,sha256=h,sourceModels={},actions=sorted(clips),shots=len(rows))
    with zipfile.ZipFile(fn) as z:
        for cat in sorted(cast):
            rel='Blender/'+cat+'.blend'
            dh=hashlib.sha256(z.read('Shop-Cats/'+rel)).hexdigest()
            assert dh==digest(k/rel)
            place(k/rel,s/'Inputs'/rel)
            assert digest(s/'Inputs'/rel)==dh
            receipt['sourceModels'][cat]=dh
    (v/'Original-actors.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print('Verified original archive and',len(cast),'actors',len(clips),'actions',len(found),'source entries')
if __name__=='__main__':prepare()

