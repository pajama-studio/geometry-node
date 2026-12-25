"""Offline gallery audit, worked on a fresh extract. No store operations."""
from pathlib import Path
from html.parser import HTMLParser
from story_source import digest,st,sg,s,v,w,place,c
import hashlib,zipfile,re,json,os,subprocess,collections,sys
def save(name,body):
    (v/name).write_text(json.dumps(body,indent=2,ensure_ascii=False)+'\n')
def extract(path):
    root=st/'public'/'A-Day-with-Shop-Cats'
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None and len(z.namelist())==len(set(z.namelist()))
        listed=set()
        for f in z.namelist():
            assert f.startswith('A-Day-with-Shop-Cats/') and '..' not in f and not f.startswith('/')
            rel=f.split('/',1)[1]
            assert rel not in listed
            listed.add(rel)
            assert rel=='START.html' or rel.startswith(('Media/','Gallery/'))
            file=sg/rel
            assert file.suffix in {'.html','.css','.js','.txt','.gif','.svg','.jpg','.mp4'}
            raw=z.read(f)
            assert b'/Users/' not in raw and b'file:///' not in raw and b'127.0.0.1' not in raw
            assert digest(file)==digest(root/rel)==hashlib.sha256(raw).hexdigest()
            if file.suffix in {'.html','.txt','.js','.svg','.css'}:
                txt=raw.decode('utf-8')
                assert not re.search(r'[\u3400-\u9fff]',txt),file
                if file.suffix in {'.html','.css','.js'}:
                    assert not re.search(r'fetch\(|XMLHttpRequest|https?://(?!www\.w3\.org)|WebSocket|\.sendBeacon\(',txt),file
        assert len(listed)==79,len(listed)
    return root,listed
class Inspector(HTMLParser):
    def __init__(self):
        super().__init__();self.targets=[];self.ids=set()
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if a.get('id'):
            assert a['id']not in self.ids
            self.ids.add(a['id'])
        for k in ['src','href','poster']:
            if a.get(k):self.targets.append(a[k])
def links(root,listed):
    page=Inspector();page.feed((root/'START.html').read_text())
    for key in page.targets:
        if key.startswith('#'):assert key[1:]in page.ids
        else:assert key in listed,key
    records=json.loads((root/'Gallery/stills.js').read_text().split(' = ',1)[1])
    direct={'Media/A-Day-with-Shop-Cats.mp4','Media/Boards/00-A-Day-with-Shop-Cats.jpg'}
    for r in records:
        assert len(r['images'])==3 and sorted(r['order'])==[1,2]
        for x in r['images']:
            assert x['width']==2880 and x['alt'] and x['caption']
            direct.update([x['filepath'],x['thumb']])
        for sub,ext in [('Boards','jpg'),('Clips','mp4'),('GIF','gif')]:
            direct.add('Media/'+sub+'/'+r['k']+'.'+ext)
        if r['close']:
            for ext in ['gif','mp4']:direct.add('Media/Close-ups/'+r['close']['name']+'.'+ext)
    assert len(records)==7 and len(direct)==71 and direct<=listed
    return records
def probe(p):
    result=subprocess.run(['ffprobe','-v','error','-count_frames','-show_entries','stream=codec_name,width,height,nb_read_frames,duration,r_frame_rate,codec_type','-of','json',str(p)],capture_output=True,check=True)
    assert not result.stderr,result.stderr
    streams=json.loads(result.stdout)['streams']
    assert len(streams)==1
    q=streams[0]
    assert q['codec_type']=='video' and q['width']>320 and q['height']>0
    q['bytes']=p.stat().st_size
    q['frames']=int(q.pop('nb_read_frames'))
    return q
def negative_control(test):
    try:test()
    except AssertionError:return 'rejected'
    raise RuntimeError('negative test did not fire')
def frames(info,n):
    assert info['frames']==n and info['r_frame_rate']=='24/1' and abs(float(info['duration'])-n/24)<.001 and info['codec_name']=='h264'
