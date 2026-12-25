"""Build, verify and read back a single offline acting study without publishing it."""
from pathlib import Path
from html.parser import HTMLParser
import os,shutil,hashlib,json,zipfile,sys,math,csv,re
from urllib.parse import urlparse,unquote
from PIL import Image
from master import stills
here=Path(__file__).resolve().parent
d=Path(os.environ['EDIR']);work=Path(os.environ['EWORK']);src=here.parent/'town-at-work'
kit=d/'One-More-Turn'
docs=d/'Verification';extract=work/'unpacked'
zipname=d/'One-More-Turn-v1.0.0.zip'
def digest(p):
    if isinstance(p,bytes):return hashlib.sha256(p).hexdigest()
    return hashlib.sha256(p.read_bytes()).hexdigest()
def read(name):return json.loads((docs/(name+'.json')).read_text())
class Verify(HTMLParser):
    def __init__(self,where):
        super().__init__()
        self.links=set();self.ids=set();self.hashes=set();self.where=where
    def handle_starttag(self,t,a):
        fields=dict(a)
        if 'id'in fields:
            assert fields['id']not in self.ids
            self.ids.add(fields['id'])
        for role in ['src','href','poster']:
            if not fields.get(role):continue
            rel=fields[role]
            if rel.startswith('#'):
                self.hashes.add(rel[1:]);continue
            target=urlparse(rel)
            assert not target.scheme and not target.netloc
            p=self.where/unquote(target.path)
            assert p.resolve().is_relative_to(self.where.resolve()) and p.is_file()and p.stat().st_size
            self.links.add(str(p.relative_to(self.where)))
            if p.suffix=='.jpg':
                with Image.open(p)as im:
                    assert im.size==(1440,810);im.verify()
def copy_file(a,b):
    b.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy2(a,b)
    assert digest(a)==digest(b)
def content():
    stills()
    copy_file(here/'Notes.txt',kit/'Pose-notes.txt')
    copy_file(here/'ART-LICENCE.txt',kit/'ART-LICENCE.txt')
    copy_file(src/'GPL-3.0-or-later.txt',kit/'SOFTWARE-GPL-3.0-or-later.txt')
    copy_file(here/'Player.js',kit/'Player.js')
    rel=read('Placement')
    rows=[]
    with (kit/'Positions.csv').open('w',newline='')as stream:
        out=csv.writer(stream)
        out.writerow(['File','Root','Blender X (m)','Blender Y (m)','Blender Z (m)','Blender turn Z (deg)','glTF X (m)','glTF Y (m)','glTF Z (m)','glTF turn Y (deg)','Deform joints','Action'])
        for k,v in rel.items():
            link='GLB/Cast-and-Set/'+k
            assert digest(kit/link)==v['sha256']
            x,y,z=[round(val,4)for val in v['translation_m_z_up']]
            assert not any(v['rotation_radians_xyz'][:2])
            a=round(math.degrees(v['rotation_radians_xyz'][2]))
            out.writerow([link,v['host'],x,y,z,a,x,z,-y,a,v['skin'],v['clip']])
            title=k.split('.')[0].replace('-',' ')
            bones=str(v['skin'])+' joints' if v['skin']else 'Wheel pivot'if v['clip']else 'Static'
            take=v['clip'] or 'The landing'
            rows.append(f'<tr><td><a download href="{link}">{title}</a></td><td>{bones}</td><td>{take}</td><td>{x:.3f}, {y:.3f}, {z:.3f} &nbsp; / &nbsp; {a}°</td></tr>')
    template=(here/'Guide.template.html').read_text()
    assert template.count('__TABLE__')==1
    (kit/'START.html').write_text(template.replace('__TABLE__','\n'.join(rows)))
    print('Guide',len(rows),'rows')
def check(folder):
    p=Verify(folder);p.feed((folder/'START.html').read_text());p.close()
    assert p.hashes<=p.ids
    paths={str(x.relative_to(folder)) for x in folder.rglob('*')if x.is_file()and not x.name.startswith('.')}
    assert paths==p.links|{'START.html'},paths^p.links
    assert len(paths)==24,len(paths)
    assert sum(x.endswith('.glb')for x in paths)==6
    for path in paths:
        f=folder/path
        assert not f.is_symlink()and f.stat().st_size and all(not s.startswith('.')for s in Path(path).parts)
        if f.suffix in ['.html','.csv','.js','.txt']:
            text=f.read_text()
            assert not re.search(r'[\u3400-\u9fff]|/Users/|\.codex|/private/var|@gmail\.com|file://|127\.0\.0\.1|localhost',text)
    return sorted(paths)
def take_models():
    # A fresh copy for the high-cost surface test. Every matching byte is required at final pack time.
    tmp=work/'model-check'
    inputs=[kit/'One-More-Turn.blend',*sorted((kit/'GLB').rglob('*.glb'))]
    assert len(inputs)==7
    for p in inputs:copy_file(p,tmp/p.relative_to(kit))
def pack():
    content()
    files=check(kit)
    cast=read('Performances');kitten=read('Biscuit')
    for rec in [cast,kitten,read('Interchange')]:assert rec['sha256']==digest(kit/'One-More-Turn.blend')
    for k in ['One-More-Turn','The-Landing']:
        film=read(k+'-Film')
        assert film['sha256']==digest(kit/film['path']) and film['source_sha256']==cast['sha256']and film['sound_sha256']==digest(kit/'Sound/One-More-Turn.wav')
    assert kitten['tested_frames']==217 and not kitten['faults']and len(kitten['contacts'])==10
    assert len(cast['tested'])==217 and all(not v['flags']for v in cast['actors'].values())
    for track in read('Foley')['tracks']:assert track['sha256']==digest(kit/'Sound'/track['file'])
    portable=read('Interchange')
    assert portable['frames']==217 and portable['max_error_mm']<.11
    for row in portable['files']:
        p,=list((kit/'GLB').rglob(row['file']))
        assert row['sha256']==digest(p) and digest(work/'model-check'/p.relative_to(kit))==digest(p)
    temporary=zipname.with_suffix('.stage')
    with zipfile.ZipFile(temporary,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=7)as z:
        for k in files:
            path=kit/k
            item=zipfile.ZipInfo(kit.name+'/'+k,(2026,12,16,1,0,0));item.external_attr=0o100644<<16
            item.compress_type=zipfile.ZIP_STORED if path.suffix in ['.mp4','.blend','.jpg']else zipfile.ZIP_DEFLATED
            z.writestr(item,path.read_bytes())
    report={}
    with zipfile.ZipFile(temporary)as z:
        assert len(set(z.namelist()))==len(z.namelist())==len(files) and z.testzip()is None
        for k in files:
            name=kit.name+'/'+k;b=z.read(name);assert b==(kit/k).read_bytes()
            z.extract(name,extract)
            assert (extract/name).read_bytes()==b
            report[k]=dict(bytes=len(b),sha256=digest(b))
    assert check(extract/kit.name)==files
    temporary.replace(zipname)
    zipname.with_suffix('.zip.sha256').write_text(digest(zipname)+'  '+zipname.name+'\n')
    summary=dict(filename=zipname.name,bytes=zipname.stat().st_size,sha256=digest(zipname),files=len(files),links=len(files)-1,crc='PASS',contents=report)
    (docs/'Archive.json').write_text(json.dumps(summary,indent=2))
    print('Verified',summary['filename'],summary['bytes'],summary['files'])
if __name__=='__main__':
    for step in sys.argv[1:]or['pack']:
        {'models':take_models,'guide':content,'pack':pack}[step]()
