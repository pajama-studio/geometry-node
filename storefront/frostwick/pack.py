from pathlib import Path
import os,json,csv,html,shutil,hashlib,zipfile
O=Path(os.environ["O"]);W=Path(os.environ["W"]);K=O/'Frostwick';V=O/'Verification';L=O/'Listing';G=K/'Guide'
D=json.loads((V/'Build.json').read_text())
H=Path(__file__).parent
def write(p,text):
    p.write_text(text.strip()+'\n',encoding='utf-8')
def table(p,rows):
    with p.open('w',newline='',encoding='utf8') as fp:csv.writer(fp).writerows(rows)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def files(d):return [p for p in sorted(d.rglob('*')) if p.is_file() and not any(x.startswith('.') for x in p.relative_to(d).parts) and not p.name.endswith(('~','.blend1','.pyc'))]
def archive(path,pairs):
    with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as out:
        for p,n in pairs:out.write(p,n)
    print(path.name,path.stat().st_size,sha(path))
names=['Carol-Square','Lantern-Lane','Birdsong','Paint-Bench','Library']
def plan(idx,name):
    marks=[]
    for row in list(csv.reader((K/'Plans'/(name+'.csv')).open()))[1:]:
        _,key,group,x,y,z,a,n=row
        x,y,z,a=map(float,(x,y,z,a))
        if group=='Ground':
            w,d=D['library'][key]['site']
            color='#787373' if d==6 else '#e4ebf0' if 'Snow' in key else '#f5ebce' if 'Court' not in key else '#ddcba9'
            marks.append(f'<rect transform="translate({x} {y}) rotate({a})" width="{w}" height="{d}" fill="{color}" stroke="#473326" stroke-width=".033"/>')
        elif group=='Buildings':
            w,d=D['library'][key]['site']
            fill={'Toy-Works':'#9f402c','Cocoa-Cabin':'#346582','Wrap-House':'#226053'}[key]
            text={'Toy-Works':'TOYS','Cocoa-Cabin':'COCOA','Wrap-House':'WRAP'}[key]
            marks.append(f'<g transform="translate({x} {y}) rotate({a})"><rect width="{w}" height="{d}" fill="{fill}" rx=".19"/><text fill="white" font-size="1.17" x="{w/2}" y="-2.56" transform="scale(1 -1)" text-anchor="middle">{text}</text><circle r=".427" fill="#351733"/><rect x="{w/2-.8}" y="-.14" width="1.6" height=".38" fill="#ffc947"/></g>')
        elif key=='Songbirds':marks.append(f'<circle cx="{x}" cy="{y}" fill="#cf583b" stroke="#ffcd5e" stroke-width=".42" r="2.34"/><circle cx="{x}" cy="{y}" fill="#fff" r=".42"/>')
    return f'<figure id="view{idx}"><svg viewBox="-9 -36 45 45" role="img" aria-label="{name} plot positions"><g transform="scale(1 -1)">{"".join(marks)}</g></svg><figcaption>{name.replace("-"," ")} · 45 × 45 m</figcaption></figure>'
def make():
    assert len(D['library'])==31
    for f in ['guide.js','guide.css','pajama.css']:shutil.copyfile(H/f,G/f)
    for k in D['library']:shutil.copyfile(W/'icons'/(k+'.png'),G/'Parts'/(k+'.png'))
    for img in sorted((L/'Media').glob('*.jpg')):
        if img.name[:2] in ('01','04','05','06','07','08','09','10','11','12','14','15','16','17','19'):shutil.copyfile(img,G/img.name)
    descriptions=[
    ('04-Carol','Carol Square','A furnished toy shop at the head of a court with two more shops facing in. Play the birds at frame 25 for an alternating high and low pose.'),
    ('05-Lantern','Lantern Lane','The workshop faces east here. Watch the carousel from the cocoa shop. The 8-second clip is the same motion in a new layout.'),
    ('06-Birdsong','Birdsong','An 8-second loop on its own plinth with no streets. Move Songbirds as a unit and keep the seven animated children together.'),
    ('07-Makers','At the paint bench','Two posed figures with separate stool, gift, bird and paint tin. A static vignette for detail shots.'),
    ('08-Kit','Parts library','All 31 pieces, laid out for inspection. Each marked collection has its own preview in Blender. The GLB is a static overview.')]

    scene=''
    for n,(pic,label,body) in zip(names,descriptions):
        v=D[n]
        scene+=f'''<article class="card"><img src="Guide/{pic}.jpg" alt="{label}"><small>{n} / {v['parts']} placements / {v['placed_triangles']:,} triangles</small><h3>{label}</h3><p>{body}</p><div class="links"><a href="Scenes/{n}.blend" download>BLEND</a><a href="GLB/{n}.glb" download>GLB</a><a href="Plans/{n}.csv" download>Plan CSV</a></div></article>'''
    cards='';rows=[['Part','Family','Path','Snap','X (m)','Y (m)','Z (m)','Triangles','Notes','Layers']]
    for name,v in sorted(D['library'].items(),key=lambda p:(p[1]['group'],p[0])):
        dim=' × '.join(f'{x:.3f}'.rstrip('0').rstrip('.') for x in v['extent'])
        cards+=f'''<article class="card" data-group="{v["group"]}"><img loading="lazy" src="Guide/Parts/{name}.png" alt="{name}"><small>{v["group"]} / {v["triangles"]:,} tris</small><h3>{name.replace("-"," ")}</h3><p>{html.escape(v["description"])}</p><p class="scale">Origin · {html.escape(v['origin'])}<br>{dim} m</p><a href="{v['path']}" download>Get {name}.glb</a></article>'''
        rows.append([name,v['group'],v['path'],v['origin'],*v['extent'],v['triangles'],v['description'],' / '.join(v['layers'])])
    table(K/'Plans'/'Catalogue.csv',rows)
    families=''.join(f'<option>{s}</option>' for s in sorted({v['group'] for v in D['library'].values()}))
    page=(H/'guide.html').read_text().replace('@@FAMILIES@@',families).replace('@@CARDS@@',cards).replace('@@SCENES@@',scene)
    write(K/'START.html',page.replace('@@MAPS@@',plan('a',names[0])+plan('b',names[1])))
    table(K/'FILES.csv',[['Relative path','Bytes','SHA-256']]+[[p.relative_to(K).as_posix(),p.stat().st_size,sha(p)] for p in files(K) if p.name!='FILES.csv'])
    archive(O/'Frostwick-v1.0.0.zip',[(p,p.relative_to(O)) for p in files(K)])
if __name__=='__main__':make()