def media(root,listed,rows):
    logs={}
    for f in sorted(listed):
        if f.endswith(('.jpg','.gif','.mp4')):logs[f]=probe(root/f)
    for path,d in logs.items():
        if path.endswith('.jpg'):assert d['codec_name']=='mjpeg' and d['frames']==1
        if path.startswith('Media/Stills/'):assert d['width']==2880
        if path.endswith('.gif'):assert d['codec_name']=='gif' and d['bytes']<2870000
    assert len(logs)==71,len(logs)
    for r in rows:
        n=r['frames']
        frames(logs['Media/Clips/'+r['k']+'.mp4'],n)
        assert logs['Media/GIF/'+r['k']+'.gif']['frames']==(n+1)//2
        if r['close']:
            d=r['close'];key='Media/Close-ups/'+d['name']
            frames(logs[key+'.mp4'],d['frames'])
            assert logs[key+'.gif']['frames']==d['frames']
            assert logs[key+'.mp4']['width']==960 and logs[key+'.mp4']['height']==600
    total=sum(q['frames']for q in rows)
    film=logs['Media/A-Day-with-Shop-Cats.mp4']
    assert total==638
    frames(film,total)
    assert negative_control(lambda:frames(film,total-1))=='rejected'
    save('Media-inspection.json',logs)
    return total
def validate_capture():
    rebuilt=st/'isolation-v1'/'build/stories/qa'
    files=[p for p in sorted((st/'qa').glob('*.json')) if 'draft' not in p.name]
    assert len(files)==14
    stat={}
    for p in files:
        clean=rebuilt/p.name
        d=json.loads(p.read_text())
        assert d==json.loads(clean.read_text()),p.name
        stat[p.name]=True
        place(p,v/'Measurements'/p.name)
        if isinstance(d,dict)and d.get('nominalFrames'):
            assert d['nominalFrames']==d['frames'] and not d['offscreen']
            interfaces={
                'Laundry':{'Folded sleep shirt ↔ Quilted shirt | Sprout','Folded sleep shirt.001 ↔ Quilted shirt | Sugar'},
                'Window':{'Bread-counter ↔ Weather board','Robin | Wings folded ↔ Robin | Turn'},
                'Reading':{'Open-book ↔ Atlas | Constellation','Reading-lamp ↔ Lamp light'},
                'Breakfast':{'Counter-bell ↔ Counter-bell / Button','Counter-bell ↔ Bread-counter','Kibble-bowl ↔ Bread-counter','Twin bell clock ↔ Bread-counter','Glazed kitchen tiles ↔ Tea-mug', *['Glazed kitchen tiles ↔ Tea-mug.%03d'%j for j in range(1,8)]}
            }
            allowed=interfaces.get(d['stage'],set())
            assert set(d['crossings'])==allowed,(d['stage'],set(d['crossings'])^allowed)
    data=json.loads((rebuilt/'Footing.json').read_text())
    assert len(data)==7 and all(d['valid'] and not d['missing'] and d['linkedLibraries']==0 for d in data)
    assert sum(d['frames']for d in data)==638
    assert sum(len(d['motion'])for d in data)==11
    assert sum(d['packedImages']for d in data)==11
    ranges=[q for d in data for q in d['motion'].values()]
    assert (st/'isolation-open/build/stories/drafts/Breakfast-Ding.png').is_file()
    place(st/'isolation-open/build/stories/drafts/Breakfast-Ding.png',v/'Proof'/'Native-reopen.png')
    h=json.loads((rebuilt/'Pip-bell-mm.json').read_text());assert min(h)==-5.4894 and sum(q<0 for q in h)==13
    ink=json.loads((rebuilt/'Ink-paper-cm.json').read_text())
    assert [row[0]for row in ink if row[4]]==[*range(23,31),*range(51,56)]
    save('Rebuilt-set-checks.json',dict(scenes=len(data),cameras=sum(d['cameras']for d in data),actorFrameSamples=sum(d['frames']*len(d['motion'])for d in data),minSupportMM=min(x['lowest']for x in ranges),maxSupportMM=max(x['highestMinimum']for x in ranges),parsedReportsEqual=stat))
def run():
    validate_capture()
    if 'sets' in sys.argv:return
    f=st/'preview.zip'
    root,listed=extract(f)
    rows=links(root,listed)
    assert negative_control(lambda:links(root,listed-{'Media/Clips/03-Window.mp4'}))=='rejected'
    count=media(root,listed,rows)
    public=sg/'Shop-Cats-A-Day-in-Pictures.zip'
    place(f,public)
    (v/'Public-files.sha256').write_text(''.join(digest(root/p)+'  '+p+'\n'for p in sorted(listed)))
    print(public.name,digest(public),public.stat().st_size,len(listed),count)
if __name__=='__main__':run()
