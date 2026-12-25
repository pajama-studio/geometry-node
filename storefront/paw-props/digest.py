from publish_local import *
for r in args_subset(sys.argv[1:]):
 k=r['key']
 print(r['id'],k)
 for suf in ('','-Lite'):
  p=W/(k+suf+'-structure.json')
  if not p.exists():continue
  q=json.loads(p.read_text())
  print(suf or 'Full',q['issues'][:1],list(q['groups'])[:2],q['contacts'])
