from report import *
tags=sys.argv[1:] or ['game','assets','grove','live-trees','field','gallery','sign','native-trees','pool','restore']
s=sorted(set(r['id']for t in tags for r in data(t)))
print(*s,sep='\n')
