from parts import *
def gaps(n,l):
 file=W/'links'/('%03d-%d.json'%(n,l))
 a=json.loads(file.read_text());m=min(q['lo'][2]for q in a)
 for q in a:
  if q['lo'][2]>m+.00003:
   print('%02d'%n,','.join(str(round((u+v)/2,3)) for u,v in zip(q['lo'],q['hi'])),q['count'],' '.join(dict.fromkeys('%s'%i[1].split('/')[-1] for i in q['members']))[:65])
if __name__=='__main__':
 for i in seq(sys.argv[1:]or['1-100']):gaps(i,int(os.environ.get('LW_L',0)))
