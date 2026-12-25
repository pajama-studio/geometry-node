"""Fix duplicated terminal caps in the two strokes of the first shop letter."""
from report import *
import shutil,subprocess,difflib
base=Path(os.environ['OUT'])/'010-Boardwalk'/'Verification'/'Source'
scratch=W/'shop'
prep=W/'shop-prep'
scratch.mkdir(parents=True,exist_ok=True)
for f in [*base.glob('*.py'),*base.glob('*.txt')]:shutil.copyfile(f,scratch/f.name)
for folder in ('prints','tops'):
 shutil.copytree(Path('../boardwalk/build')/folder,prep/folder,dirs_exist_ok=True)
f=scratch/'boardshop.py';old=f.read_text()
assert 'for p in set(chain):front_h(h,p' in old
new=old.replace('  for seq in glyph[k]:','  terminals=set()\n  for seq in glyph[k]:').replace('   for p in set(chain):front_h(h,p','   for p in sorted(set(chain)-terminals):front_h(h,p').replace('b=tip*.46)\n','b=tip*.46)\n   terminals.update(chain)\n')
assert new.count('terminals')==3
f.write_text(new)
review=QA/'Candidates'/'Boardwalk-Sign';review.mkdir(parents=True,exist_ok=True)
(review/'Sign.patch').write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),'a/boardshop.py','b/boardshop.py')))
env=dict(os.environ,W=str(prep),OUT=str(W/'sign-export'),BOARD_CPU='1',BLENDER_USER_CONFIG=str(W/'config'),BLENDER_USER_SCRIPTS=str(W/'scripts'))
subprocess.run(['nice','-n','14',os.environ['BL'],'-b','--factory-startup','--disable-autoexec','-t','3','--python-exit-code','1','--python-expr','import os,sys;sys.path.insert(0,os.getcwd());sys.dont_write_bytecode=True','-P','boardshop.py'],cwd=scratch,env=env,check=True)
shutil.copyfile(W/'sign-export'/'Boardwalk'/'Boardwalk-Shop.glb',review/'Boardwalk-Shop.glb')
