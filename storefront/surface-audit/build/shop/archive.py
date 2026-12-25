"""Seal the buyer folder, then inspect a fresh, byte-matched extraction."""
from craft import *
import zstandard,shutil,zipfile,csv,io,gzip,base64,struct,re,tempfile,collections
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
from xml.etree import ElementTree
from PIL import Image
sha=lambda b:hashlib.sha256(b).hexdigest()
ART=OUT/'Boardwalk-v1.0.0.zip'
CHECK=W/'verify'
def content(root):
 files={f.relative_to(root).as_posix():f for f in sorted(root.rglob('*')) if f.is_file() and not any(part.startswith('.') for part in f.relative_to(root).parts)}
 assert all(not f.is_symlink() for f in files.values())
 return files
class LinkCheck(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.anchors=set();self.language=False
 def handle_starttag(self,k,attrs):
  d=dict(attrs)
  if 'id' in d:
   assert d['id'] not in self.anchors
   self.anchors.add(d['id'])
  if k=='html':self.language=d.get('lang')=='en'
  if k=='img':assert d.get('alt')
  for attr in ('src','href','poster'):
   if d.get(attr) and d[attr]!='#':self.links.append(d[attr])
def inspect(root,files):
 counts=collections.Counter(f.suffix for f in files.values())
 assert counts=={'.webp':412,'.svg':300,'.js':103,'.glb':102,'.txt':6,'.css':3,'.blend':3,'.html':2,'.csv':1},counts
 report={'files':len(files),'extensions':counts,'bytes':sum(f.stat().st_size for f in files.values()),'blend':{},'plate_links':0}
 assert (root/'Files.txt').read_text().splitlines()==sorted(files)
 records=json.loads((root/'Guide/Catalog.js').read_text().split('=',1)[1].strip()[:-1])
 stencils=json.loads((root/'Guide/Stencils.js').read_text().split('=',1)[1].strip()[:-1])
 assert stencils['CSV'].encode()==(root/'Board-index.csv').read_bytes()
 index=list(csv.DictReader(io.StringIO(stencils['CSV'])))
 assert len(records)==100==len(index)==len({q['note'] for q in records})
 assert len(set(q['cut'] for q in records))==20 and len(set(q['use'] for q in records))==8
 assert len({(q['L'],q['W'],q['span']) for q in records})==100
 assert len({sha((root/'Artwork'/q['slug']/'Print.svg').read_bytes()) for q in records})==100
 assert len({sha((root/'Artwork'/q['slug']/'Registration.svg').read_bytes()) for q in records})==100
 assert all(len([z for z in records if z['cut']==q['cut']])==5 for q in records)
 artwork_hashes=set();board_hashes=set();shape_signatures=set()
 for i,(q,row) in enumerate(zip(records,index),1):
  ident=q['id'];assert ident==row['ID']==f'{i:03}'
  assert row['GLB']==q['file'] and int(row['Triangles'])==q['tri']
  data=files[q['file']].read_bytes()
  assert q['sha']==row['SHA-256']==sha(data) and q['bytes']==len(data)==int(row['Bytes'])
  cache=files['Guide/Cache/'+ident+'.js'].read_text().split('"')
  assert ident==cache[1] and data==gzip.decompress(base64.b64decode(cache[3],validate=True))
  for file in ['tile','print','grip','edge']:assert f'Guide/Views/{ident}-{file}.webp' in files
  art=root/'Artwork'/q['slug']
  assert stencils[ident]==[(art/'Registration.svg').read_text(),(art/'Print.svg').read_text()]
  assert (art/'Registration.svg').read_text().split('id="Ink_boundary_and_holes"',1)[1].split('</g>')[0].count('M')==9+(2 if q['gear']=='Through' else 0)
  size=struct.unpack_from('<I',data,12)[0];g=json.loads(data[20:20+size])
  assert len(g['images'])==2 and len(g['nodes'])==len(q['pieces'])+1
  assert all('uri' not in z for z in g['buffers']+g['images'])
  def binary(id):
   r=g['bufferViews'][id];base=28+size+r.get('byteOffset',0);return data[base:base+r['byteLength']]
  art_view=next(z for z in g['images'] if z['name'].startswith('Print-'))
  artwork_hashes.add(sha(binary(art_view['bufferView'])))
  deck=next(n for n in g['nodes'] if n.get('extras',{}).get('Part')=='Deck')
  prim=g['meshes'][deck['mesh']]['primitives']
  u=next(n for n in prim if g['materials'][n['material']]['name']=='BW | '+q['bot'])
  raw=binary(g['accessors'][u['attributes']['POSITION']]['bufferView'])
  board_hashes.add(sha(raw))
  # Axis-normalised deck points exclude translation and scale-only variations.
  import numpy as np
  pts=np.frombuffer(raw,dtype='<f').astype('f8').reshape(-1,3)
  a=(pts-pts.min(axis=0))/np.maximum(np.ptp(pts,axis=0),1e-8);a=np.unique(np.round(a*10000).astype('<i4'),axis=0)
  shape_signatures.add(sha(a.tobytes()))
 report.update(print_images=len(artwork_hashes),deck_positions=len(board_hashes),normalised_deck_signatures=len(shape_signatures),variants=len(records),matched_cache=100,svg_sheets=300)
 assert len(artwork_hashes)==len(board_hashes)==len(shape_signatures)==100
 links={};files_seen=0
 for path,f in files.items():
  assert re.match(r'^[a-zA-Z0-9._/ -]+$',path),path
  b=f.read_bytes()
  if f.suffix=='.blend':
   b=zstandard.ZstdDecompressor().stream_reader(io.BytesIO(b),read_across_frames=True).read()
   report['blend'][path]=len(b)
   assert b.startswith(b'BLENDER')
  elif f.suffix=='.glb':b=b[20:20+int.from_bytes(b[12:16],'little')]
  for piece in (b'/Users/',b'/home/',b'.codex',b'@gmail.com',b'/var/folders/',b'/private/tmp/',b'file:///',b'://drive.google.com',b'localhost:',b'127.0.0.1:'):
   assert piece not in b,(path,piece)
  if f.suffix=='.webp':
   with Image.open(f) as pix:pix.load();assert min(pix.size)>48
  if f.suffix in ('.glb','.js','.txt','.html','.css','.svg','.csv'):
   t=b.decode('utf8')
   assert not re.search(r'[\u3400-\u9fff]|\bbilingual\b|\bChinese\b',t,re.I),path
   files_seen+=1
   if f.suffix=='.svg':
    e=ElementTree.fromstring(t)
    assert not any(node.tag.split('}')[-1] in ('script','image','text','foreignObject') for node in e.iter()),path
   if f.suffix=='.html':
    a=LinkCheck();a.feed(t);assert a.language;links[f]=a
   if f.suffix=='.css':assert not re.search(r'url\(\s*["\']?https?:',t)
 for f,page in links.items():
  for href in page.links:
   ref=urlsplit(href);assert not ref.scheme and not ref.netloc and not ref.path.startswith('/')
   dest=(f.parent/unquote(ref.path)).resolve() if ref.path else f
   assert dest.relative_to(root).as_posix() in files,href
   if ref.fragment:assert ref.fragment in links[dest].anchors or dest.name=='START.html' and ref.fragment in stencils,href
   report['plate_links']+=1
 tokens=(root/'Guide/Pajama.css').read_text()
 assert all(c in tokens for c in ('#121212','#fffef8','#f4f3ed','#8e58db','#c4db22','#6f3db4','#4e4b55'))
 assert tokens.count('data:font/woff2')==2
 assert (W/'webdev/node_modules/three/LICENSE').read_text().strip() in (root/'SOFTWARE-LICENCE.txt').read_text()
 for font in ('nunito','jetbrains-mono'):
  assert (W/'type/node_modules/@fontsource-variable'/font/'LICENSE').read_text().strip() in (root/'Guide/FONT-LICENCES.txt').read_text()
 report.update(english_text_and_model_metadata_files=files_seen,private_paths=0,listed_files=len(files),broken_links=0)
 return report
def extract(art):
 base=CHECK/'Boardwalk'
 CHECK.mkdir(parents=True,exist_ok=True)
 if base.exists():
  assert base.is_relative_to(W/'verify') and not base.is_symlink()
  shutil.rmtree(base)
 with zipfile.ZipFile(art) as z:
  assert z.testzip() is None
  assert len(z.namelist())==len(set(z.namelist()))
  for name in z.namelist():assert name.startswith('Boardwalk/') and '..' not in name and '\\' not in name
  z.extractall(CHECK)
 files=content(base);master=content(K)
 assert set(files)==set(master) and all(sha(master[k].read_bytes())==sha(files[k].read_bytes()) for k in files)
 return base,files
def main():
 files=content(K)
 temp=W/'Boardwalk.check.zip'
 with zipfile.ZipFile(temp,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=8) as z:
  for k,f in files.items():z.write(f,'Boardwalk/'+k)
 tempbase,tfiles=extract(temp)
 info=inspect(tempbase,tfiles)
 info.update(archive=ART.name,zip_bytes=temp.stat().st_size,sha256=sha(temp.read_bytes()))
 shutil.copyfile(temp,ART)
 assert sha(ART.read_bytes())==info['sha256']
 (R/'Archive.json').write_text(json.dumps(info,indent=2))
 (R/'Buyer.sha256').write_text('\n'.join(f'{sha(f.read_bytes())}  Boardwalk/{n}' for n,f in tfiles.items())+'\n')
 (R/'Archive.sha256').write_text(info['sha256']+'  '+ART.name+'\n')
 print(json.dumps(info))
if __name__=='__main__':main()

