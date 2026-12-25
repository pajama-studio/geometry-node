"""Rebuild the square gallery experiment in a separate scratch directory."""
from report import *
import shutil,subprocess,hashlib,difflib
O=Path(os.environ['OUT'])
source=O/'Lighthouse-100'/'Verification'/'Source'
temp=W/'gallery';temp.mkdir(exist_ok=True,parents=True)
for f in source.iterdir():
 if f.suffix in ('.py','.json','.txt'):shutil.copyfile(f,temp/f.name)
f=temp/'lights.py';initial=f.read_text()
needle='for x in range(5):b.box(((x/2-1)*r,0,.472),(.063,.063,.97),dark)'
assert initial.count(needle)==1
altered=initial.replace(needle,'# Half-open run. The next side owns the corner at +r.\n     '+needle.replace('range(5)','range(4)'))
f.write_text(altered)
review=QA/'Candidates'/'Beacon-Atlas-Gallery'
review.mkdir(parents=True,exist_ok=True)
(review/'Gallery.patch').write_text(''.join(difflib.unified_diff(initial.splitlines(True),altered.splitlines(True),'a/lights.py','b/lights.py')))
ids=[]
for r in data('assets'):
 if 'Lighthouses/' in r['source'] and r['tot'][0,0]>0:ids.append(int(Path(r['source']).stem[:3]))
assert len(ids)==39
(temp/'candidate.py').write_text('''from ship import *
ids='''+repr(sorted(ids))+'''
for d in catalog():
 if not d.id in ids:continue
 clean()
 b=make(d)
 g=col(d.file)
 root=install(b,g,tag=d.file);root['Item']=d.file
 selection(list(g.objects))
 glb(TOWERS/(d.file+'.glb'),True)
''')
env=dict(os.environ,W=str(W/'gallery-scratch'),OUT=str(review),BLENDER_USER_CONFIG=str(W/'config'),BLENDER_USER_SCRIPTS=str(W/'scripts'))
subprocess.run(['nice','-n','12',os.environ['BL'],'-b','--factory-startup','--disable-autoexec','-t','3','--python-exit-code','1','--python-expr','import os,sys;sys.path.insert(0,os.getcwd());sys.dont_write_bytecode=True','-P','candidate.py'],cwd=temp,env=env,check=True)
print('Done',len(ids))
