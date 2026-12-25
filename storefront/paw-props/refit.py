"""Preserve a read-only snapshot before updating the fit of a just-built part.
Never modify earlier standalone builds or unrecognized files.
"""
from batch import *
from datetime import datetime,timezone
STASH=W/'internal-fits'
ITEMS=('file','lite','source','interface','preview')
def backup(r):
 proof=W/'checks'/(r['key']+'.json'); data=json.loads(proof.read_text());vault=STASH/r['key']
 if vault.exists():raise Exception('A snapshot already exists')
 vault.mkdir(parents=True)
 for f in ITEMS:
  old=ROOT/r[f];assert digest(old)==data['hashes'][f]
  (vault/r[f]).parent.mkdir(exist_ok=True)
  shutil.copy2(old,vault/r[f])
  assert digest(old)==digest(vault/r[f])
 shutil.copy2(proof,vault/'first.json')
def publish(r):
 accept(r);vault=STASH/r['key']; old=json.loads((vault/'first.json').read_text()); active=json.loads((W/'checks'/(r['key']+'.json')).read_text())
 for a in ITEMS:
  source=DEST/r[a];dest=ROOT/r[a];earlier=vault/r[a]
  assert digest(earlier)==old['hashes'][a] and digest(source)==active['hashes'][a] and digest(dest)in (digest(source),digest(earlier))
  if a=='interface':
   previous=json.loads(earlier.read_text());current=json.loads(source.read_text())
   for key in ['root','id','clip','frames','duration','units','controls','bindings','nodes','ropes','title','action']:
    assert current.get(key)==previous.get(key),key
 for a in ITEMS:
  source=DEST/r[a];dest=ROOT/r[a]
  tmp=dest.with_name('.'+dest.name+'-partial')
  shutil.copyfile(source,tmp);assert digest(tmp)==digest(source);tmp.replace(dest)
 save(vault/'updated.json',json.dumps(dict(id=active['id'],key=active['key'],timeUTC=datetime.now(timezone.utc).isoformat(),early=old['hashes'],current=active['hashes']),indent=2))
if __name__=='__main__':
 args=sys.argv[1:];rows=args_subset(args[1:]);assert rows and all(r['id'] in (31,38,40,43,44,69,70,77,81,82,86,88,89)for r in rows)
 for r in rows:{'backup':backup,'update':publish}[args[0]](r)
 if args[0]=='update':index()
