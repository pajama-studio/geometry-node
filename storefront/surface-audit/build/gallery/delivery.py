"""Collect separate private verification and storefront files. Never edit the customer product."""
from craft import *
from package import sha, inspect
from PIL import Image
from html.parser import HTMLParser
from urllib.parse import urlsplit
import numpy as np,re,csv,shutil,subprocess,tempfile,zipfile,ast
T=R/'Tests';src=R/'Source';L=OUT/'Listing';U=W/'reopened'
def put(p,q):
 assert p.is_file(),p
 q.parent.mkdir(parents=True,exist_ok=True)
 if p.resolve()!=q.resolve():shutil.copy2(p,q)
 assert sha(p)==sha(q)
def j(p):return json.loads(p.read_text())
def write(p,v):p.write_text(json.dumps(v,indent=2)+'\n')
def layout():
 # Exercise the source-only layout entry point in a new empty location.
 with tempfile.TemporaryDirectory(prefix='layout-',dir=W) as temp:
  target=Path(temp)/'fresh'
  env=os.environ.copy();env.update(LAYOUT_ONLY='1',PYTHON=sys.executable)
  proc=subprocess.run(['bash',str(src/'rebuild.sh'),str(target)],env=env,capture_output=True,text=True,timeout=600)
  assert proc.returncode==0,proc.stdout[-500:]+proc.stderr[-300:]
  details={};root=target/'work'
  for f in ('design','map','groves','amenities','earth'):
   a=W/(f+'.json');b=root/a.name
   assert j(a)==j(b),f
   details[a.name]=dict(same_data=True,sha256=sha(a),new_sha256=sha(b))
  a=np.load(W/'terrain.npz');b=np.load(root/'terrain.npz')
  for k in a.files:
   assert np.array_equal(a[k],b[k]),k
   details['terrain.npz/'+k]=dict(same_data=True,shape=list(a[k].shape),sha256=hashlib.sha256(a[k].tobytes()).hexdigest())
  write(T/'Fresh-layout.json',details)
def source():
 for f in sorted(D.iterdir()):
  if not f.is_file() or f.suffix not in ('.py','.cjs','.js','.css','.txt','.sh','.html','.json','.md','.csv'):continue
  if f.name in {'probegeo.py','research.py','townprobe.py','contact.cjs'}:continue
  if f.suffix=='.py':ast.parse(f.read_text())
  if f.suffix in ('.js','.cjs'):subprocess.run(['node','--check',str(f)],check=True)
  put(f,src/f.name)
 for f in ['models.json','harbour.json','design.json','amenities.json','map.json','groves.json','terrain.npz']:
  put(W/f,src/'Controls'/f)
 put(R/'Photo-index.csv',src/'Photo-index.csv')
 subprocess.run(['bash','-n',str(src/'rebuild.sh')],check=True)
 layout()
def media():
 for f in ['Listing-EN.md','Market-notes.md','Seller-notes.md']:put(D/f,L/f)
 for a,b in [('04-In-town','25-In-town'),('05-Solo','26-Solo')]:put(U/'Browser'/(a+'.jpg'),M/(b+'.jpg'))
 images=[]
 for p in sorted(M.glob('*.jpg')):
  im=Image.open(p);wh=im.size
  assert not im.getexif();im.verify()
  if p.name.startswith('13-'):assert wh==(1260,1000)
  if p.name.startswith('14-'):assert wh==(2560,1440)
  if p.name.startswith('16-'):assert wh==(1440,1440)
  images.append(dict(file=p.name,width=wh[0],height=wh[1],bytes=p.stat().st_size,sha256=sha(p)))
 assert len(images)==26
 write(T/'Stills.json',images)
 for p in L.glob('*.md'):
  for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):
   if not link.startswith('https://'):assert (p.parent/link).is_file(),(p.name,link)
def tests():
 for f in ('Roundtrip','Browser','Independent-reader'):put(U/(f+'.json'),T/(f+'.json'))
 for f in ('earth','gltf-tests','supports','road-supports','topography'):put(W/(f+'.json'),T/(f+'.json'))
 for f in (U/'Browser').glob('*.jpg'):put(f,T/'Browser'/f.name)
 assert len(list((T/'Browser').glob('*.jpg')))==14
 assert len(list((T/'Reverse').glob('*.jpg')))==len(list((T/'Reimport').glob('*.jpg')))==150
 assert not any(v['issues'] or len(v['clusters'])!=1 for v in j(T/'supports.json'))
 assert not any(v['issues'] for v in j(T/'road-supports.json'))
 assert not any(j(T/'earth.json')[k] for k in ('pad_issues','lane_issues','vessel_issues'))
 assert len(j(T/'Independent-reader.json')['files'])==len(j(T/'gltf-tests.json'))==151
 assert len(j(T/'Roundtrip.json')['standalone'])==150
 assert j(T/'Browser.json')['routes']==dict(n=150,faults=[])
 manifest=j(R/'Manifest.json')
 for v in j(T/'Browser.json')['downloads']:assert v['sha256']==manifest['paths'][v['file']]['sha256']
 # Check every local image and link in the private visual review.
 class Index(HTMLParser):
  def __init__(self):super().__init__();self.files=[];self.records=[];self.ids=[];self.refs=[]
  def handle_starttag(self,t,attrs):
   props=dict(attrs)
   if 'id' in props:self.ids.append(props['id'])
   for k in ['href','src']:
    if k in props:
     q=urlsplit(props[k])
     if q.scheme:
      assert q.netloc=='commons.wikimedia.org';self.records.append(props[k])
     elif q.path:
      assert (R/q.path).is_file(),q.path
      self.files.append(q.path)
     elif q.fragment:self.refs.append(q.fragment)
 x=Index();x.feed((R/'Inspection.html').read_text());assert not(set(x.refs)-set(x.ids))
 assert len(set(x.records))==100 and len(set(x.files))==453
 assert len(list(csv.DictReader((R/'Photo-index.csv').open())))==100
 for p in (L/'Listing-EN.md',L/'Seller-notes.md',L/'Market-notes.md',R/'Inspection.html'):
  assert not re.search(r'[\u3400-\u9fff]|/Users/|\.codex/|gmail\.com',p.read_text())
def archive():
 a=j(R/'Archive.json');z=OUT/a['zip'];assert z.stat().st_size==a['bytes'] and sha(z)==a['sha256']
 with zipfile.ZipFile(z) as f:
  assert f.testzip() is None
  assert len(f.namelist())==a['files']
  for nm,inf in j(R/'Manifest.json')['paths'].items():
   assert sha(K/nm)==hashlib.sha256(f.read(K.name+'/'+nm)).hexdigest()==inf['sha256'],nm
 assert inspect(K)==j(R/'Manifest.json')
 print('Direct download checked',a['files'],a['bytes'],a['sha256'])
def seals():
 dest=R/'Internal-checksums.txt';rows=[]
 for root in [R,L]:
  for p in sorted(root.rglob('*')):
   if not p.is_file() or p.name.startswith('.') or p==dest:continue
   rows.append(sha(p)+'  '+p.relative_to(OUT).as_posix())
 dest.write_text('\n'.join(rows)+'\n')
 print('Internal evidence and listing',len(rows),'files.')
if __name__=='__main__':
 archive();media();tests();source()
 from report import write_report
 write_report()
 seals()

