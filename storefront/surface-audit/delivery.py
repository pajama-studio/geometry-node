"""Stage an optional overlay after checking the input packet hashes and original alias table."""
from report import *
import shutil,hashlib
root=Path(os.environ['MW'])/'web'
name=QA/'Candidates'/'Mini-World'
def verify(folder):
 hist=json.load(open(folder/'packet-checks.json'))
 index=json.load(open(folder/'registry-changes.json'))
 files={e.relative_to(folder).as_posix() for e in (folder/'scene').iterdir()}
 assert files=={p['source']for p in hist}
 assert {p.name for p in folder.iterdir()}=={'packet-checks.json','registry-changes.json','scene'}
 for entry in hist:
  name=entry['source']
  assert entry['sha256']==hashlib.sha256((root/'public'/name).read_bytes()).hexdigest(),name
  assert entry['afterSHA256']==hashlib.sha256((folder/name).read_bytes()).hexdigest(),name
  for label in entry['aliases']:
   assert index[label]==entry['revised'],(label,entry['revised'])
 print('Verified',folder.name,len(hist),len(index))
 return hist
if __name__=='__main__':
 new=verify(W/'selection')
 if name.exists():
  old=verify(name)
  assert len(old)==49 and not (W/'early').exists()
  shutil.move(str(name),str(W/'early'))
 shutil.copytree(W/'selection',name)
 verify(name)
