from produce import *
import produce
folder=Path(os.environ['PAW_BUYER'])
produce.DEST=folder
records=[]
for r in ROWS:
 k=r['key']
 check=json.loads((folder/r['interface']).read_text())
 stats={'id':r['id'],'key':k}
 for tag in ['file','lite']:
  a=compare(r,tag)
  assert a['sha256']==digest(folder/r[tag])
  assert a['triangles']==check['files'][int(tag=='lite')]['triangles']and a['poseCount']==6
  stats[tag]=a
 records.append(stats)
 if len(records)%10==0:print('GLB pair',len(records),'imported',flush=True)
save_json(W/'shops'/'commercial-glb.json',records)
