"""Copy just the sixteen approved examples after their Blender and writer checks agree."""
from pathlib import Path
import os,json,hashlib,shutil
qa=Path(os.environ['QA'])
folder=qa.parent/'Duet-Examples'
folder.mkdir(exist_ok=True)
summary=json.loads((qa/'Exports.json').read_text())
assert summary['summary']['presets']==16
for i,c in enumerate(summary['cases'][:16],1):
    src=Path(os.environ['DW'])/'tests'/c['name']
    proof=json.loads((qa/'Blender'/('%02d.json'%i)).read_text())
    assert proof['sha256']==c['sha256']==hashlib.sha256(src.read_bytes()).hexdigest()
    assert proof['frames']==97 and proof['worst_mm']<.1 and proof['minimum_projected_gap_mm']>=119.9
    dst=folder/src.name
    if not dst.is_file() or dst.read_bytes()!=src.read_bytes():shutil.copyfile(src,dst)
    assert src.read_bytes()==dst.read_bytes()
print('VERIFIED 16 examples')

