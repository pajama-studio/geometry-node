from anatomy import *
def guard(i,m,samples=13):
 d,rec,fn=coords(3);b=fn(i,rec[i-1][2],m)
 odd=Counter()
 for t in np.linspace(0,1,samples):
  r=run(b,transform(b,t),key='contact'+str(os.getpid()))
  for u,v in r['contacts']:
   a,c=[r['solids'][j]['layer']for j in (u,v)]
   if a.startswith('Arm'):a,c=c,a
   if 'CoconutLid' in (a,c) and ('Tenant' in (a,c) or a.startswith('Brow') or c.startswith('Brow')):odd[a+'/'+c]+=1
   if a.startswith('Brow')and c.startswith('Arm'):odd[a+'/'+c]+=1
  if r['self']:odd['self']+=1
  if len(r['components'])>1:odd['apart']+=1
 print(i,m,dict(odd),flush=True)
if __name__=='__main__':
 for i in range(51,56):
  for l in range(2):guard(i,l)

