from library import *
import re
def show(k,pattern='.',typ='p'):
 m=load(k)
 r=re.compile(pattern,re.I)
 print('\n'+k,'frame',m['frame'],m['last'],m['scene'])
 def dim(v):return ','.join('%g'%round(x,2)for x in v)
 if 'c'in typ:
  for cam in m['cameras']:
   print(cam[0],dim(cam[1]),dim(cam[2]),round(cam[3],2),cam[4],cam[6].get('Frame',''))
 if 'l'in typ:print(' '.join('%s %s %s'%(n,t,round(e,1))for n,t,e in m['lights'][:9]))
 if 'm'in typ:
  for n,p,a,b,h in m['mesh']:
   if r.search(n):print(n,dim(a),dim(b),'hidden'if h else '')
 if 'p'in typ:
  done=set()
  for n,t,u,a,b,length,g in m['roots']:
   if not r.search(n):continue
   if 's'in typ and re.sub('[.][0-9]+$','',n)in done:continue
   done.add(re.sub('[.][0-9]+$','',n))
   mid=[(x+y)/2 for x,y in zip(a,b)]
   ext=[y-x for x,y in zip(a,b)]
   print(n,dim(mid),dim(ext),round(u,1),('at '+dim(t))if 'a'in typ else '')
if __name__=='__main__':
 for k in sys.argv[1].split(' '):show(k,*sys.argv[2:])

