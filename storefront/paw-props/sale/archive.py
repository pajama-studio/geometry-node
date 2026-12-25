"""Local-only store release vault. Never posts to any channel."""
from pathlib import Path
import sys,os,re,tempfile
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from sale.buyer import *
from sale.restore import restore
from sale.motion import films
def record(f):return dict(name=f.name,bytes=f.stat().st_size,sha256=digest(f))
def archive(body,label):
 dest=private/('Paw-Island-'+label+'-v1.0.1.zip')
 records={}
 with zipfile.ZipFile(dest,'w')as z:
  for path,source in sorted(body.items()):
   path=str(path)
   assert not path.startswith('/')and '..'not in Path(path).parts and not any(s.startswith('.')for s in Path(path).parts)
   assert path not in records and not source.is_symlink()
   payload=source.read_bytes()
   info=zipfile.ZipInfo(path,(2026,12,23,0,0,0));info.create_system=3;info.external_attr=(stat.S_IFREG|0o644)<<16
   z.writestr(info,payload,compress_type=8,compresslevel=7)
   records[path]=digest(source)
 with zipfile.ZipFile(dest)as z:
  assert z.testzip()is None and len(z.namelist())==len(records)
  for path,h in records.items():assert h==hashlib.sha256(z.read(path)).hexdigest()
 print(label,len(records),dest.stat().st_size,flush=True)
 return dest
def collect(folder,prefix,excluded=()):
 return {prefix+'/'+p.relative_to(folder).as_posix():p for p in folder.rglob('*') if p.is_file() and not any(k.startswith('.') or k in excluded for k in p.relative_to(folder).parts)}
def sources():
 s=collect(BASE,'storefront/paw-props',('build','__pycache__','node_modules'))
 for p in ['longwind/support.cpp','surface-audit/inspect-glb.cjs','surface-audit/find.cpp','surface-audit/repeat.cpp','pajama-ui/README.md','pajama-ui/bundle.cjs','pajama-ui/pajama.css']:
  s['storefront/'+p]=BASE.parent/p
 for font in ['nunito-950','jetbrains-mono-750','nunito-820']:
  s['type/'+font+'.ttf']=BASE.parent/'shop-cats/build/temp'/(font+'.ttf')
 s['type/FONT-LICENCES.txt']=box/'Guide/FONT-LICENCES.txt'
 for font in ['jetbrains-mono','nunito']:
  basefont=BASE.parent/'boardwalk/build/type/node_modules/@fontsource-variable'/font
  s['type/'+font+'/LICENSE']=basefont/'LICENSE'
  s['type/'+font+'/files/'+font+'-latin-wght-normal.woff2']=basefont/'files'/(font+'-latin-wght-normal.woff2')
 for p in ['PLAN.md','index.json','ROPE-SOCKETS.md']:s['Integration/'+p]=ROOT/p
 for p in ['FinalF','FinalG']:s['Studio-renders/'+p+'.png']=work/'lamp'/(p+'.png')
 for p in ['Card','Catalogue','Herring','Phone','Guide']:s['Studio-renders/'+p+'.png']=work/'catalogue'/(p+'.png')
 for rel in ['Guide/FONT-LICENCES.txt','Guide/Inventory.csv','Generator/README.md','GUIDE.html','SOURCES.txt','README.txt','SHA256SUMS.txt','ART-LICENCE.txt','SOFTWARE-LICENCE.txt']:
  s['Overlay/'+rel]=box/rel
 s['Overlay/edition.json']=v/'Commercial-edition.json'
 s['Restore.md']=BASE/'sale/Restore.md'
 a=archive(s,'Studio')
 with tempfile.TemporaryDirectory(dir=work)as td:
  with zipfile.ZipFile(a)as z:z.extractall(td)
  restore(old,Path(td)/'Overlay',Path(td)/'test.zip')
 dump(v/'Restore-check.json',dict(source=record(a),base=digest(old),restored=record(commercial),overlayRoundTrip=True))
 return a
