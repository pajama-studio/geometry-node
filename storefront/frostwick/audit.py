from pack import *
from html.parser import HTMLParser
from collections import Counter
import re,sys,subprocess,struct
package=O/'Frostwick-v1.0.0.zip';target=W/('extracted-'+sha(package)[:9]);t=target/'Frostwick'
with zipfile.ZipFile(package) as z:
    assert z.testzip() is None
    assert len(set(z.namelist()))==len(z.namelist())
    assert all(p.startswith('Frostwick/') and '..' not in p and '\\' not in p and '/.' not in p for p in z.namelist())
    z.extractall(target)
ps=files(t)
refs=list(csv.reader((t/'FILES.csv').open()))[1:]
assert sorted(refs)==sorted([[p.relative_to(t).as_posix(),str(p.stat().st_size),sha(p)] for p in ps if p.name!='FILES.csv'])
for p in ps:
    assert p.read_bytes()==(K/p.relative_to(t)).read_bytes()
    if p.suffix in ('.txt','.html','.js','.css','.csv','.py'):
        assert not re.search(r'[\u3400-\u9fff]|/Users/|[A-Za-z]:\\Users\\|file://',p.read_text()),p
    if p.suffix=='.glb':
        b=p.read_bytes();count=struct.unpack_from('<I',b,12)[0];js=json.loads(b[20:20+count])
        assert not re.search(r'[\u3400-\u9fff]|/Users/',json.dumps(js,ensure_ascii=False))
        assert all('uri' not in a for a in js['buffers']+js.get('images',[]))
        assert len(js.get('animations',[]))==(p.stem in names[:3])
class H(HTMLParser):
    links=[];ids=set();pics=0
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids
            self.ids.add(a['id'])
        if tag=='img':assert a.get('alt');self.pics+=1
        for k in ['href','src','poster','data-image']:
            if k in a:self.links.append(a[k])
h=H();h.feed((t/'START.html').read_text())
for ref in h.links:
    if ref.startswith('#'):assert ref[1:] in h.ids
    else:assert (t/ref).is_file() and (t/ref).stat().st_size>0,ref
for key in names:
    rows=list(csv.DictReader((t/'Plans'/(key+'.csv')).open()))
    assert len(rows)==D[key]['parts'] and sum(int(r['Triangles']) for r in rows)==D[key]['placed_triangles']
    assert Counter([r['Module'] for r in rows])==D[key]['placements']
for row in csv.DictReader((t/'Plans'/'Catalogue.csv').open()):assert (t/row['Path']).is_file() 
assert len(D['library'])==31 and len(list((t/'Guide/Parts').glob('*.png')))==31
for p in files(W/'first'/'Frostwick'):
    assert sha(p)==sha(t/p.relative_to(W/'first'/'Frostwick')),p
proof={}
for path in (W/'press').glob('*.json'):
    item=json.loads(path.read_text())
    assert item['scene_sha']==sha(t/'Scenes'/(item['source']+'.blend')),path
    assert item['render_sha']==sha(path.with_suffix('.png')),path
    proof[path.stem]=item
for i in range(15,18):
    name=f'{i}-Preset'
    proof[name]=dict(sha=sha(W/'press'/(name+'.png')),generator=sha(t/'Add-on/frostwick.py'),recipe=i-13)
write(V/'Gallery.json',json.dumps(proof,indent=1))
for report in ['itch','Gumroad']:
    doc=H();doc.links=[]
    txt=(L/(report+'.html')).read_text()
    doc.feed(txt)
    assert not re.search(r'[\u3400-\u9fff]|/Users/',txt)
    for ref in doc.links: assert (L/ref).is_file(),ref
frames=int(subprocess.check_output(['ffprobe','-loglevel','error','-select_streams','v:0','-show_entries','stream=nb_frames','-of','csv=p=0',str(L/'Media/Birdsong.mp4')]))
assert frames==64
subprocess.run(['node','--check',t/'Guide/guide.js'],check=True)
summary=dict(archive=package.name,bytes=package.stat().st_size,sha256=sha(package),entry_count=len(ps),manifest=len(refs),matches_original_files=True,verified_references=len(h.links),linked_images=h.pics,preview_frames=frames,file_counts=Counter(p.suffix for p in ps))
write(V/'Package.json',json.dumps(summary,indent=2))
print(json.dumps(summary))
