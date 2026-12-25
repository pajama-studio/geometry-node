"""Final checks for the Windward production companion and gallery."""
from manual import *
import subprocess
def visual(j):
 out=paths(10)[0];files=sorted((out/'Listing'/'Media').glob('*'))
 assert [p.name[:2]for p in files if p.suffix in ('.gif','.jpg')]==[f'{i:02}' for i in range(1,32)]
 sizes=[(1260,1000),(1920,1080),(1000,1000)]
 summary=[]
 for no,f in enumerate(files,1):
  if f.name.startswith('.'):continue
  stream=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=width,height,codec_type,nb_frames,duration','-of','json',str(f)]))['streams']
  assert len(stream)==1 and stream[0]['codec_type']=='video',f
  a=stream[0];wh=(a['width'],a['height'])
  if no<=3:assert wh==sizes[no-1],wh
  if f.suffix=='.gif':
   assert a['nb_frames']=='48'and float(a['duration'])==6,(f,a)
   assert wh==((604,672)if no==31 else(490,490))
   frame=subprocess.check_output(['ffmpeg','-v','error','-threads','1','-i',str(f),'-filter_threads','1','-vf','scale=120:-2','-f','framemd5','-'])
   hashes={r.split(b',')[-1].strip()for r in frame.splitlines()if not r.startswith(b'#')}
   assert len(hashes)>=40,(f,len(hashes))
   a['uniqueDecodedFrames']=len(hashes)
  summary.append(dict(filename=f.name,sha256=sha(f),bytes=f.stat().st_size,**a))
 assert len(set(r['sha256']for r in summary))==31
 assert load(j/'Montage.json')['sha256']==summary[-1]['sha256']
 dump(j/'Gallery.json',summary)
def gate(v):
 s=load(v/'Surface-reimport.json')
 assert s['checks']==100 and s['maxErrorM']<.000035 and all(r['keys']==49 for r in s['records'])
 r=load(v/'Private-restoration.json')
 d=load(v/'Delivery.json')
 assert len(r['geometry'])==54 and all(d[n]['sha256']==h for n,h in r['geometry'].items())
 assert len(r['library'])>=9
 assert all(sha(v/'Source'/f)==h for f,h in r['sources'])
 stress=load(v/'Wind-room.json');assert len(stress['bases'])==4
 assert all(row['minimumBoxGapM']>0 and not row['decorationHits']for row in stress['bases'])
 assert not any(t['issues'] for t in stress['sets']) and sum(t['poses']for t in stress['sets'])==8624
 sweep=load(v/'Wind-limits.json')
 assert len(sweep)==50 and sum(t['samples']for t in sweep.values())==20972
 settings=load(v/'Wind-editor.json')
 assert settings['exactSolo']==50 and settings['exactSets']==4 and settings['exports']>=593 and settings['invalidRejected']>=15
 assert len(settings['validation'])>=93 and not any(t['errors']+t['warnings'] for t in settings['validation'])
 photos=load(v/'Photography.json')
 assert len(photos)==60 and all(f['ok']for f in photos)
 assert len(load(v/'Gallery.json'))==31
if __name__=='__main__':visual(paths(10)[0]/'Verification')

