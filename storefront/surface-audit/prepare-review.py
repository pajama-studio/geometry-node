"""Materialize a private, non-deployed review overlay in a NEW folder. Python 3.10+."""
from pathlib import Path
import argparse,hashlib,json,os,re,sys,tempfile
def expect(value,reason):
 if not value:raise RuntimeError(reason)
def sha(data):return hashlib.sha256(data).hexdigest()
def load(p):return json.loads(p.read_bytes())
def strict_patch(raw,patch,target):
 base=raw.decode().splitlines(keepends=True);p=patch.read_text().splitlines(keepends=True)
 expect([k.strip()for k in p[:2]]==['--- a/'+target,'+++ b/'+target],'Unexpected patch target')
 result=[];pos=0;i=2
 while i<len(p):
  m=re.fullmatch(r'@@ -(\d+),(\d+) \+(\d+),(\d+) @@',p[i].strip())
  expect(m,'Unsupported patch hunk')
  start,count,dest,total=map(int,m.groups());i+=1
  expect(start-1>=pos,'Overlapping hunks')
  result.extend(base[pos:start-1]);pos=start-1
  expect(len(result)==dest-1,'Destination mismatch')
  while i<len(p)and not p[i].startswith('@@ '):
   op,txt=p[i][0],p[i][1:]
   expect(op in ' +-','Unsupported edit')
   if op in ' -':
    expect(pos<len(base)and base[pos]==txt,'Wrong patch context')
    pos+=1
   if op in ' +':result.append(txt)
   i+=1
  expect(pos==start+count-1 and len(result)==dest+total-1,'Wrong hunk size')
 result.extend(base[pos:])
 return ''.join(result).encode()
def produce(mw,target,root):
 mw=mw.resolve(strict=True);target=target.resolve();root=root.resolve(strict=True)
 expect(not target.is_relative_to(mw) and not mw.is_relative_to(target),'Choose a path outside the repository')
 expect(not target.exists()and not target.is_symlink(),'Output folder must not already exist')
 expect(target.parent.is_dir(),'Output parent folder missing')
 def read_data(folder,k,hash):
  file=(folder/k).resolve(strict=True);expect(file.is_relative_to(folder),'Unexpected file path')
  raw=file.read_bytes();expect(sha(raw)==hash,'Changed file '+str(k)+'. Recheck the current revision.')
  return raw
 candidate=root/'Candidates';geo=candidate/'Mini-World';harbour=candidate/'Harbour';country=candidate/'Longwind'
 check=load(root/'Evidence/Breakdown/Terrain-refresh.json');baseline=load(harbour/'Expected-inputs.json')
 for k,v in check['inputs'].items():read_data(mw,k,v)
 for k in ['web/quay.json','tools/quay.py','web/public/art/prop3.mw','web/library.json','web/wind.js']:read_data(mw,k,baseline[k])
 original=json.loads(read_data(mw,'web/library.json',baseline['web/library.json']))
 edits=load(geo/'registry-changes.json');data=load(geo/'packet-checks.json');pending={};touched=set()
 expect(len(data)==207 and len(edits)==232,'Bad registry update size')
 for row in data:
  k=row['source']
  expect(re.fullmatch(r'scene/[A-Za-z0-9_.-]+\.(?:mesh\.gz|mw)',k),'Unexpected model path')
  read_data(mw,'web/public/'+k,row['sha256'])
  pending['web/public/'+k]=read_data(geo,k,row['afterSHA256'])
  for alias in row['aliases']:
   ref=original['registry'][alias];new=edits[alias]
   expect(alias not in touched and ref==row['original']and row['revised']==new and 'scene/'+new['file']==k,'Unexpected registry value '+alias)
   touched.add(alias)
 expect(touched==set(edits),'Alias list mismatch')
 original['registry'].update(edits)
 pending['web/library.json']=(json.dumps(original,ensure_ascii=False,separators=(',',':'))+'\n').encode()
 k='tools/quay.py';after=baseline['afterSHA256']
 pending[k]=strict_patch(read_data(mw,k,baseline[k]),harbour/'Quay-source.patch',k)
 expect(sha(pending[k])==after[k],'Quay recipe changed')
 k='web/quay.json';layout=json.loads(read_data(mw,k,baseline[k]));tested=set()
 for change in load(harbour/'Quay-data.patch.json'):
  addr=change['path'];expect(addr in ['/props/452','/blocks/0'],'Unexpected JSON target')
  _,kind,i=addr.split('/');i=int(i)
  if change['op']=='test':
   expect(addr not in tested and layout[kind][i]==change['value'],'Wrong layout');tested.add(addr)
  elif change['op']=='replace'and addr in tested:layout[kind][i]=change['value']
  else:raise ValueError('Unsupported layout edit')
 expect(len(tested)==2,'Missing layout edits')
 pending[k]=(json.dumps(layout,ensure_ascii=False,separators=(',',':'))+'\n').encode()
 k='art/prop3.mw';pending['web/public/'+k]=read_data(harbour,k,after[k])
 meta=load(country/'Source-hashes.json');k='web/country.js'
 expect(meta['file']==k,'Bad country recipe')
 pending[k]=strict_patch(read_data(mw,k,meta['input']),country/'Country-structures.patch',k)
 expect(sha(pending[k])==meta['candidate'],'Country recipe changed')
 expect(len(pending)==212,'Unexpected payload')
 entries=[dict(name=k,bytes=len(b),sha256=sha(b)) for k,b in sorted(pending.items())]
 proof=dict(appliedToLiveGame=False,files=len(entries),sceneFiles=len(data),registryEntries=len(touched),sourceCheck=check['scanUTC'],outputs=entries)
 with tempfile.TemporaryDirectory(dir=target.parent)as d:
  tmp=Path(d)/'output';tmp.mkdir()
  for k,b in pending.items():
   out=tmp/k;expect(out.resolve().is_relative_to(tmp.resolve()),'Invalid staged path')
   out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(b)
   expect(out.read_bytes()==b,'Readback failed')
  (tmp/'STAGED.json').write_text(json.dumps(proof,indent=1)+'\n')
  expect(not target.exists(),'Output already exists')
  tmp.rename(target)
 print('Staged 212 files for review. The reference project has not been changed.')
 return proof
if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('reference',type=Path,help='Mini World project root. Read only.')
 parser.add_argument('output',type=Path,help='New folder outside the project, under an existing parent')
 args=parser.parse_args()
 produce(args.reference,args.output,Path(__file__).resolve().parent)
