"""Versioned private recovery set. Parts are for storage only, never storefront uploads."""
from pack import *
import shutil
from pathlib import Path
BD=H.parent/'Release-2026-12-21'/'014-Bellwater-Grove'
PRIVATE=BD/'Private';RECEIPT=BD/'Receipts';KEY='Bellwater-Grove'
def record(p):
 assert p.stat().st_size<104857600
 return dict(name=p.name,path=str(p),bytes=p.stat().st_size,sha256=hash_file(p))
def subset(doc):return {k:v for k,v in doc.items() if k!='path'}
def sourcefiles(keep_motion=False):
 arch=json.loads((D/'Package.json').read_text())
 original=H/arch['name']
 assert original.name==name and original.stat().st_size==arch['archiveBytes']
 rows=[];whole=hashlib.sha256()
 with original.open('rb')as raw:
  for i,data in enumerate(iter(lambda:raw.read(82*2**20),b''),start=1):
   out=PRIVATE/(original.name+'.part%02d'%i)
   sig=hashlib.sha256(data).hexdigest()
   if out.exists():assert hash_file(out)==sig
   else:out.write_bytes(data)
   v=record(out);assert v['sha256']==sig
   rows.append(v)
   whole.update(out.read_bytes())
 assert whole.hexdigest()==arch['sha256'] and sum(e['bytes']for e in rows)==arch['archiveBytes']
 pieces=len(rows)
 restore=PRIVATE/'Restore-Bellwater-Grove.txt'
 restore.write_text(f'''Bellwater Grove | Private archive restoration, version 1.0.0

For the studio's private recovery set only. Customers receive the normal complete ZIP.

Place the {pieces} numbered parts in the same folder in numerical order. Join the bytes exactly, with no separators. This example uses a POSIX shell.

cat {original.name}.part?? > {original.name}
shasum -a 256 {original.name}
unzip -t {original.name}

Expected size is {arch['archiveBytes']:,} bytes. Expected SHA-256 is {arch['sha256']}.
Extract the single restored ZIP to access Grove/START.html and the editable Blender scene.
''')
 for item in [restore,K/'Blender'/'Bellwater-Grove.blend',K/'Examples'/'Reading-Pool.glb',K/'ART-LICENCE.txt',K/'SOFTWARE-LICENCE.txt',K/'Tree-list.csv',K/'Files.sha256',K/'Guide'/'FONT-LICENCES.txt',H/'Listing'/'Itch-EN.md',H/'Listing'/'Gumroad-EN.md',H/'Listing'/'Seller-notes.md',V/'Channels.md',D/'Package.json']:
  rows.append(record(item))
 (W/'vault-core.json').write_text(json.dumps(rows,indent=2)+'\n')
 print('Primary',len(rows),sum(e['bytes']for e in rows),pieces,'parts',whole.hexdigest(),flush=True)
 return rows
def grouped(label,base,paths):
 q=PRIVATE/(KEY+'-'+label+'-v1.0.0.zip')
 valid=[p for p in sorted(paths)if p.is_file()and not p.is_symlink()and not p.name.startswith('.')]
 assert valid
 members={}
 tmp=W/(q.name+'.building')
 with zipfile.ZipFile(tmp,'w',compresslevel=6)as z:
  for p in valid:
   rel=label+'/'+p.relative_to(base).as_posix()
   assert rel not in members and '..' not in rel.split('/')
   b=p.read_bytes()
   members[rel]=hashlib.sha256(b).hexdigest()
   info=zipfile.ZipInfo(rel,(2026,12,21,12,0,0));info.external_attr=0o100644<<16
   z.writestr(info,b,compress_type=zipfile.ZIP_STORED if p.suffix in ['.jpg','.mp4','.png','.webp','.zip']else zipfile.ZIP_DEFLATED,compresslevel=6)
 with zipfile.ZipFile(tmp)as z:
  assert sorted(z.namelist())==sorted(members)
  for f,h in members.items():assert hashlib.sha256(z.read(f)).hexdigest()==h
 if q.exists():
  assert hash_file(tmp)==hash_file(q),q
  tmp.unlink()
 else:tmp.replace(q)
 print(label,len(members),q.stat().st_size,flush=True)
 return record(q)
def complete():
 items=json.loads((W/'vault-core.json').read_text())
 for item in items:assert record(Path(item['path']))==item
 items+=[grouped('Build',V/'Source',files(V/'Source')),grouped('Verification',V,[f for f in files(V)if 'Source'not in f.relative_to(V).parts]),grouped('Integration',H/'Integration',files(H/'Integration')),grouped('Listing',H/'Listing',files(H/'Listing'))]
 items+=[record(V/'Report.md'),record(V/'Design.md'),record(V/'Release.sha256')]
 assert len(set(q['name']for q in items))==len(items)
 index=PRIVATE/'Bellwater-Grove-manifest-v1.0.0.json'
 v=json.loads((D/'Package.json').read_text())
 index.write_text(json.dumps(dict(sku='014',title='Bellwater Grove',version='1.0.0',priceUSD=1,permission='Owner only',archive={'filename':v['name'],'size':v['archiveBytes'],'sha256':v['sha256']},files=[subset(q)for q in items]),indent=2)+'\n')
 items.append(record(index))
 (W/'vault-final.json').write_text(json.dumps(items,indent=2)+'\n')
 print('Private recovery set',len(items),sum(q['bytes']for q in items))
if __name__=='__main__':
 for f in (PRIVATE,RECEIPT):f.mkdir(exist_ok=True,parents=True)
 if 'final' in sys.argv:complete()
 else:sourcefiles()
