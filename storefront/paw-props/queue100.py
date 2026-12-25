"""Studio progress ledger. Replaces only our catalogue files. A row becomes ready only after its files have been checked."""
import json,os,sys,hashlib
from pathlib import Path
BASE=Path(__file__).parent.resolve()
ROOT=Path(os.environ.get('OUT',BASE/'build'/'handoff'))/'Cat100'
DEST=BASE/'build'/'kit'
SERIES=['Wharf training','Chase and pounce','Treat puzzles','Supper time','Places to sleep','Grooming room','Travelling cats','Paths and portals','Postal shift','Island play']
def read():
 rows=[]
 for i,line in enumerate((BASE/'programme.tsv').read_text().splitlines(),1):
  k,zh,en,a,b=line.split('|')
  f=f'{i:03d}-{k}'
  rows.append(dict(id=i,series=(i-1)//10+1,group=SERIES[(i-1)//10],key=k,title=zh,titleEn=en,action=a,actionEn=b,file=f'GLB/{f}.glb',lite=f'Lite/{f}.glb',source=f'Blender/{f}.blend',interface=f'Rig/{f}.json',preview=f'Preview/{f}.jpg',clip=k+'Demo'))
 assert len(rows)==100 and len(set(x['key'] for x in rows))==100
 return rows
ROWS=read()
def save(path,data):
 path.parent.mkdir(exist_ok=True,parents=True)
 temp=path.with_name('.'+path.name+'.new')
 temp.write_text(data);temp.replace(path)
def index():
 count=0;lines=['# Paw Island · 100 animated cat props','', 'Local production index. Every file path is relative to this folder. Ready means the GLBs, rig data, editable source and preview are available. Unfinished entries describe planned motion only.','']
 for row in ROWS:
  if row['id']%10==1:lines+=['','## '+row['group'],'']
  done=all((ROOT/row[n]).is_file()for n in ('file','lite','source','interface','preview'))
  row['ready']=done
  if done:
   doc=json.loads((ROOT/row['interface']).read_text())
   row['sha256']=doc['files'][0]['sha256'];row['duration']=doc['duration'];count+=1
  lines.append('- ['+('x'if done else' ')+'] '+f"{row['id']:03d}"+' · '+row['title']+' / '+row['titleEn']+' — '+row['action']+' · '+row['actionEn'])
 save(ROOT/'index.json',json.dumps(ROWS,indent=2,ensure_ascii=False)+'\n')
 save(ROOT/'PLAN.md','\n'.join(lines)+'\n')
 save(ROOT/'README.md',f"""# Paw Island · Animated Cat Props

{count} of 100 sets are ready. Use the ready field in [index.json](index.json). See [PLAN.md](PLAN.md) for the bilingual shot list. During production, only rows marked ready have all files. The root ScratchTree.glb outside Cat100 stays unanimated for live game integration.

- GLB holds standalone full models. Each asset contains its own action clip and a stable installation root.
- Lite holds one alternative per asset. Load one detail level at a time. The motion and anchor names are shared.
- Rig lists positions and controls in metres, +Y up, +Z facing the yard. Stop any active animation before manipulating the same controls independently.
- Blender contains editable models with custom properties on the named root. Blender uses +Z up and -Y forward.
- Preview contains images rendered from the exported assets. No game scripts or cats are included.

These local files are for review. No publishing or licensing decision is implied.
""")
 print('READY',count,'/',len(ROWS))
if __name__=='__main__':index()
