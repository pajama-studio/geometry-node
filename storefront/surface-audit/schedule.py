from pathlib import Path
import json,sys
W=Path('build')
def work():
 done=set()
 for a in sys.argv[1:]:
  for line in (W/(a+'.jsonl')).read_text().splitlines():
   d=json.loads(line);k=d['id']
   if k not in done and not (W/'results'/(k+'.counts')).exists():print(k)
   done.add(k)
if __name__=='__main__':work()
