from report import *
import shutil,subprocess
mw=Path(os.environ['MW'])
stage=W/'stage';(stage/'tools').mkdir(parents=True,exist_ok=True)
for f in ['emit.mjs','native.mjs','pack.mjs','flex.mjs','visibility.cpp']:shutil.copyfile(mw/'tools'/f,stage/'tools'/f)
shutil.copyfile('packs.mjs',stage/'packs.mjs')
if not (stage/'node_modules').exists():(stage/'node_modules').symlink_to(mw/'node_modules',target_is_directory=True)
subprocess.run(['nice','-n','16','node','packs.mjs'],cwd=stage,check=True)
