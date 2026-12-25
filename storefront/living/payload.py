"""Source-space contact audit against the actual tin. This is a surface test at discrete poses."""
from anatomy import *
from stage8 import tin
from factory import *
def test(only,levels):
 _,st,fn=coords(8);rec=[]
 for i in only:
  for l in levels:
   for red in ([True,False] if i==16 else[False]):
    b=fn(i,st[i-1][2],l);a=tin(l,red)
    if i==16 and red:
     b.paths['SortDeck']['translation']=lambda t:(0,0,.36*arc(t))
    b.add('Carrier',Z)
    b.layers['Carrier']=a.layers['Carrier'];b.where.update(a.where)
    b.motion('Carrier',(lambda t:360*smooth((t-.322)/.356))if i==8 else None,UP,move=lambda t:(linepos(t),(.36*(-1 if red else 1) if i==16 else 0)*arc(t),TOP+{9:.529,17:-.044,18:.723}.get(i,0)*arc(t)))
    pairs=Counter()
    times=[.099,.134,.17,.22,.265,.3125,.356,.397,.42,.468,.5,.565,.616,.661,.6875,.732,.78,.83,.89]
    if i==15:times.extend([.405,.573])
    for t in times:
     r=run(b,transform(b,t),key='payload'+str(os.getpid()))
     atoms=r['solids']
     for x,y in r['contacts']:
      a1,a2=atoms[x],atoms[y]
      if (a1['layer']=='Carrier')==(a2['layer']=='Carrier'):continue
      f=a1 if a2['layer']=='Carrier'else a2
      tag=f['layer']+' '+f['code']+' '+f['palette']
      pairs[tag]+=1
    rec.append(dict(id=i,level=l,tin='red'if red else 'blue',poses=times,contactCounts=dict(pairs)))
    print(i,l,dict(pairs),flush=True)
 if len(only)==25:dump(paths(8)[0]/'Verification'/'ToolContact.json',rec)
if __name__=='__main__':test(parse(sys.argv[1]) if len(sys.argv)>1 else list(range(1,26)),parse(sys.argv[2]) if len(sys.argv)>2 else [0,1])
