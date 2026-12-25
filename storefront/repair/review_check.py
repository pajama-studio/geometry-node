"""Validate legacy replacements without modifying any original or replacement archive."""
from pathlib import Path
from zipfile import ZipFile
from collections import Counter
import sys,os,json,hashlib,re,html,unicodedata
R=Path(os.environ['R']);BASE=Path(os.environ['BASE']);PRIOR=Path(os.environ['PRIOR'])
F=R/'Final'
def data(path):return json.loads(path.read_text())
def digest(a):return hashlib.sha256(a).hexdigest()
def sha(path):return digest(path.read_bytes())
editions={
'RT':('Room to Talk','1.0.1',R/'RT/Room-to-Talk-v1.0.1.zip',BASE/'Room-to-Talk-8-in-1/Room-to-Talk-v1.0.0.zip','Room-to-Talk/START.html',24,400),
'LL':('Lakeside Life','1.0.2',F/'LL/Lakeside-Life-v1.0.2.zip',BASE/'Lakeside-Life-8-in-1/Lakeside-Life-v1.0.0.zip','Lakeside-Life/START.html',24,400),
'MX':('Market Day · full library','1.1.2',F/'MX/Market-Day-v1.1.2.zip',BASE/'002-Market-Day-v1.1.0/Market-Day-v1.1.0.zip','Market-Day/START.html',8,256),
'MD':('Market Day · first edition','1.0.2',F/'MD/Market-Day-v1.0.2.zip',BASE/'002-Market-Day/Market-Day-v1.0.0.zip','Market-Day/START.html',4,47),
'QB':('Quayside · town block','2.0.2',F/'QB/Launch/Quayside-Block-v2.0.2.zip',BASE/'Quayside-Block/Launch/Quayside-Block-v2.0.0.zip','Quayside-Block/START.html',4,0),
'Q1':('Quayside · storefront','1.0.2',F/'Q1/Quayside-v1.0.2.zip',BASE/'Storefront/Quayside-v1.0.0.zip','Quayside/START.html',2,0),
'QF':('Ferry Stop','sampler',F/'Bonus/Quayside/Quayside-Ferry-Stop.zip',PRIOR/'Quayside-Ferry-Stop.zip','Ferry-Stop/START.html',0,0),
'QH':('Quayside · After Hours','evening',F/'Bonus/Quayside/Quayside-After-Hours.zip',PRIOR/'Quayside-After-Hours.zip','After-Hours/OPEN-ME.txt',0,0)}
def where(k):return R if k=='RT' else F
def readcheck(k,what,before=False):
    folder=R if before else where(k)
    return data(folder/'Reports'/(('before-'if before else 'after-')+k+'-'+what+'.json'))
def pathof(k):
    p=editions[k][2]
    return p.parents[1] if k=='QB' else p.parent
