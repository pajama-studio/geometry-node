"""Private reference index. No reference photographs, textures or tracing feed the product."""
from bs4 import BeautifulSoup
from pathlib import Path
import os,subprocess,time,sys,urllib.parse as url,json,re,hashlib
base=Path(os.environ['W'])/'refs'
base.mkdir(exist_ok=True,parents=True)
regions={'ME':'Maine','MI':'Michigan','MD':'Maryland','NC':'North_Carolina','CA':'California','NJ':'New_Jersey','FL':'Florida','WA':'Washington_(state)','MA':'Massachusetts','EN':'England','SC':'Scotland','FR':'France','IE':'Ireland','NL':'the_Netherlands','DE':'Germany','JP':'Japan','CN':'Canada','AU':'Australia','NO':'Norway','NZ':'New_Zealand'}
def get(link,file):
 if file.is_file() and file.stat().st_size>500:return True
 part=file.with_suffix('.part')
 r=subprocess.run(['curl','-sfL','--connect-timeout','6','--max-time','14','-o',str(part),'-w','%{http_code}',link],capture_output=True)
 if r.returncode==0 and part.is_file() and part.stat().st_size>500:
  part.replace(file);return True
 print('unavailable',r.stdout.decode()[:9],file.name,flush=True)
 if r.stdout==b'429': time.sleep(68)
 return False
def index():
 db={}
 for code,loc in regions.items():
  url0="https://en.wikipedia.org/wiki/List_of_lighthouses_in_"+loc
  f=base/(loc+'.html')
  if not get(url0,f):continue
  s=BeautifulSoup(f.read_text(),'html.parser')
  n=0; seen=set()
  for tr in s.select("table.wikitable tr"):
   ims=tr.select('img')
   ims=[im for im in ims if im.get('src') and 'commons/' in im['src'] and re.search(r'\.jpe?g',im['src'],re.I) and int(im.get('width','80'))>35]
   if not ims:continue
   im=ims[0]
   name=next((' '.join(c.stripped_strings) for c in tr.find_all(['th','td'],recursive=False) if len(' '.join(c.stripped_strings))>1 and not c.select_one('img')),'').split('[')[0].strip()
   if not name:continue
   urls=[im['src']]+[q.strip().split(' ')[0] for q in im.get('srcset','').split(', ') if q]
   urls=[url.urljoin(url0,u) for u in urls]
   pick=next((u for u in urls if re.search(r'/(250|330|320)px-',u)),urls[-1])
   file=pick.split('/thumb/')[-1].split('/')[2] if '/thumb/' in pick else pick.split('/')[-1]
   if file in seen:continue
   seen.add(file)
   cite='https://commons.wikimedia.org/wiki/File:'+file
   n+=1; key=code+str(n)
   db[key]=dict(label=name,photo=cite,source=url0,url=pick,alt=urls[0])
  print(code,n,', '.join(k+' '+i['label'][:23] for k,i in list(db.items())[-min(n,3):]) if n else 'no photos',flush=True)
  (base/'photos.json').write_text(json.dumps(db,ensure_ascii=False,indent=1))
  time.sleep(4)
def download(keys):
 db=json.loads((base/'photos.json').read_text())
 from PIL import Image
 for k in keys:
  if k not in db:continue
  dest=base/(k+'.jpg')
  if dest.exists():continue
  if get(db[k]['url'],dest) or (db[k]['alt']!=db[k]['url'] and get(db[k]['alt'],dest)):
   with Image.open(dest) as im: im.verify()
   print(k,end=' ',flush=True)
   time.sleep(4.8)
def show(keys):
 db=json.loads((base/'photos.json').read_text())
 for prefix in keys:
  print(' / '.join(k+' '+re.sub(r'\b(lighthouse|light|Head Light|light station|feu|phare de|leuchtturm|east pierhead|range rear|point light|Range lights|Phare|feu de)\b','',re.sub(r'\s+',' ',v['label']),flags=re.I).strip()[:32] for k,v in db.items() if k.startswith(prefix)))
if __name__=='__main__':
 if sys.argv[1]=='index':index()
 if sys.argv[1]=='get':download(sys.argv[2:])
 if sys.argv[1]=='show':show(sys.argv[2:])
