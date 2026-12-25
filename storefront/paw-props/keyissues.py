"""Map exact cycles back to part names and joint locations for fit review."""
from surfaces import *
from publish_local import *
def active(r):return any(r[x]for x in ['fullSame','fullOpposite','partialSame','partialOpposite','closeSame','closeOpposite','zero','bitSame','bitOpposite','repeatedCorner'])
if __name__=='__main__':
 d=W/'keys';rows=args_subset(sys.argv[1:]or ['all']);seen=set();miss=0;n=0
 for item in rows:
  for tag in ('file','lite'):
   f=d/(digest(DEST/item[tag])+'.json')
   if not f.is_file():miss+=1;continue
   for r in json.loads(f.read_text()):
    if not active(r):continue
    n+=1;c=identify(d,r)
    for (k,a,b),v in c.items():
     pair=(item['key'],k,a,b)
     if pair in seen:continue
     seen.add(pair)
     sample=list(csv.reader((d/(r['id']+'.csv')).open()))[0]
     print(item['id'],tag,round(r['seconds']or 0,3),k,v,*a,*b,','.join(str(round(float(t),5))for t in sample[6:13]))
 print('Frames for review',n,'Unscanned files',miss)
