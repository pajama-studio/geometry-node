"""Build the standalone, licensed duet pack from verified original cast bytes and actual Blender renders."""
from pathlib import Path
import os,sys,json,hashlib,gzip,base64,shutil,html,re,zipfile,subprocess
from html.parser import HTMLParser
src=Path(__file__).resolve().parent
qa=Path(os.environ['QA'])
work=Path(os.environ['DW'])
root=qa.parent/'Duet-Examples'
shared=Path(os.environ['PAIR'])/'Duets'
buyers=Path(os.environ['TW'])/'Readback/Town-at-Work'
roster=json.loads((buyers/'Catalogue.json').read_text())['roles']
exports=json.loads((qa/'Exports.json').read_text())
scenes=exports['cases'][:16]
native=json.loads((qa/'Native.json').read_text())
out=root.parent/'Town-at-Work-Duets-v1.0.0.zip'
top='Town-at-Work-Duets'
readback=work/'Unpacked'
def sha(x):
    if isinstance(x,Path):x=x.read_bytes()
    return hashlib.sha256(x).hexdigest()
def tag(n):return 'People/%03d.js'%n
def model(n):return (buyers/roster[n-1]['model']).read_bytes()
def decode(n,content):
    prefix='LocalCast.accept(%d,"'%n
    assert content.startswith(prefix)and content.endswith('");\n')
    return gzip.decompress(base64.b64decode(content[len(prefix):-4],validate=True))
def people():
    (root/'People').mkdir(exist_ok=True)
    for i,r in enumerate(roster,1):
        file=root/tag(i)
        b=model(i)
        assert sha(b)==r['sha256']
        if file.exists()and decode(i,file.read_text())==b:continue
        block=base64.b64encode(gzip.compress(b,compresslevel=8,mtime=0)).decode('ascii')
        file.write_text('LocalCast.accept(%d,"%s");\n'%(i,block))
        assert decode(i,file.read_text())==b
        if i%10==0:print('PEOPLE',i,flush=True)
def pictures():
    (root/'Stills').mkdir(exist_ok=True)
    data=[]
    for i,case in enumerate(scenes,1):
        k='Duet-%02d'%i
        path=work/'previews'/(k+'.png')
        log=json.loads(path.with_suffix('.json').read_text())
        assert log['source']==native['sha256']==sha(root/'Duets.blend')
        assert log['sha256']==sha(path)
        dst=root/'Stills'/(k+'.jpg')
        data.append(dict(input=str(path),name=str(dst)))
    js="""const sharp=require('sharp'),files=JSON.parse(process.argv[1]);(async()=>{for(const f of files){
        const meta=await sharp(f.input).metadata();if(meta.width!==1280||meta.height!==896)throw Error(f.input);
        await sharp(f.input).jpeg({quality:94,chromaSubsampling:'4:4:4',mozjpeg:true}).toFile(f.name);
      }})().catch(e=>{console.error(e);process.exitCode=1})"""
    subprocess.run(['node','-e',js,json.dumps(data)],check=True)
