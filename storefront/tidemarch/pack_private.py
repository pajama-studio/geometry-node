from form import *
from package import sha
import zipfile,shutil
DEST=H.parent/'Release-2026-12-21'/'013-Tidemarch'
files=DEST/'Private'
receipt=DEST/'Receipts'
for folder in [files,receipt]:folder.mkdir(exist_ok=True,parents=True)
archive=json.loads((W/'archive-report.json').read_text())
check=R/'Source-rebuild.md'
check.write_text('''# 013 · Source recovery

The isolated geometry rebuild reproduced all 108 GLBs, Parts.csv, Parts.json and Placement.json byte for byte. The native rebuild regenerated the 100 item photographs, catalogues and Blender files. The worktable was rebuilt from its source code, fonts and original finished scene photography. Six freshly saved Blender files and their dependent checksum list have different bytes. All other 237 files matched the 244-member release. The fresh Blender re-open state reports and GLB import reports were identical to production. See Recovery-check.json.

The comparison reused the finished scene photography in the guide. The independent rebuild did not repeat the full 96-frame rendering pass. The exact delivered archive has its own hash and is backed up independently of this recovery exercise. The private scene photo workflow remains available under Source.
''')
assert sha(H/archive['name'])==archive['sha256']
selected=[]
def record(p):
 info=dict(name=p.name,path=str(p),bytes=p.stat().st_size,sha256=sha(p))
 assert info['bytes']<104857600
 selected.append(info)
def zipgroup(label,base,sources):
 out=files/('Tidemarch-'+label+'-v1.0.0.zip');entries=[]
 with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=8) as z:
  for p in sorted(sources):
   if not p.is_file() or p.name.startswith('.'):continue
   assert not p.is_symlink()
   rel='Tidemarch-'+label+'/'+p.relative_to(base).as_posix()
   z.write(p,rel);entries.append((rel,p))
 with zipfile.ZipFile(out) as z:
  assert z.testzip() is None
  for rel,p in entries:assert hashlib.sha256(z.read(rel)).hexdigest()==sha(p)
 print(label,len(entries),out.stat().st_size);record(out)
for file in [archive['name'],'Tidemarch/Blender/Tidemarch.blend','Tidemarch/Blender/Tidemarch-Parts.blend','Tidemarch/GLB/Tidemarch-Travel.glb','Tidemarch/GLB/Tidemarch.glb','Listing/Media/01-Itch-cover.jpg','Listing/Media/02-Gumroad-cover.jpg','Listing/Media/19-Tread.mp4','Tidemarch/ART-LICENCE.txt','Tidemarch/SOFTWARE-LICENCE.txt']:record(H/file)
zipgroup('Production-source',R/'Source',(R/'Source').rglob('*'))
zipgroup('Evidence',R,[p for p in R.rglob('*') if 'Source' not in p.relative_to(R).parts])
zipgroup('Listing',H/'Listing',(H/'Listing').rglob('*'))
zipgroup('Integration',H/'Integration',[p for p in (H/'Integration').iterdir() if 'preview' not in p.name.lower()])
for p in [R/'Report.md',R/'Channels.md',R/'Design.md',H/'Listing/Itch-EN.md',H/'Listing/Gumroad-EN.md']:record(p)
assert len({s['name'] for s in selected})==len(selected)
index=files/'Tidemarch-manifest-v1.0.0.json'
index.write_text(json.dumps(dict(product='Tidemarch',version='1.0.0',release='013',date='2026-12-21',files=[{k:v for k,v in item.items() if k!='path'} for item in selected]),indent=2)+'\n')
record(index)
(W/'private-backup.json').write_text(json.dumps(selected,indent=1)+'\n')
shutil.copy2(D/'release/Receipt.md',receipt/'013-Publication-status.md')
print('Backup assets',len(selected),sum(e['bytes'] for e in selected))