def rel(p):return str(p.relative_to(R))
def check(k):
    title,edition,p,original,guide,actors,count=editions[k]
    report_path=where(k)/'Reports'
    prior=readcheck(k,'archive',True);result=readcheck(k,'archive')
    assert p.is_file() and p.stat().st_size==result['bytes'] and sha(p)==result['sha256'],(k,'new')
    assert original.is_file() and original.stat().st_size==prior['bytes'] and sha(original)==prior['sha256'],(k,'original')
    assert prior['sha256']!=result['sha256'] and result['filename']==p.name
    assert (pathof(k)/guide).is_file(),guide
    assert result['crc']==prior['crc']=='PASS' and not result['broken_links'] and not result['degeneracies']
    assert len(result['actors'])==len(prior['actors'])==actors
    scenes=readcheck(k,'reopen')
    assert len(scenes)==result['suffixes']['.blend'] and all(x['opened'] and not x['warnings'] and not x['links'] for x in scenes.values())
    language=0
    with ZipFile(p)as z:
        names=set(z.namelist())
        assert len(names)==len(z.namelist())==result['files']
        assert all(not n.startswith('/')and not any(s in ('.','..') or s.startswith('.') for s in Path(n).parts)for n in names)
        assert all(not any(j in ('Verification','Listing','Receipts') for j in Path(n).parts)for n in names)
        assert all(not n.lower().endswith(('.blend1','.bak','.tmp','.env','.pem','.p12')) for n in names)
        if k!='Q1':assert any(n.endswith('/ART-LICENCE.txt')for n in names),k
        if count:
            a=data(pathof(k)/'Verification/Form-audit.json')
            assert a['sha256']==scenes[a['library']]['sha256'] and a['failure_count']==0 and a['passed'] and a['parts']==count and a['figures']==actors
            assert len([i for i in a['items'].values() if i['is_figure']])==actors
            assert set(a['items'])=={Path(n).stem for n in result['glb']if '/Parts/'in n},(k,'catalogue')
        texts={'.html','.md','.js','.css','.txt','.py','.json','.csv','.xml','.svg','.blendcatalog'}
        for name in z.namelist():
            b=z.read(name)
            if name in scenes:assert scenes[name]['sha256']==digest(b),(k,name)
            if Path(name).suffix.lower() in texts:
                t=html.unescape(unicodedata.normalize('NFKC',b.decode('utf8','strict')))
                assert not re.search(r'[\u3400-\u9fff\uf900-\ufaff]|(?i:zh-cn|zh-Hans|bilingual|chinese|/Users/|/private/var/folders|/Users/[^/]+/\.codex)',t),(k,name)
                language+=1
            if name.endswith('.glb') and Path(name).name in result.get('probes',{}):
                m=result['probes'][Path(name).name]
                if m['path']==name:assert m['sha256']==digest(b)
        assert not any(re.search(r'[\u3400-\u9fff\uf900-\ufaff]',n)for n in names)
        if k=='QB':
            with ZipFile(editions['Q1'][2])as old:
                for file in old.namelist():assert old.read(file)==z.read(file.replace('Quayside/','Quayside-Block/Original/',1))
    if actors:
        people=readcheck(k,'people')
        assert len(people)==actors and set(people)==set(result['actors'])
        assert all(not row['crossings']and row['contact_groups']==1 and row['triangles']==result['actors'][name]['triangles'] for name,row in people.items()),(k,'cast')
        portraits=sorted((where(k)/'Review').glob('after-'+k+'-*.jpg'))
        assert len(portraits)==(actors+5)//6,(k,'portraits')
    else:portraits=[]
    if k!='QH':
        parts=readcheck(k,'parts')
        if count:assert len(parts)==count-actors,(k,'parts count',len(parts))
        if k=='Q1':assert all(r['contact_groups']==1 for name,r in parts.items()if name!='Modules')
        if k=='QF':assert parts['Ferry-Stop']['contact_groups']==1
        if k=='QB':
            for name,row in parts.items():
                if name!='01-Model-Boat-Works':
                    assert row['contact_groups']==1,(name,row['contact_groups'])
                else:assert len(row['isolates'])==1 and abs(row['isolates'][0]['bounds'][0][2])<.001
    if k in ['Q1','QB']:
        after=data(F/'Reports'/f'after-{k}-support.json')
        old=data(F/'Reports'/f'before-{k}-support.json')
        assert after['seated'] and not old['seated']
        for layout,v in after['layouts'].items():
            assert v['sha256']==(scenes[v['file']]['sha256']if layout.endswith('.blend')else digest(ZipFile(p).read(v['file'])))
    if k in ['Q1','QF','QB']:
        solid=readcheck(k,'solid')
        assert all(not solid['totals'][q]for q in ('flat','nonmanifold','winding','folds'))
        assert solid['sha256']in [row['sha256'] for row in scenes.values()]
    if k=='Q1':
        menu=pathof(k)/'Verification'
        for ver in ['5.0.1','3.6.4']:assert len(data(menu/('Tests-'+ver+'.json'))['cases'])==9
        ex=data(menu/'Extended-in-memory.json')
        assert ex['walk_rays']>=50000 and all(j['gap_m']==0 for j in ex['seams'])
        assert data(F/'Reports/before-Q1-parts.json')['C6-Corner']['contact_groups']>1
        assert all(not data(F/'Reports/after-QS-solid.json')['totals'][q]for q in ('flat','nonmanifold','winding','folds'))
    if k=='QF':
        x=data(pathof(k)/'Studio/Sprite-check.json')['demo']
        assert x['registered'] and x['uniquePixels']==x['records']==16 and not x['failures']
        assert data(F/'Reports/before-QF-parts.json')['Ferry-Stop']['contact_groups']>1
    if k=='QH':
        dark=data(F/'Reports/after-QH-solid.json');day=data(F/'Reports/day-QH-solid.json')
        assert dark['geometry_sha256']==day['geometry_sha256']and sum(dark['roots'].values())==246
        assert dark['sha256']==next(iter(scenes.values()))['sha256']
    if k=='QB':
        folder=pathof(k)/'Verification'
        placements=data(folder/'geometry-report.json')
        assert all((s['connected_corners'],s['placements'],s['lots'],s['road_cells'],s['ground_cells'],s['bad_samples'])==(4,246,12,104,225,0) and not s['issues']for s in placements.values())
        row=data(folder/'window-report.json')['06-Blue-Rowhouse']
        rays=[[x['visible_upper_furnishing_hits']for x in scene['through_panes']if 'visible_upper_furnishing_hits'in x]for scene in row.values()]
        assert len(rays)==2 and rays[0]==rays[1] and min(rays[0])>0
    out=dict(code=k,title=title,edition=edition,zip=rel(p),guide=rel(pathof(k)/guide),bytes=p.stat().st_size,sha256=result['sha256'],prior=prior['filename'],original_sha256=prior['sha256'],files=result['files'],actors=actors,portraits=[rel(j)for j in portraits],
             archive_report=rel(report_path/f'after-{k}-archive.json'),blender_report=rel(report_path/f'after-{k}-reopen.json'),blend=len(scenes),glb=len(result['glb']),guide_links=result['linked_files'],english_text_files=language,old_glbs_flagged=len(prior['degeneracies']),old_zero_area=sum(a.get('zero_area',0)for a in prior['glb'].values()),contact_items=count)
    if count:
        b=readcheck(k,'form',True)
        assert b['failure_count']>0 and b['parts']==count
        out.update(form_report=rel(pathof(k)/'Verification/Form-audit.json'),flagged_before=b['failure_count'],flagged_after=a['failure_count'],form_triangles=a['triangles'])
    else:out.update(flagged_before=None,flagged_after=None)
    return out