def index():
    for f in ('Assemble.js','Cast.js','Duets.css','Duets.js','Motion.js','Stage.js','GPL-3.0-or-later.txt'):
        shutil.copyfile(shared/f,root/f)
    for a,b in [('Library.js','Library.js'),('Album.txt','Notes.txt'),('Rights.txt','ART-LICENCE.txt'),('Supplement.css','Supplement.css')]:
        shutil.copyfile(src/a,root/b)
    cards=[]
    for i,row in enumerate(scenes,1):
        assert sha(root/row['name'])==row['sha256']
        a,b=[roster[row[key]-1]for key in ('left','right')]
        still='Stills/Duet-%02d.jpg'%i
        meta=json.loads((work/'previews'/('Duet-%02d.json'%i)).read_text())
        pic=html.escape(a['job']+' and '+b['job'])
        actors=html.escape(a['person']+' & '+b['person'])
        title=html.escape(row['title'])
        cards.append(f"""<article>
<button type="button" data-pair="{i-1}" title="Rehearse {title}"><img width="1280" height="896" id="shot-{i-1}" src="{still}" alt="{pic}">
<span class="tag">{i:02d} &nbsp; / &nbsp; {actors}</span><strong>{title}</strong></button>
<p>{pic}</p><div class="links"><a href="{row['name']}" download>GLB ↓</a><a href="{still}">Still · {meta['frame']:02d}</a></div></article>""")
    s=(src/'Duets.html').read_text()
    def change(x,y):
        nonlocal s
        assert s.count(x)==1,x
        s=s.replace(x,y)
    def block(a,b,value):
        nonlocal s
        x=s.index(a);y=s.index(b,x)
        s=s[:x]+value+s[y:]
    change('<link rel="stylesheet" href="Duets.css">','<link rel="stylesheet" href="Duets.css">\n<link rel="stylesheet" href="Supplement.css">')
    change('<script src="Duets.js" defer>', '<script src="Library.js" defer></script>\n<script src="Duets.js" defer>')
    change('href="../Index.html" id="return">← All 100 performances','href="#scenes" id="return">16 scenes &amp; files ↓')
    change('Duets &nbsp; / &nbsp; Two characters in four seconds','Duets &nbsp; / &nbsp; Cast any two of 100')
    change('<button id="films" aria-pressed="true">Film strips</button><button id="model" disabled aria-pressed="false">3D stage</button>',
        '<button id="films" hidden></button><button id="model" disabled aria-pressed="true">3D stage</button><a id="paper" href="Stills/Duet-01.jpg">Studio still</a>')
    change('Original camera angles','Local 3D preview')
    block('<div class="window">','<div id="stage"','''<img id="fallback" src="Stills/Duet-01.jpg" width="1280" height="896" alt="The chef and the dancer">
<p id="wait" role="status">Setting up the pair…</p>
</div>
''')
    change('<span class="slug" id="namea"></span><span class="slug b" id="nameb"></span>','<span hidden id="namea"></span><span hidden id="nameb"></span>')
    block('<p id="how">','<p id="status"', '''<p id="how">The 3D stage reads the two selected characters from this folder. Try an earlier cue, swap places or follow a hand in close-up.</p>
<p id="headnote"></p>
''')
    change('<button id="save" class="primary" disabled>Save animated GLB ↓</button>', '''<button id="save" class="primary" disabled>Save animated GLB ↓</button>
<div id="direct">
<p class="tag">Editable in Blender</p>
<a href="Duets.blend" download>Open the 16 scene setups ↓</a>
<p class="quick">Use the Scene menu to switch between 16 pairs with control rigs. Press Space to play. Open START HERE in the Text Editor for timing instructions.</p>
</div>''')
    change('<details>','''<section id="scenes"><div class="sub"><h2>Sixteen ways to begin</h2><a href="#title">Back to stage ↑</a></div>
<p class="intro">Select a picture to rehearse the scene. Each thumbnail is a still from the supplied Blender file. The GLBs below keep the original timing. Save from the 3D stage to keep your changes.</p>
<div id="scene-grid">'''+'\n'.join(cards)+'''</div></section>
<details>''')
    block('<p><strong>Film strips</strong>','<p><strong>Timing</strong>', '''<p><strong>Choose a pair.</strong> The two menus include all 100 characters. Each actor keeps their own performance. Scene titles and descriptions suggest stories you could stage. Scenery, passing animals and sounds are imagined. Faces are fixed. There is no automatic gaze or contact matching.</p>
''')
    change('The walk and Blender controls stay in the original pack.','The 16 native examples keep their Blender controls. The original pack has all 100 native rigs and the separate walks.')
    change('Models and exported art follow the original art licence.', 'Models and exported art follow the <a href="ART-LICENCE.txt">art licence</a>.')
    change('See the <a href="Notes.txt">offline notes</a>.','See the <a href="Notes.txt">offline notes</a> and <a href="SHA256SUMS.txt">checksums</a>.')
    (root/'START.html').write_text(s)
