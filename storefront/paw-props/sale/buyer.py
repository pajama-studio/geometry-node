"""Assemble the owner-approved store edition from the verified local review copy.
This is a local operation. It never writes into the original project or other products.
"""
from pathlib import Path
import sys,os
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from binding import *
from html.parser import HTMLParser
home=Path(os.environ['OLD'])
out=home/'016-Paw-Island'
rec=home/'Release-2026-12-23/016-Paw-Island'
private=rec/'Private'; receipts=rec/'Receipts'; media=out/'Listing/Media'; v=out/'Verification'
ref=home/'014-Bellwater-Grove/Grove'
work=W/'shops'
box=out/'Paw-Island'
newname='Paw-Island-100-Animated-Cat-Props-v1.0.1.zip'
commercial=out/newname
old=ROOT/PACK
expected='4f229021cc7243f150fda069dd4ee568a62fb85a8b67d5cd4a655b300b924be4'
def load(p):return json.loads(Path(p).read_text())
def dump(p,o):writefile(p,json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def notes():
 art=(ref/'ART-LICENCE.txt').read_text().replace('BELLWATER GROVE','PAW ISLAND').replace('Edition 1.0.0','Edition 1.0.1')
 art=art.replace("The tree editor is licensed separately under SOFTWARE-LICENCE.txt.","This includes the motion curves, rig and placement data, editable models, procedural model definitions and artwork you export with the included tools. The catalogue and utility software are licensed separately under SOFTWARE-LICENCE.txt.")
 writefile(box/'ART-LICENCE.txt',art)
 mit=(ref/'SOFTWARE-LICENCE.txt').read_text().split('MIT License\n\nCopyright (c) 2026 Pajama Miniatures\n',1)[1].split('SOFTWARE.\n',1)[0]
 soft="""PAW ISLAND | SOFTWARE LICENCE

The MIT licence below applies to the original catalogue interface, styles and scripts in START.html, CONTACT.html and GUIDE.html, and to the general-purpose utility code for building and exporting models in Generator. It covers the software independently of the artwork.

ART-LICENCE.txt covers the actual models and their editable source representations, including the procedural shapes, dimensions, material designs, motion data and presets stored alongside code. The same art terms apply to exported models, rendered pictures, illustrations and guide content. See Guide/FONT-LICENCES.txt for the embedded fonts.

Python, NumPy and Blender are external dependencies and retain their own terms. No third-party viewer or physics library is bundled.

MIT License

Copyright (c) 2026 Pajama Miniatures
"""+mit+"SOFTWARE.\n"
 assert soft.count('MIT License')==1 and 'THREE.JS' not in soft.upper()and soft.count('SOFTWARE IS PROVIDED')==1
 writefile(box/'SOFTWARE-LICENCE.txt',soft)
 for path in ['README.txt','SOURCES.txt']:
  f=box/path;s=f.read_text().replace('Local review edition 1.0.0','Edition 1.0.1')
  s=s.replace(' This review build does not grant a sales or redistribution licence.',"""

You may edit the art and use it in finished personal and commercial projects. Credit is optional. Do not sell or share source assets or edited variants as reusable files. See ART-LICENCE.txt for the art terms, SOFTWARE-LICENCE.txt for the utility code and Guide/FONT-LICENCES.txt for font notices.""")
  s=s.replace('This review archive does not set end-user redistribution or commercial terms for the artwork or generator. Those terms remain for the owner to choose before distribution.',"See ART-LICENCE.txt for the models, artwork, procedural designs and motion data. The catalogue interface and general utility code are covered by SOFTWARE-LICENCE.txt.")
  writefile(f,s)
 f=box/'GUIDE.html'
 body=f.read_text()
 assert '<section id="files">'in body
 paragraph="""<h3>Use in your project</h3>
<p>You may modify the artwork and sell finished personal and commercial projects that use it. Credit is optional. Do not sell or share the source assets, including edited variants, on their own or in a collection. A marketplace’s standard licence applies where required.</p>
<p><a href="ART-LICENCE.txt">Art asset licence</a> · <a href="SOFTWARE-LICENCE.txt">Software licence</a> · <a href="Guide/FONT-LICENCES.txt">Font notices</a></p>"""
 writefile(f,body.replace('<p class="small">Open <a href="index.json">',paragraph+'\n<p class="small">Open <a href="index.json">'))
 assert 'ART-LICENCE.txt'in f.read_text()
 f=box/'Generator/README.md'
 writefile(f,f.read_text().rstrip()+"""

## Rights

You can change the included models and animations and use the results in personal and commercial finished works. The source art and motion designs remain covered by the [art licence](../ART-LICENCE.txt). The [software licence](../SOFTWARE-LICENCE.txt) covers the utility code.
""")
def prepare():
 assert digest(old)==expected and old.stat().st_size==76802679
 for p in (media,private,receipts,v):p.mkdir(parents=True,exist_ok=True)
 with zipfile.ZipFile(old)as z:
  assert len(z.namelist())==754 and z.testzip()is None
  for n in z.namelist():
   name=Path(n);assert not name.is_absolute() and '..' not in name.parts and name.parts[0]=='Paw-Island'
   assert not(out/name).is_symlink()
  z.extractall(out)
 original={f:h for h,f in (row.split('  ',1)for row in(box/'SHA256SUMS.txt').read_text().splitlines())}
 assert len(original)==753
 for f,h in original.items():assert digest(box/f)==h
 notes()
 stamp='SHA256SUMS.txt'
 changed=['Generator/README.md','GUIDE.html','README.txt','SOURCES.txt']
 full=sorted(list(original)+['ART-LICENCE.txt','SOFTWARE-LICENCE.txt'])
 assert set(full+[stamp])=={p.relative_to(box).as_posix()for p in box.rglob('*') if p.is_file()and p.name!='.DS_Store'}
 assert sorted(f for f in original if digest(box/f)!=original[f])==sorted(changed)
 for f in full:
  payload=(box/f).read_bytes();auditfile(Path(f),payload)
  if Path(f).suffix in ['.html','.md','.txt','.py','.json']:
   assert not any(s in payload.lower()for s in [b'local review edition',b'this review archive',b'owner to choose',b'this review build',b'rights remain open',b'1.0.0.zip',b'drive.google.com']),(f,'stale')
 hashes={f:digest(box/f)for f in full}
 writefile(box/stamp,''.join(h+'  '+k+'\n'for k,h in hashes.items()))
 dst=work/'candidate.zip'
 with zipfile.ZipFile(dst,'w')as z:
  for f in full+[stamp]:
   info=zipfile.ZipInfo('Paw-Island/'+f,(2026,12,23,0,0,0));info.create_system=3;info.external_attr=(stat.S_IFREG|0o644)<<16
   z.writestr(info,(box/f).read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=7)
 review=Path(tempfile.mkdtemp(prefix='store-check-',dir=work))
 with zipfile.ZipFile(dst)as z:
  assert len(z.namelist())==756 and z.testzip()is None
  z.extractall(review)
 unpack=review/box.name
 for f in full+[stamp]:assert digest(unpack/f)==digest(box/f)
 assert list(sorted(x['id']for x in load(unpack/'index.json')))==list(range(1,101))
 for r in load(unpack/'index.json'):
  for key in ['file','lite','source','preview','interface','reverse']:assert digest(unpack/r[key])==digest(ROOT/r[key])
 if commercial.exists():assert digest(commercial)==digest(dst)
 copy(dst,commercial)
 writefile(work/'unpack.txt',str(unpack)+'\n')
 writefile(out/'Delivery.sha256',digest(commercial)+'  '+newname+'\n')
 proof=dict(name=newname,version='1.0.1',product=16,priceUSD=3,sha256=digest(commercial),bytes=commercial.stat().st_size,files=len(full)+1,reviewSHA256=expected,unchangedFromReview=len(original)-len(changed),changed=changed+[stamp],added=['ART-LICENCE.txt','SOFTWARE-LICENCE.txt'],crc='pass',allPayloadHashes='pass',modelsAndMotionIdentical=True)
 dump(v/'Commercial-edition.json',proof)
 print(proof,flush=True)
if __name__=='__main__':prepare()
