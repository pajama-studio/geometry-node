"""Small local handoff. Retain the master, pivots and reference stills. Exclude raw game assets."""
from deliver import *
from survey import local
import re,zipfile,zstandard,subprocess
def sha(b):return hashlib.sha256(b).hexdigest()
def item(p):return dict(file=p.relative_to(H).as_posix(),bytes=p.stat().st_size,sha256=sha(p.read_bytes()))
def docs(where):
 doc=(where/'README.md').read_text()
 refs=set(re.findall(r'\]\(([^()]+)\)',doc))
 assert len(refs)==9,refs
 for ref in refs:
  assert '..'not in ref and ':'not in ref and not ref.startswith('/')and (where/ref).stat().st_size>0
 return refs|{'README.md'}
def checkfile(file):
 buf=file.read_bytes()
 if file.suffix=='.blend':
  with zstandard.ZstdDecompressor().stream_reader(buf)as f:buf=f.read()
  assert buf[:7]==b'BLENDER'
 if file.suffix=='.glb':
  doc=json.loads(buf[20:20+int.from_bytes(buf[12:16],'little')])
  assert len(doc['nodes'])==11 and len(doc['meshes'])==7
  assert len(doc['images'])==2 and not any('uri'in x for x in doc['buffers']+doc['images'])
  assert not doc.get('cameras')and not doc.get('animations')and not doc.get('skins')
  assert all('Pip ' not in n.get('name','') and 'Dinghy'not in n.get('name','')for n in doc['nodes'])
 if file.suffix=='.png':
  assert buf[:8]==b'\x89PNG\r\n\x1a\n'
  subprocess.run(['ffmpeg','-v','error','-xerror','-threads','1','-i',str(file),'-frames:v','1','-f','null','-'],check=True)
 for token in (b'/Users/',b'file:///',b'node_modules/',b'/var/folders/'):assert token not in buf,(file,token)
def seal():
 files=sorted(M.iterdir());art=sorted(VIS.glob('*.png'))
 assert len(files)==3 and len(art)==5
 proof=local('geometry')
 assert proof['sha256']==sha((M/(NAME+'.glb')).read_bytes())
 proof.update(blenderRoundtrip=local('reopened'),model=[item(p)for p in files],
  reference='Studio skiff at native scale 1.13 and yaw -90 degrees. Pip in Sitting and Window watch at game scale 1.2663. Only the saddle and its sockets are in the model files.',
  previewSource='Actual GLB reimported into Blender with temporary studio lights. Reference models were used in the installed views only.',
  renders=[dict(**item(p),size=struct.unpack('>2I',p.read_bytes()[16:24]))for p in art])
 (Q/'Verification.json').write_text(json.dumps(proof,indent=2)+'\n')
 entries=docs(H)
 for f in entries:checkfile(H/f)
 assert entries==set(p.relative_to(H).as_posix()for p in H.rglob('*')if p.is_file() and p.name not in (NAME+'.zip','SHA256SUMS'))
 manifest=''.join(sha((H/n).read_bytes())+'  '+n+'\n'for n in sorted(entries))
 out=H/(NAME+'.zip')
 with zipfile.ZipFile(out,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=8)as z:
  for n in sorted(entries):z.write(H/n,NAME+'/'+n)
  z.writestr(NAME+'/SHA256SUMS',manifest)
 (H/'SHA256SUMS').write_text(manifest+sha(out.read_bytes())+'  '+out.name+'\n')
 with zipfile.ZipFile(out)as z:
  assert z.testzip()is None and len(z.namelist())==11
  z.extractall(W/'unpacked')
 check=W/'unpacked'/NAME
 assert docs(check)==entries
 for name in entries:assert (check/name).read_bytes()==(H/name).read_bytes()
 print('Verified',len(entries),'local payloads',item(out))
if __name__=='__main__':seal()