def summarize():
    rows=[]
    for k in (sys.argv[1:] or editions):
        print('Testing',k,flush=True)
        d=check(k);rows.append(d)
        print('PASS',k,d['files'],d['blend'],d['glb'],d['actors'],d['english_text_files'],flush=True)
    if len(rows)!=len(editions):return
    counts={key:sum(r[key]for r in rows)for key in ['files','actors','blend','glb','guide_links','english_text_files','old_glbs_flagged','old_zero_area','contact_items']}
    counts['flagged_before']=sum(x['flagged_before']or 0 for x in rows);counts['flagged_after']=sum(x['flagged_after']or 0 for x in rows)
    names=set()
    for k in ('RT','LL','MX','MD','QB','Q1'):
        for a in readcheck(k,'archive')['actors']:names.add({'Jules':'Jules-with-tender','Nell':'Nell-at-the-window'}.get(a,a))
    counts['distinct_cast']=len(names)
    assert (counts['blend'],counts['glb'],counts['distinct_cast'],counts['contact_items'],counts['flagged_before'],counts['flagged_after'])==(66,1218,58,1103,162,0),counts
    d={'scope':'Local legacy replacements. Repeated files and nested editions are included. The rigged Town at Work release has a separate report.','counts':counts,'editions':rows}
    (R/'Quality-summary.json').write_text(json.dumps(d,indent=2,ensure_ascii=False))
    (R/'Replacement-files.sha256').write_text(''.join(row['sha256']+'  '+row['zip']+'\n'for row in rows))
    print('APPROVED LOCAL FILES',counts)
if __name__=='__main__':summarize()
