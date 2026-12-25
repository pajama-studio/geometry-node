"""Embed numerical envelopes for the exact original source and verify the standalone add-on."""
from pathlib import Path
import os,json,shutil,zipfile,hashlib,pprint,re
root=Path(os.environ['ARENA'])
dst=root/'Director'
dst.mkdir(exist_ok=True,parents=True)
qa=Path(os.environ['QA'])
checks=Path(os.environ['SQA'])
base=Path(os.environ['TW'])/'Readback/Town-at-Work'
src=Path(__file__).resolve().parent
arch=Path(os.environ['TX'])/'Town-at-Work-v1.0.0.zip'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
envelope=json.loads((qa/'Envelope.json').read_text())
assert sha(arch)==envelope['source']
catalogue=base/'Catalogue.json'
roles=json.loads(catalogue.read_text())['roles']
movies=[];limits=[]
with zipfile.ZipFile(arch)as z:
    assert z.read('Town-at-Work/Catalogue.json')==catalogue.read_bytes()
    for n,(p,c)in enumerate(zip(roles,envelope['actors']),1):
        assert n==p['number']==c['n']
        if (n-1)%10==0:
            assert sha(base/p['motion_file'])==c['motion_sha256']
            assert (base/p['motion_file']).read_bytes()==z.read('Town-at-Work/'+p['motion_file'])
            movies.append((p['motion_file'],c['motion_sha256']))
        assert movies[-1]==(p['motion_file'],c['motion_sha256'])
        limits.append((p['code'],p['job'],p['person'],p['moment'],p['frame'],tuple(c['high'][:3]),tuple(c['low'][3:])))
verified=json.loads((checks/'Stories/Exports.json').read_text())
assert verified['cases'][:16]==json.loads((qa/'Exports.json').read_text())['cases'][:16]
assert sorted(row[k]for row in verified['cases']for k in ('left','right'))==list(range(1,101))
presets=[]
for row in verified['cases']:
    a,b,d,o,g=[row[k]for k in ('left','right','delay','angle','extra')]
    cue='%03d/%03d/%s/%d/%d'%(a,b,('+'if d>0 else '')+str(d),o,g)
    presets.append((row['title'],cue,row['story']))
assert len(limits)==100 and len(movies)==10 and len(presets)==50
code=(src/'town_duets.template.py').read_text()
for key,block in [('DIGEST',sha(catalogue)),('MOTIONS',movies),('ROLES',limits),('PRESETS',presets)]:
    token='__'+key+'__';assert code.count(token)==1
    code=code.replace(token,pprint.pformat(block,width=160,compact=False))
assert not re.search(r'[\u3400-\u9fff]|/Users/|/private/var|\.codex/|@gmail\.com',code)
name=dst/'town_duets.py'
compile(code,name.name,'exec')
name.write_text(code)
shutil.copyfile(base/'Add-on/GPL-3.0-or-later.txt',dst/'GPL-3.0-or-later.txt')
proof=dict(addon_sha256=sha(name),catalogue_sha256=sha(catalogue),actors=len(limits),motions=movies,presets=presets,source=envelope['source'])
(checks/'Inputs.json').write_text(json.dumps(proof,indent=1))
print('COMPILED',name.name,name.stat().st_size,sha(name))