class Site(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs=[];self.anchors=[];self.ids=set()
    def handle_starttag(self,t,attrs):
        d=dict(attrs)
        if 'id'in d:
            assert d['id']not in self.ids
            self.ids.add(d['id'])
        for f in ['src','href']:
            if not d.get(f):continue
            value=d[f]
            if value.startswith('#'):self.anchors.append(value[1:]);continue
            assert not value.startswith(('/','..'))and ':'not in value
            self.refs.append(value)
def inspect_tree(dir):
    paths=[p for p in sorted(dir.rglob('*'))if p.is_file()]
    expected=['Duets.blend','ART-LICENCE.txt','Notes.txt','GPL-3.0-or-later.txt','SHA256SUMS.txt','START.html','Duets.css','Supplement.css','Assemble.js','Motion.js','Stage.js','Duets.js','Cast.js','Library.js']
    expected+=[tag(i)for i in range(1,101)]+[row['name']for row in scenes]+['Stills/Duet-%02d.jpg'%i for i in range(1,17)]
    assert sorted(str(f.relative_to(dir))for f in paths)==sorted(expected)and len(paths)==146
    site=Site();site.feed((dir/'START.html').read_text());site.close()
    assert all(ref in expected for ref in site.refs)and set(site.anchors)<=site.ids
    assert set(expected)==set(site.refs)|{'START.html'}|{tag(i)for i in range(1,101)}
    for i in range(1,101):assert sha(decode(i,(dir/tag(i)).read_text()))==roster[i-1]['sha256']
    assert sha(dir/'Duets.blend')==native['sha256']
    if sys.version_info>=(3,14):
        from compression import zstd
        with zstd.open(dir/'Duets.blend')as f:data=f.read()
        assert not any(s in data for s in [b'/Users/',b'.codex/',b'/private/var/',b'@gmail.com',b'Readback/'])
    for row in scenes:assert sha(dir/row['name'])==row['sha256']
    for f in paths:
        if f.suffix in ['.js','.txt','.html','.css']and f.parent.name!='People':
            assert not re.search(r'[\u3400-\u9fff]|/Users/|/private/var|/home/|@gmail\.com',f.read_text()),f.name
    return dict(files=len(paths),links=len(site.refs),anchors=len(site.anchors),characters=100,animated_glb=16,scenes=16)
def pack():
    current=sorted(p for p in root.rglob('*')if p.is_file()and p.name!='SHA256SUMS.txt')
    with (root/'SHA256SUMS.txt').open('w')as f:
        for p in current:f.write(sha(p)+'  '+str(p.relative_to(root))+'\n')
    assert json.loads((qa/'Direct.json').read_text())['source']==native['sha256']
    results=inspect_tree(root)
    with zipfile.ZipFile(out,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=7)as z:
        for p in current+[root/'SHA256SUMS.txt']:
            z.write(p,top+'/'+str(p.relative_to(root)),compress_type=zipfile.ZIP_STORED if p.suffix in ('.jpg','.blend')else zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(out)as z:
        assert len(z.namelist())==146 and len(set(z.namelist()))==146 and not z.testzip()
        z.extractall(readback)
    folder=readback/top
    assert inspect_tree(folder)==results
    for p in current+[root/'SHA256SUMS.txt']:assert (folder/p.relative_to(root)).read_bytes()==p.read_bytes()
    (out.parent/(out.name+'.sha256')).write_text(sha(out)+'  '+out.name+'\n')
    results.update(sha256=sha(out),archive=out.name,bytes=out.stat().st_size,crc='PASS',engines='No engine-specific claim')
    (qa/'Pack.json').write_text(json.dumps(results,indent=1))
    print('PASS',results)
if __name__=='__main__':
    for key in sys.argv[1:]:{'pictures':pictures,'people':people,'index':index,'pack':pack}[key]()

