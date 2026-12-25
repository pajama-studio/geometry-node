from publish_local import *
for r in args_subset(sys.argv[1:]):
 k=r['key']
 for suf in ('','-Lite'):
  p=W/(k+suf+'-structure.json')
  if not p.exists():continue
  q=json.loads(p.read_text())
  print(str(r['id'])+('L'if suf else'H'),len(q['issues']),list(q['groups'])[:1], '; '.join(q['contacts'].keys())[:310])
