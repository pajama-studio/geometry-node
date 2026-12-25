"""Seal a local-only prop handoff and compare every archived member to disk."""
from rig import *
from pathlib import PurePosixPath
from html.parser import HTMLParser
import hashlib,zipfile,struct,sys,shutil,subprocess,gzip,zstandard
def sha(data):return hashlib.sha256(data).hexdigest()
def read(k):return json.loads((W/(k+'.json')).read_text())
def stamp(path):return dict(file=path.relative_to(H).as_posix(),bytes=path.stat().st_size,sha256=sha(path.read_bytes()))
def audit(what,source):
 d=read(what+'/Report')
 assert d['files']==2 and d['streams']==110 and d['failed']==0 and d['validated']
 keys='zero tiny bitSame bitOpposite repeatedCorner fullSame fullOpposite partialSame partialOpposite closeSame closeOpposite'.split()
 peaks={k:max(r[k]for r in d['rows'])for k in keys}
 assert not any(peaks.values())
 for row in d['rows']:
  file=Path(row['file']).name
  assert sha((source/file).read_bytes())==row['sourceSHA256']
  assert row['validator'][:2]==[0,0]
 return dict(formats=2,three=d['three'],geometryStreams=d['streams'],maxAcrossStreams=peaks,validation={Path(r['file']).name:dict(zip(d['issueOrder'],r['validator']))for r in d['rows']},units='metres',samePlaneTolerance=.000002,nearPlaneTolerance=.0002)
class Links(HTMLParser):
 def __init__(self):super().__init__();self.refs=set()
 def handle_starttag(self,tag,attrs):
  self.refs.update(v for k,v in attrs if k in ('src','href','poster'))
def links(path):
 reader=Links();reader.feed((path/'START.html').read_text())
 for ref in sorted(reader.refs):
  assert not ('..'in ref or ':'in ref or ref.startswith('/')),ref
  assert (path/ref).is_file()and(path/ref).stat().st_size>0,ref
 return reader.refs
def checksum(target,names):
 return ''.join(sha((target/f).read_bytes())+'  '+f+'\n'for f in sorted(names))
def secure(path):
 b=path.read_bytes()
 if path.suffix=='.mw':b=gzip.decompress(b)
 if path.suffix in ('.mw','.glb'):
  assert b[:4]==b'glTF' and int.from_bytes(b[8:12],'little')==len(b)
  doc=json.loads(b[20:20+int.from_bytes(b[12:16],'little')])
  assert not doc.get('images')and not doc.get('skins')and not doc.get('cameras')
  assert not any('uri'in i for i in doc['buffers'])
  assert len(doc['materials'])==2
  for k in ('Pip','Boots','Shop Cats','/Users/'):assert k not in json.dumps(doc)
 if path.suffix=='.blend':
  with zstandard.ZstdDecompressor().stream_reader(b)as f:b=f.read()
  assert b.startswith(b'BLENDER')
 for bad in (b'/Users/',b'file:///',b'node_modules/',b'AccessToken',b'\x00/var/folders/'):
  assert bad not in b,(path,bad)
def report(sealed):
 metrics=read('runtime')
 for item in metrics['files']:
  raw=(H/'Integration'/item['file']).read_bytes()
  assert sha(raw)==item['sha256'] and sha(gzip.decompress(raw))==item['decodedSha256']
  assert gzip.decompress(raw)==(W/'mobile'/item['compressedFrom']).read_bytes()
 src=json.loads(Path('stock.json').read_text());assert len(src['parts'])==8
 reg=json.loads((M/'anchors.json').read_text())
 for o in reg['files']:assert sha((M/o['file']).read_bytes())==o['sha256']
 data=dict(name='Bellwater Backyard / Cat Lift',version=reg['version'],units='metres',origin='Ground at the centre of the basket. GLB Y up. Yard +Z.',inventory=[stamp(p)for p in sorted([*M.glob('*'),*(H/'Integration').glob('*')])],
  reuse=dict(original=src['original'],sha256=src['sha256'],refittedParts=list(src['parts']),method='Recovered the two feet, two timber posts, two braces, header and boom. Re-spaced the stock and repurposed the boom for the ladder shelf.'),
  blender=read('native-test'),mobileLoader=metrics,meshChecks=dict(standard=audit('surfaces',M),mobile=audit('mobile-check',W/'mobile'),
  note='The static validator reports informational entries for meshopt and its substitute buffer in the mobile pair. Actual decoder output was checked separately with the installed Three.js loader.'),
  mechanism=read('motion'),decodedGameMechanism=read('packed-motion'),passenger=read('clearance'),decodedGamePassenger=read('packed-clearance'),filmRider=read('rider'),
  limitations=['Single local mechanism. No surrounding architecture, cat meshes, collision code, route or gameplay shipped.','A sampled geometric check is not a physical load rating or live gameplay test. Ground reach uses one paw pose.','The 2.4 m deck height difference is fixed in LiftOnce. Refit shelf and loft for a different landing. The ladder has two visible states.'])
 if sealed:
  frames=sorted((W/'film').glob('*.png'))
  assert len(frames)==133
  v=VIS/'LiftOnce.mp4'
  info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,r_frame_rate,nb_frames,duration','-of','json',str(v)]))
  stream=info['streams'][0]
  assert len(info['streams'])==1 and int(stream['nb_frames'])==133 and stream['codec_name']=='h264'and stream['r_frame_rate']=='24/1'
  assert (stream['width'],stream['height'])==(864,992)
  data.update(localGuide=read('guide-test'),movie=dict(**stream,firstOpenFrameZeroBased=114,source='Imported GLBs in Blender Cycles. The rider uses a studio pose loop and is excluded from all deliverable model files.'))
  data['media']=[stamp(p)for p in sorted(VIS.iterdir())]
 (Q/'Verification.json').write_text(json.dumps(data,indent=2,ensure_ascii=True)+'\n')
def make():
 report(True)
 files=links(H)|{'START.html'}
 assert len(files)==13,len(files)
 for k in files:secure(H/k)
 current=set(p.relative_to(H).as_posix()for p in H.rglob('*')if p.is_file()and p.name not in ('SHA256SUMS','Bellwater-Cat-Lift.zip'))
 assert current==files,(current-files,files-current)
 content=checksum(H,files)
 (H/'SHA256SUMS').write_text(content)
 dest=H/'Bellwater-Cat-Lift.zip'
 with zipfile.ZipFile(dest,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=8)as zipout:
  for name in sorted(files):zipout.write(H/name,'Bellwater-Cat-Lift/'+name)
  zipout.writestr('Bellwater-Cat-Lift/SHA256SUMS',content)
 (H/'SHA256SUMS').write_text(content+checksum(H,[dest.name]))
 scratch=W/'unpacked';scratch.mkdir(exist_ok=True)
 with zipfile.ZipFile(dest)as zin:
  assert zin.testzip()is None and len(zin.namelist())==len(files)+1
  assert all(not PurePosixPath(k).is_absolute()and '..'not in PurePosixPath(k).parts for k in zin.namelist())
  zin.extractall(scratch)
 extracted=scratch/'Bellwater-Cat-Lift'
 assert links(extracted)==files-{'START.html'}
 assert checksum(extracted,files)==content
 print('Checked archive',len(files),'payload files.',stamp(dest))
if __name__=='__main__':
 if 'stage'in sys.argv:report(False)
 else:make()
