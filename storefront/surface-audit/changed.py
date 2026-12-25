from report import *
import hashlib,datetime
root=Path(os.environ['MW'])
def sha(file):return hashlib.sha256(file.read_bytes()).hexdigest()
def check():
 initial=json.loads((W/'latest-source.json').read_bytes())
 latest={k:sha(root/k) for k in [*initial['sha256'],'web/grow.js','web/decode-worker.js','web/decode.js','web/sight.js']}
 packets={e['source']:e['sha256'] for e in data('game')}
 packets.update({e['source']:e['sha256']for e in data('ancillary')if e['source'].endswith('.mw')})
 stale=[k for k,v in packets.items() if not (root/'web/public'/k).is_file()or sha(root/'web/public'/k)!=v]
 changed=[k for k,v in initial['sha256'].items()if latest[k]!=v]
 return dict(scanUTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),earlier=initial['time'],changed=changed,packetCount=len(packets),stalePackets=stale,inputs=latest)
if __name__=='__main__':
 s=check();print('Changed',s['changed'],'stale',s['stalePackets'][:8])
 if 'begin'in sys.argv:(W/'refresh/inputs.json').write_text(json.dumps(s,indent=1)+'\n')
 if 'finish'in sys.argv:
  prev=json.load(open(W/'refresh/inputs.json'))
  assert prev['inputs']==s['inputs'] and not s['stalePackets']
  for source in ('live-trees','live-motion'):
   old=list(data(source));new=[json.loads(z)for z in (W/'refresh'/(source+'.jsonl')).read_text().splitlines()]
   matches=[r['id']==q['id']for r,q in zip(old,new)]
   print(source,len(old),sum(matches),len(new))
   s[source]=dict(initial=len(old),matching=sum(matches),fresh=len(new))
  for k in ('current','candidate','field'):
   old=json.load(open(W/('switches-'+k+'.json')))
   y=json.load(open(W/'refresh'/('switches-'+k+'.json')))
   s[k]={z:y[z]for z in ['placements','frames','downloads']};s[k]['matchesRasterSwitchLog']=y==old
   print(k,s[k])
  (QA/'Evidence/Breakdown/Decoder-refresh.json').write_text(json.dumps(s,indent=1)+'\n')
