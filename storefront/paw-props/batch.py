"""Build a contiguous batch. Only explicit local 'hand' copies to the integration directory."""
import os,sys,subprocess,hashlib,shutil,time
from publish_local import *
from collections import defaultdict
from pathlib import Path
def do(cmd,env=None):
 print('RUN',*cmd,flush=True)
 subprocess.run(cmd,check=True,env=env,cwd=BASE)
def blender(args,fo):
 env=os.environ.copy()
 env['BLENDER_USER_CONFIG']=str(W/'conf')
 do(['nice','-n','12',env.get('BL','/Applications/Blender5.app/Contents/MacOS/Blender'),'-b','--factory-startup','--disable-autoexec','-t',env.get('RENDER_THREADS','4'),'--python-exit-code','1','--python-expr','import os,sys;sys.dont_write_bytecode=True;sys.path.insert(0,os.getcwd())','-P','produce.py','--',fo,*args],env)
def gate(rows,rep):
 paths=[str(DEST/r[f])for f in ['file','lite']for r in rows]
 do(['node',str(BASE.parent/'surface-audit/inspect-glb.cjs'),*paths,'--frames','7','--strict','--out',str(rep)])
 samples=json.loads((rep/'Report.json').read_text())['rows']
 info=defaultdict(lambda:defaultdict(int))
 for r in samples:
  for k in ['zero','fullSame','fullOpposite','partialSame','partialOpposite','closeSame','closeOpposite','tiny','bitSame','bitOpposite','repeatedCorner']:
   info[r['sourceSHA256']][k]=max(info[r['sourceSHA256']][k],r[k])
 for row in rows:
  doc=json.loads((DEST/row['interface']).read_text())
  out={}
  for tag,d in zip(('file','lite'),doc['files']):
   h=d['sha256'];assert h in info
   out[tag]=dict(sha256=h,samples=8,**dict(info[h]))
  save(W/'checks'/(row['key']+'-ties.json'),json.dumps(out,indent=2))
 if any(q['partialSame']+q['partialOpposite']+q['closeSame']+q['closeOpposite'] for q in info.values()):do([sys.executable,'surfaces.py',str(rep)])
def accept(r):
 k=r['key'];shas={x:digest(DEST/r[x])for x in ('file','lite','interface','source','preview')}
 rds=lambda t:json.loads((W/'checks'/(k+'-'+t+'.json')).read_text())
 t=rds('ties');a=rds('glb');n=rds('blend');j=rds('runtime')
 assert a['previewSha']==shas['preview'] and n['sourceSHA256']==shas['source']
 states=[]
 for i,tag in enumerate(('file','lite')):
  v=t[tag]
  assert shas[tag]==v['sha256']==a[tag]['sha256']==j['variants'][i]['sha256'],k+' outdated '+tag
  checks=('zero','fullSame','fullOpposite','partialSame','partialOpposite','closeSame','closeOpposite','bitSame','bitOpposite','repeatedCorner')
  assert not any(v[q]for q in checks),(k,tag,v)
  z=json.loads((W/(k+('-Lite' if i else '')+'-structure.json')).read_text())
  assert not z['issues'] and z['triangles']==j['variants'][i]['triangles'],(k,z['issues'][:1])
  states.append(z)
 stamp=dict(id=r['id'],key=k,ready=True,hashes=shas,runtime=j,native=n,reimport=a,surfaces=t,structures=states)
 save(W/'checks'/(k+'.json'),json.dumps(stamp,indent=2))
 print('OK',r['id'],k,flush=True)
def main():
 args=sys.argv[2:];rows=args_subset(args)
 assert rows
 mode=sys.argv[1]
 rep=W/('scan'+str(rows[0]['id'])+'-'+str(rows[-1]['id']))
 (W/'checks').mkdir(parents=True,exist_ok=True)
 if mode in ('all','make','preflight'):
  for r in rows:create(r)
 if mode in ('all','preflight','runtime'):do(['node','runtime.cjs',*args])
 if mode in ('all','preflight','gate'):gate(rows,rep)
 if mode in ('all','preflight','structure'):
  do([sys.executable,'audit.py',*[r['key']for r in rows]])
 if mode in ('all','blend','glb','still','back','source'):blender(args,'all' if mode=='source' else mode)
 if mode in ('accept','hand'):
  for r in rows:accept(r)
 if mode=='hand':
  for r in rows:deliver(r)
  index()
if __name__=='__main__':main()
