"""Capture internal working files and verify model reproducibility in clean scratch."""
from archive import *
import subprocess,ast
def snapshot():
 target=R/'Source';target.mkdir(parents=True,exist_ok=True)
 allowed={'.py','.cjs','.js','.md','.sh','.css','.html','.txt'}
 for src in D.iterdir():
  if not src.is_file() or src.suffix not in allowed:continue
  if src.suffix=='.py':ast.parse(src.read_text(),filename=src.name)
  if src.suffix=='.sh':subprocess.run(['bash','-n',src],check=True)
  if src.suffix in ('.cjs','.js'):subprocess.run(['node','--check',src],check=True)
  shutil.copy2(src,target/src.name)
 ui=D/'pajama-ui' if (D/'pajama-ui').exists() else D.parent/'pajama-ui'
 for k in ('README.md','pajama.css','bundle.cjs'):
  (target/'pajama-ui').mkdir(exist_ok=True)
  shutil.copy2(ui/k,target/'pajama-ui'/k)
 for dest in target.rglob('*'):
  if not dest.is_file():continue
  assert not dest.is_symlink() and dest.suffix in allowed
  assert not re.search(r'/(Users|home)/[a-zA-Z0-9_-]+/|[a-zA-Z0-9_-]+@gmail\.com',dest.read_text())
 return target
def smoke():
 target=snapshot()
 temp=Path(tempfile.mkdtemp(prefix='replay-',dir=W))
 out=temp/'Output';kit=out/'Boardwalk';blender=os.environ['BL']
 env={**os.environ,'D':str(target),'W':str(temp),'OUT':str(out),'K':str(kit),'M':str(out/'Listing/Media'),'R':str(out/'Verification'),'BLENDER_USER_CONFIG':str(temp/'config'),'BLENDER_USER_SCRIPTS':str(temp/'scripts')}
 for dep in ['webdev','type']:(temp/dep).symlink_to(W/dep,target_is_directory=True)
 def invoke(*args):
  subprocess.run(args,cwd=target,env=env,check=True)
 invoke(sys.executable,'makeprints.py')
 invoke('node','ink.cjs')
 audit={}
 for ext in ['svg','png']:
  files=[f for k in ['prints','tops'] for f in (temp/k).glob('*.'+ext)]
  matched=sum(sha(f.read_bytes())==sha((W/f.relative_to(temp)).read_bytes()) for f in files)
  assert matched==200,(ext,matched)
  audit[ext+'_matches']=matched
 invoke(blender,'-b','-t','8','--factory-startup','--disable-autoexec','--python-exit-code','1','--python-expr','import sys,os;sys.path.insert(0,os.getcwd());sys.dont_write_bytecode=True','-P','export.py','--','files')
 invoke(sys.executable,'indexing.py')
 invoke('node','bundle.cjs')
 reference=W/'verify/Boardwalk'
 files=sorted((kit/'Boards').glob('*.glb'))
 def binary(f):
  b=f.read_bytes();return sha(b[28+struct.unpack_from('<I',b,12)[0]:])
 audit['glb_files']=len(files)
 audit['glb_identical_binary_chunks']=sum(binary(f)==binary(reference/f.relative_to(kit)) for f in files)
 audit['glb_identical_files']=sum(sha(f.read_bytes())==sha((reference/f.relative_to(kit)).read_bytes()) for f in files)
 assert len(files)==audit['glb_identical_binary_chunks']==100,audit
 files=sorted((kit/'Artwork').rglob('*.svg'))
 audit['artwork_files']=sum(sha(f.read_bytes())==sha((reference/f.relative_to(kit)).read_bytes()) for f in files)
 assert audit['artwork_files']==300
 keys=['START.html','Guide/Pajama.css','Guide/Bench.js','Guide/Boardwalk.css','Guide/FONT-LICENCES.txt']
 audit['ui_identical']=[f for f in keys if sha((kit/f).read_bytes())==sha((reference/f).read_bytes())]
 assert set(keys)==set(audit['ui_identical']),audit
 (R/'Checks/Rebuild.json').write_text(json.dumps(audit,indent=2))
 print('Rebuilt in fresh scratch',audit)
if __name__=='__main__':smoke()
