"""Build the game index and local, machine-readable image provenance."""
from collections import Counter
import csv,struct,re,shutil
from plans import *
from reuse import originals,write_reference

def order():
    assert sorted(allshots)==list(range(1,101))
    result=[{key:allshots[i][key] for key in ('id','title','titleEn','series')} for i in range(1,101)]
    assert Counter(d['series'] for d in result)=={i:10 for i in range(1,11)}
    for lang in ['title','titleEn']:
        assert len(set(i[lang]for i in result))==100
        assert all(v[lang]==v[lang].strip()for v in result)
    assert all(re.search(r'[\u3400-\u9fff]',v['title']) and re.fullmatch("[A-Za-z0-9 &’.'-]+",v['titleEn'])for v in result)
    return result

def compact(f):
    return json.loads(f.read_text(encoding='utf8'))

def match(inx):
    n=number(inx)
    d=allshots[inx]
    original=file(d['k'])
    proof=compact(BW/'shots'/(n+'.json'))
    shot=BW/'shots'/(n+'.png')
    assert proof['mode']=='final' and proof['source']==rel(original)
    # Editorial changes do not change any pixels.
    for key in ['title','titleEn']:proof['settings'][key]=d[key]
    assert proof['settings']==json.loads(json.dumps(d)),(inx,'camera differs from rendered record')
    size=struct.unpack('>II',shot.read_bytes()[16:24])
    assert size==(684,608),size
    assert proof['sha256']==digest(shot)
    return proof,shot

def place_png(inx):
    a,src=match(inx)
    dst=POST/'Masters'/src.name
    dst.parent.mkdir(exist_ok=True,parents=True)
    if not dst.is_file() or digest(dst)!=a['sha256']:
        tmp=dst.with_suffix('.pending')
        shutil.copyfile(src,tmp)
        os.replace(tmp,dst)
    return a

def materialize():
    entries=order()
    store(BW/'catalogue.json',dict(series=SERIES,index=entries))
    return entries

def input_digests():
    used={d['k']for d in allshots.values()}
    used.update(r[0]for d in allshots.values()for r in d.get('borrow',[]))
    return {k:digest(file(k))for k in sorted(used)}

def seal():
    entries=materialize()
    write_reference()
    inhash=input_digests()
    baseline=compact(BW/'origin-sha256.json')
    assert inhash==baseline
    blanks=[]
    for entry in entries:
        i=entry['id'];n=number(i);s=allshots[i];k=s['k']
        a=place_png(i)
        stamp=POST/(n+'.webp')
        assert stamp.is_file()
        clean=a['settings'].copy()
        for r in ['id','title','titleEn','series','k']:clean.pop(r,None)
        extra=clean.pop('borrow',[])
        extra=[dict(source=spec[0],module=spec[1],positionM=spec[2],yawDeg=(spec[3]if len(spec)>3 else 0))for spec in extra]
        extra.extend(dict(source=k,module=item[0],positionM=item[1],yawDeg=item[2],placement='repositioned')for item in clean.pop('move',[]))
        blanks.append(dict(**entry,gameFile=stamp.name,cleanFile='Masters/'+n+'.png',gameBytes=stamp.stat().st_size,
                  gameSha256=digest(stamp),cleanSha256=a['sha256'],source=k,sourcePath=a['source'],scene=a['scene'],frame=a['frame'],
                  modules=extra,camera=a['camera'],locationM=a['position'],rotationRad=a['direction'],settings=clean,
                  samples=s.get('samples',21)))
    assert len(set(d['gameSha256']for d in blanks))==len(set(d['cleanSha256']for d in blanks))==100
    assert set(p.name for p in POST.glob('*.webp'))=={d['gameFile']for d in blanks}
    assert set('Masters/'+p.name for p in (POST/'Masters').glob('*.png'))=={d['cleanFile']for d in blanks}
    data=dict(collection='Bellwater Post',title='铃湾百景',version=1,
          coordinateBase='Source paths use the parent of this directory. Art paths are relative to this directory.',
          render='Blender 5.0.1 / Cycles / CPU / 684 x 608 RGB PNG / 9:8. Props may have in-world lettering.',
          print='512 x 512 WebP with alpha. Picture area x=31, y=31, w=450, h=400. Custom series dies and 25 px punch pitch.',
          series=[dict(series=i+1,name=n,nameEn=e,first=i*10+1,last=(i+1)*10)for i,(n,e) in enumerate(SERIES)],
          libraries=originals,scenes={k:dict(package=k.split(':')[0],file=rel(file(k)),sha256=h)for k,h in inhash.items()},stamps=blanks)
    store(POST/'sources.json',data)
    store(POST/'index.json',entries)
    with (POST/'References'/'Scene-crosswalk.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(['ID','Series','Name','Name (EN)','Clean frame','Game image','Native scene','Frame','Additional modules'])
        for b in blanks:w.writerow([number(b['id']),b['series'],b['title'],b['titleEn'],b['cleanFile'],b['gameFile'],b['sourcePath'],b['frame'],', '.join(m['module']for m in b['modules'])])
    print('verified',len(blanks),'native frames from',len(inhash),'scene files')
if __name__=='__main__':
    cmd=sys.argv[1]
    materialize()
    if cmd=='baseline':store(BW/'origin-sha256.json',input_digests())
    elif cmd=='seal':seal()
    elif cmd=='copy':
        for n in sys.argv[2:]:
            a,b=(n.split('-')+[n])[:2]
            for i in range(int(a),int(b)+1):place_png(i)
    elif cmd!='draft':raise SystemExit('Use baseline, draft, copy or seal')
