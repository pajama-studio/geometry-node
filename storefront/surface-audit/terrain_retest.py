from changed import *
import shutil,subprocess
pre=load=lambda p:json.loads(p.read_bytes())
q=QA/'Evidence/Breakdown'
dec=load(q/'Decoder-refresh.json')
s=check();diff=[k for k,v in dec['inputs'].items()if v!=s['inputs'][k]]
print('Diverged since decoder test',diff,flush=True)
assert set(diff).issubset({'web/land.js','web/day.js','web/reach.js','web/meadow.js','web/ports.js','web/sight.js'})
assert not s['stalePackets']
target=W/'world-check'
for a in [target,target/'revision',target/'meshes']:a.mkdir(exist_ok=True)
(target/'latest-source.json').write_text(json.dumps(dict(sha256=s['inputs'],time=s['scanUTC']),indent=1))
for k,p in [('latest.bin','latest.bin'),('refresh/snapshot-trees.cjs','snapshot-trees.cjs'),('revision/country.js','revision/country.js')]:shutil.copyfile(W/k,target/p)
for t in ['mainland','inland']:
 out=target/(t+'.log')
 with out.open('w')as f:subprocess.run(['nice','-n','15','node','latest.cjs',t],env={**os.environ,'W':str(target)},check=True,stdout=f,stderr=subprocess.STDOUT)
 old=(W/(t+'.jsonl')).read_text().splitlines();new=(target/(t+'.jsonl')).read_text().splitlines()
 same=[json.loads(x)['id']==json.loads(y)['id']for x,y in zip(old,new)]
 assert len(old)==len(new)==sum(same)
 prefix='latest'if t=='mainland'else'after-mainland'
 left=load(W/(prefix+'.json'));right=load(target/(prefix+'.json'))
 print(t,len(old),left['summary']==right['summary'],left['pairs']==right['pairs'],flush=True)
 assert left==right
 s[t]=dict(matched=len(old),profile=right['summary'],layoutSHA256=sha(target/(prefix+'.json')))
s['comparedTo']=dec['scanUTC'];s['sinceWorkerTest']=diff;s['completed']=datetime.datetime.now(datetime.timezone.utc).isoformat()
s['observedAtEnd']=check()['inputs'];assert s['observedAtEnd']==s['inputs']
(q/'Terrain-refresh.json').write_text(json.dumps(s,indent=1)+'\n')
