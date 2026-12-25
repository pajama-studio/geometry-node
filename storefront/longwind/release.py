"""Seal and reopen the single customer archive. No remote activity."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import os,sys,re,hashlib,json,io,zipfile,csv,gzip,base64,zstandard,struct,collections,shutil
W=Path(os.environ['W']);H=Path(os.environ['H']);K=H/'Longwind';R=H/'Verification';M=H/'Listing/Media'
PACK=H/'Longwind-v1.0.0.zip'
manifest='Files.sha256'
sha=lambda b:hashlib.sha256(b).hexdigest()
def members(root):
 for p in sorted(root.rglob('*')):
  if any(n.startswith('.')for n in p.relative_to(root).parts):continue
  assert not p.is_symlink(),p
  if p.is_file():yield p
def body(root,omit=None):
 return ''.join(sha(p.read_bytes())+'  '+p.relative_to(root).as_posix()+'\n'for p in members(root)if p.name!=omit)
class Links(HTMLParser):
 def __init__(self):
  super().__init__()
  self.links=[];self.ids=set()
 def handle_starttag(self,tag,atts):
  d=dict(atts)
  if 'id'in d:
   assert d['id']not in self.ids,d['id']
   self.ids.add(d['id'])
  if tag=='html':assert d.get('lang')=='en'
  if tag=='img':assert 'alt'in d
  for k in ('src','href'):
   if k in d:self.links.append(d[k])
def public_string(s,key):
 assert not re.search('[\u3400-\u9fff\uf900-\ufaff]',s),key
 assert not re.search('(?:/Users/|/private/tmp/|/Applications/|/home/[^ ]{2,35}/|@gmail[.]com|drive[.]google[.]com|file:///|PRIVATE KEY|/Verification/|/Listing/)',s,re.I),key
def guide(root):
 docs={};links=0
 for file in [root/'START.html',root/'Guide/Guide.html']:
  h=Links();h.feed(file.read_text());h.close();docs[file.resolve()]=h
 for file,d in docs.items():
  for tag in d.links:
   u=urlsplit(tag)
   assert not u.scheme and not u.netloc and not u.query,tag
   target=(file.parent/unquote(u.path)).resolve()if u.path else file
   assert target.is_file()and target.is_relative_to(root.resolve()),(file,tag)
   if u.fragment:
    if target.name=='START.html':assert re.fullmatch(r'(?:0(?:0[1-9]|[1-9]\d)|100|D[1-5])(?:-[012])?',u.fragment),tag
    else:assert u.fragment in docs[target].ids,tag
   links+=1
 return links
def inspect(root):
 all_files=list(members(root));mapping={p.relative_to(root).as_posix():p for p in all_files}
 assert len({k.lower()for k in mapping})==len(mapping)
 tally=collections.Counter();mv=0;roofs=0;streamed=0
 for key,p in mapping.items():
  ext=p.suffix
  assert ext in ['.blend','.glb','.json','.csv','.html','.txt','.js','.css','.svg','.webp','.sha256'],key
  assert key.isascii()and not any(x in key for x in ['..','/Source/','/Listing/','/Verification/']),key
  data=p.read_bytes();tally[ext]+=1
  assert len(data)>0
  if ext=='.glb':
   assert data[:4]==b'glTF' and int.from_bytes(data[8:12],'little')==len(data)
   n=struct.unpack_from('<I',data,12)[0]
   s=data[20:20+n].decode()
   public_string(s,key)
   g=json.loads(s);assert len(g['scenes'])==1 and len(g['buffers'])==1 and all('uri'not in i for i in g['buffers'])
   assert not g.get('images')and not g.get('cameras')
   assert all('COLOR_0' in item['attributes']for m in g['meshes']for item in m['primitives'])
   mv+=len(g.get('animations',[]))
   for a in g.get('animations',[]):
    for i in a['samplers']:
     assert g['accessors'][i['input']]['count']==193
     assert g['accessors'][i['input']]['max']==[8]
     assert g['accessors'][i['output']]['count']==193
  elif ext=='.blend':
   with zstandard.ZstdDecompressor().stream_reader(io.BytesIO(data))as fd:raw=fd.read()
   assert raw.startswith(b'BLENDER')
   assert not re.search(b'(/Users/|/private/tmp/|/Applications/|/home/[a-zA-Z0-9._ -]{1,60}/|@gmail[.]com|file:///|/Verification/|/Listing/)',raw),key
   # Do not interpret arbitrary vertex buffers as text.
   streamed+=len(raw)
  elif ext=='.webp':
   assert data[:4]==b'RIFF' and data[8:12]==b'WEBP'
  else:public_string(data.decode(),key)
 assert tally['.blend']==6 and tally['.glb']==315 and tally['.html']==2 and mv==33,(tally,mv)
 visible=(root/'Guide/catalogue.js').read_text()
 meta=json.loads(visible.split('=',1)[1].strip().rstrip(';'))
 assert [q['id']for q in meta['parts']]==[str(n).zfill(3)for n in range(1,101)]
 assert [q['id']for q in meta['displays']]==['D'+str(n)for n in range(1,6)]
 assert len([q for q in meta['parts']if q['actions']])==7
 assert sum(q['roofs']for q in meta['parts'])==8
 api=json.loads((H/'Integration/manifest.json').read_text())['rows']
 model_index={q['id']:q for q in api}
 with (root/'Parts.csv').open() as f:parts=list(csv.DictReader(f))
 assert len(parts)==100
 totals=[0,0,0];valid=set()
 for item in meta['parts']+meta['displays']:
  label=item['id']
  assert 'Guide/Pictures/'+label+'.webp'in mapping
  assert len(item['levels'])==3
  count=[q['triangles'] for q in item['levels']]
  assert count[0]>count[1]>count[2],(item['name'],count)
  if not label.startswith('D'):
   tab=parts[int(label)-1]
   assert tab['ID']==label and tab['Model']==item['name'] and tab['Region']==item['region']
   assert model_index[label]['levels']==item['levels']
   assert all(abs(float(tab['XYZ'[i]+' metres'])-(item['levels'][0]['bounds'][1][i]-item['levels'][0]['bounds'][0][i]))<1e-5 for i in range(3))
  else:assert 'Blender/'+item['file']+'.blend' in mapping
  for i,record in enumerate(item['levels']):
   zone=('Near','Mid','Far')[i];assert record['detail']==zone
   fn=record['url'];source=mapping[fn].read_bytes()
   assert len(source)==record['bytes']and sha(source)==record['sha256']
   assert fn not in valid
   valid.add(fn)
   code=label+'-'+str(i)
   script=mapping['Guide/Data/'+code+'.js'].read_text()
   match=re.fullmatch(re.escape('window.LWData["'+code+'"]="')+r'([A-Za-z0-9+/=]+)";\s*',script)
   assert match and gzip.decompress(base64.b64decode(match[1],validate=True))==source,code
   if not label.startswith('D'):
    assert fn==tab[zone+' file']and count[i]==int(tab[zone+' triangles'])
    totals[i]+=count[i]
 assert len(valid)==315
 notes=(root/'Guide/Guide.html').read_text()
 for n in totals:assert format(n,',') in notes,(n,totals)
 layout=json.loads((root/'Route-layouts.json').read_text());assert len(layout)==5
 for i,scene in enumerate(layout):
  ids=set(a['id']for a in scene['placements'])
  assert ids==set(range(i*20+1,i*20+21)).union({3}if i==4 else set())
  for node in scene['placements']:
   assert node['key']==parts[node['id']-1]['Near file'].split('/')[-1][:-4]
   assert len(node['xyz'])==3 and -360<=node['azimuth']<=360
  assert scene['scene']==meta['displays'][i]['file']and scene['size']==meta['displays'][i]['size']
 assert sum(len(v['placements'])for v in layout)==122
 assert mapping[manifest].read_text()==body(root,manifest)
 return dict(files=len(mapping),sizes=dict(tally),bytes=sum(x.stat().st_size for x in all_files),language='en',archiveReferences=guide(root),levels=totals,clips=mv,embeddedBinaryChecks=len(valid),uncompressedNativeBytes=streamed)
def pack():
 (K/manifest).write_text(body(K,manifest))
 result=inspect(K)
 target=PACK.with_suffix('.draft')
 with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED,compresslevel=9)as z:
  for p in members(K):
   info=zipfile.ZipInfo('Longwind/'+p.relative_to(K).as_posix(),(2026,12,22,0,0,0))
   info.create_system=3;info.external_attr=0o100644<<16
   data=p.read_bytes()
   z.writestr(info,data,compress_type=zipfile.ZIP_STORED if p.suffix in ('.blend','.webp')else zipfile.ZIP_DEFLATED,compresslevel=8)
 with zipfile.ZipFile(target)as z:
  assert z.testzip()is None
  assert len(z.namelist())==result['files']
  assert set(z.namelist())=={'Longwind/'+p.relative_to(K).as_posix()for p in members(K)}
  out=W/'expanded'/sha(target.read_bytes())[:12]
  z.extractall(out)
  assert inspect(out/'Longwind')==result
  for p in members(K):assert p.read_bytes()==(out/'Longwind'/p.relative_to(K)).read_bytes()
 target.replace(PACK)
 (W/'unpack.txt').write_text(str(out/'Longwind'))
 result.update(filename=PACK.name,bytesZipped=PACK.stat().st_size,sha256=sha(PACK.read_bytes()),archiveVerified=True)
 (R/'Engineering/Delivery.json').write_text(json.dumps(result,indent=2)+'\n')
 print(json.dumps(result,indent=1))
if __name__=='__main__':pack()
