"""Build consistent thumbnail camera takes, including all details and both motion extremes."""
from prep import *
frames=[60,67,60,58,32,22,63,60,7,24,39,51,54,64,62,36,118,74,30,26,32,51,54,64,62,36,118,74,23,26,
 60,51,54,64,62,66,118,74,30,26,60,51,54,64,62,36,118,74,30,62,12,68,74,70,52,18,73,83,30,26,
 12,52,73,64,60,27,33,94,21,80,36,58,73,33,67,28,31,71,40,88,43,65,32,71,32,54,39,66,66,92,9,51,54,64,38,69,118,74,30,26]
def make_list(n,ids=None,suffix='covers',width=420,samples=5,level=0,variant='front'):
 out,job=paths(n);d=merge(n)
 if os.environ.get('READER'):job=Path(os.environ['READER'])
 dest=W/'shots'/suffix;dest.mkdir(parents=True,exist_ok=True)
 shots=[]
 for item in d['items']:
  i=item['id']
  if ids and i not in ids:continue
  q=item['files'][str(level)]
  source=job/q['path']
  path=dest/f'{i:03}.png'
  key=dest/f'{i:03}.sig'
  code=hashlib.sha256((q['sha256']+str(width)+str(samples)+variant+str(frames[i-1])+hashlib.sha256((BASE/'photo.py').read_bytes()).hexdigest()).encode()).hexdigest()
  if path.exists()and key.exists()and key.read_text()==code:continue
  if path.exists():path.unlink()
  key.write_text(code)
  shots.append(dict(p=str(source),dest=str(path),variant=variant,frame=frames[i-1],w=width,h=width,samples=samples))
 dump(W/(suffix+'.json'),shots);print('Set',len(shots))
if __name__=='__main__':
 a=sys.argv[1:]
 make_list(int(a[0]),parse(a[1]),a[2],int(a[3]),int(a[4]),int(a[5]),a[6])
