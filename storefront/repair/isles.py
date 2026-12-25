import os,sys,json
from pathlib import Path
from collections import defaultdict
R=Path(os.environ['R'])
def f(x):return ' '.join('%5d'%round(v*1000) for v in x)
for key in sys.argv[1:]:
    a=json.loads((R/f'Reports/{key}-parts-gaps.json').read_text())
    for k,row in a.items():
        print(k)
        sets=defaultdict(list)
        for x in row['isolates']:
            d=x.get('distance_mm',999)
            near=x.get('nearest','')
            if d<.02:continue
            sid=(x['names'][0],near,round(d,1),x['shells'])
            sets[sid].append(x)
        for (l,n,d,num),val in sorted(sets.items(),key=lambda kv:-kv[0][2]):
            ref=val[0]
            b=ref['bounds']
            delta=[v-u for u,v in zip(ref.get('p',[]),ref.get('q',[]))]
            print('%3d %3dx %-24s [%s] [%s] %6.1f  [%s] -> %s'%(len(val),num,l,f(b[0]),f(b[1]),d,f(delta),n))
        print()

