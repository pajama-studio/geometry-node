from seal import *
from pathlib import Path
def gethashes(f):
 return {row.split('  ',1)[1]:row.split('  ',1)[0] for row in f.read_text().splitlines()}
prev=gethashes(W/'recover/rechecked/Manifest-before.txt')
current=gethashes(K/SUM)
assert prev.keys()==current.keys()
delta=[k for k in current if prev[k]!=current[k]]
assert all(re.fullmatch(r'Studio/Actions/[0-9]{3}/0.webp',name)for name in delta),[k for k in delta if not k.endswith('/0.webp')]
assert 'Studio/Actions/001/0.webp' not in delta
for name,value in current.items():assert digest(W/'unpacked/Shop-Cats'/name)==value
put(W/'check'/'mug-correction.json',dict(checked=len(current),changed=len(delta),onlyActionZeroWebp=True,actorBytesUnchanged=True,notes='Re-rendered the paid action-strip mug thumbnails in Z-up orientation after correcting the staging scale. Pip has unit scale and was already correct. Byte comparisons of the two extractions confirm unchanged model, studio code, guide and other artwork.'))
print('Only adjusted cup thumbnails plus their manifest changed',len(delta),len(prev))