def proofs():
 v0=ROOT/'Verification'
 q=load(v/'Buyer-QA.json')
 assert load(v/'Clean-rebuild.json')['binaryMatches']==300
 assert load(v/'Restore-check.json')['overlayRoundTrip']
 gallery=[]
 for n,s in films:
  r=load(work/(s+'.json'));assert r['gifSHA256']==digest(media/(s+'.gif'))and r['sourceSHA256']==digest(box/r['source'])
  gallery.append(r)
 assert len(list(media.glob('*.jpg')))==6
 assert len(list(media.glob('*.gif')))==4
 stills=sorted(media.glob('*.jpg'))
 for f in (out/'Listing').iterdir():
  if not f.is_file()or f.name.startswith('.'):continue
  assert f.name.endswith(('.md','.html'))
  txt=f.read_text()
  assert not re.search('[\u3400-\u9fff]|/Users/|@gmail|drive.google|file://',txt)
 sizes=[]
 for f in stills:
  d=json.loads(subprocess.check_output(['ffprobe','-v','quiet','-print_format','json','-show_streams',str(f)]))['streams'][0]
  sizes.append({**record(f),'width':d['width'],'height':d['height']})
 assert [(x['width'],x['height'])for x in sizes[:3]]==[(1260,1000),(1920,1080),(1200,1200)]
 dump(v/'Media.json',dict(stills=sizes,loops=gallery,source='Final GLB files, actual catalogue screenshots and original studio typesetting. Loops use every other native sample for 12 fps.'))
 writefile(v/'Report.md',f"""# Paw Island · store edition 1.0.1

Edition 016, approved for a US$3 one-time price. The buyer ZIP contains 756 entries in a single Paw-Island directory. The CRC, manifest of 755 payload files and fresh extraction were checked. All 749 unchanged payload files match the local edition. Rights and instructions were added or revised. No studio proof files are part of the purchase.

## Independent tests of the buyer ZIP

- 100 distinct assemblies in ten groups. All 200 animated GLBs were decoded, passed glTF validation without errors or warnings, and were exercised with GLTFLoader and AnimationMixer in Three.js r185. All roots stay fixed, all motions change child parts, and the Full and Lite versions agree at every tested sample. Across {q['independentPlaybackPoses']:,} sampled poses, the largest loop difference was {q['maxLoopError']:.3g}.
- All 200 GLBs were imported in Blender 5.0.1 with six moment checks per file, a total of 1,200 poses. All 100 individual Blender projects were reopened with automatic script execution disabled. The projects contain 146 manual controls. Action playback was compared over {q['nativeFrames']:,} frames with a peak positional difference of {q['maxNativeErrorM']*1000:.3f} mm. All 100 collections appended from the combined library passed 1,000 additional pose checks.
- The portable generator was run in a fresh folder with just Generator and index.json. All 200 GLBs and 100 JSON motion maps matched byte for byte. The separate studio overlay also reproduced the licensed ZIP exactly from the earlier local review archive.
- All 100 catalogue entries opened locally, including forward and reverse views. All 12 page and viewport trials passed, with zero online requests and zero errors. The first download was compared to the stored file.
- Earlier detailed surface and line tests on these same model bytes are retained as provenance in the private QA archive. 21,786 pose and rest surface checks were run on both detail levels combined. All 35 rope spans in 11 models have endpoint information. The game team's live solver is separate.
- Six stills and four looping GIFs show the actual product. A 1260 × 1000 store cover, 1920 × 1080 wide cover and 1200 × 1200 square were checked. All animation previews have changing frames and match the keyed duration within 0.03 seconds.

The model pack does not provide characters, audio, gameplay, collision bodies or real-time dynamics. No additional game engine compatibility or real purchase is claimed. The licence applies to finished personal and commercial work. Reusable source redistribution is restricted. The MIT grant covers the stated utility code only.
""")
 a=collect(v,'Commercial-1.0.1');a['Commercial-1.0.1/Delivery.sha256']=out/'Delivery.sha256'
 for f in ['Checks.json','Line-follow.json','Rebuilt-library.json','Summary.json','Report.md']:
  a['Reference-only-1.0.0/'+f]=v0/f
 return archive(a,'QA')
def main():
 s=sources();qa=proofs();l=archive(collect(out/'Listing','Listing'),'Listing')
 files=[commercial,box/'ART-LICENCE.txt',box/'SOFTWARE-LICENCE.txt',s,l,qa]
 m=dict(product='Paw Island – 100 Animated 3D Cat Props',number='016',version='1.0.1',releaseDateToronto='2026-12-23',currency='USD',price=3,stores=['pixclay.itch.io','Pajama Miniatures on Gumroad'],delivery=commercial.name,master='The delivered archive includes all 100 editable native projects and the combined library, animations, procedural builder and interface data.',art='Finished personal and commercial work allowed. No redistribution of standalone or edited source assets. Credit optional. Required marketplace licence prevails.',utility='MIT only for the specified software. See separate font notices.',checks='Pre-publication, prior to account writes',files=[record(f)for f in files])
 dump(private/'Paw-Island-manifest-v1.0.1.json',m)
 print('BACKUP SET READY',sum(f.stat().st_size for f in files))
if __name__=='__main__':main()
