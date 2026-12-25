"""Offline English reference, generated from the actual production inventory."""
from pathlib import Path
from collections import Counter,defaultdict
import os,shutil,html,csv,json,hashlib
HERE=Path(__file__).resolve().parent
W=Path(os.environ['W'])
O=Path(os.environ['O'])
K=O/'Wheelhouse'
V=O/'Verification'
GUIDE=K/'Guide'
data=json.loads((V/'Build.json').read_text())
lib=data['library']
frames=json.loads((W/'web'/'Setup.json').read_text())['models']
maps=json.loads((V/'Plan-picking.json').read_text())
esc=html.escape
labels={
 'Open-Bay':('Open Bay','A complete shop, two people, a delivery bike and a clear aisle. The 9 × 9 m cutout drops into a larger town.'),
 'First-Ring':('First Ring','A bell test and a rear axle adjustment on a 6 × 6 m patch of paving. The bench, jig and hand tools come apart.'),
 'Fleet':('Fleet','All six stock cycles on one stage. Day Bell is hitched to a trailer. Look in the box for Keeper, the workshop cat.'),
 'Test-Loop':('Test Loop','A 45 × 45 m courtyard with four shops facing a practice circuit. Take out a straight and join the two bends directly.'),
 'Hire-Row':('Hire Row','A 45 × 45 m through-route with two kerb ramps, covered bike parking and shops facing the street.'),
 'Modules':('Modules','The full set in an inspection grid. Blender also contains 80 named collection assets with previews and their own local origins.')}
def nice(s):return esc(s.replace('-',' '))
def sha(file):return hashlib.sha256(file.read_bytes()).hexdigest()
def page(name,body):
    slug={'START':'Guide','Library':'Catalogue','Plans':'Plans'}[name]
    nav=''.join(f'<a href="{n}.html"'+(' class="active" aria-current="page"' if n==name else '')+f'>{a}</a>' for n,a in [('START','Guide'),('Library','Catalogue'),('Plans','Plans'),('Cycle-Studio','Cycle Studio ↗')])
    logo=(HERE/'builder.html').read_text().split('<svg',1)[1].split('</svg>',1)[0]
    header=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light"><title>{slug} · Wheelhouse</title><link rel="stylesheet" href="Guide/book.css"></head>
<body id="top"><header><a class="brand" href="START.html"><svg{logo}</svg>Wheelhouse <small>Field guide</small></a>
<nav aria-label="Kit">{nav}</nav></header>'''
    footer='''<footer><small>Pajama Miniatures &nbsp;/&nbsp; 006 &nbsp; · &nbsp; 1.0.0</small><a href="ART-LICENCE.txt">Art licence</a><a href="FILES.csv">File index</a><a href="#top">Back to top ↑</a></footer></body></html>'''
    (K/(name+'.html')).write_text(header+body+footer,encoding='utf-8')
def scenes():
    rows=[]
    for key,(title,desc) in labels.items():
        s=data[key]
        image='Campus-'+key if key in ('Test-Loop','Hire-Row') else 'Gallery' if key=='Modules' else key
        rows.append(f'''<article><a href="Scenes/{key}.blend"><img src="Guide/{image}.jpg" alt="{title} scene"></a>
        <h3>{title}</h3><p>{esc(desc)}</p>
        <p class="micro">{s['parts']} placements · {s['placed_triangles']:,} triangles</p>
        <div class="links"><a href="Scenes/{key}.blend">Blender</a><a href="GLB/{key}.glb">GLB</a><a href="Plans/{key}.csv">Positions</a></div></article>''')
    return ''.join(rows)
def frame_table():
    return ''.join(f'''<tr><td><a href="Library.html#{s['title'].replace(' ','-')}">{s['title']}</a></td>
     <td>{s['wheelbase']:.3f} m</td><td>{round(s['rear']*2000)} / {round(s['front']*2000)} mm</td><td>{', '.join(s['loads'].values())}</td></tr>''' for s in frames.values())
def start():
    body=(HERE/'start-body.html').read_text().replace('%%SCENES%%',scenes()).replace('%%FRAMES%%',frame_table())
    page('START',body)
def choose_rows(name):
    with (K/'Plans'/(name+'.csv')).open(newline='') as fp:
        for row in list(csv.reader(fp))[1:]:
            i,code,family,x,y,z,yaw,tris=row
            yield dict(id=int(i),code=code,group=family,x=float(x),y=float(y),z=float(z),yaw=float(yaw))
def shelf():
    cats=['Cycles','People','Buildings','Workshop','Furnishings','Accessories','Outside','Track','Ground']
    opts=''.join('<option>'+s+'</option>' for s in cats)
    places=defaultdict(list)
    for m in maps:
        for r in choose_rows(m['name']):places[r['code']].append(m['name']+'/'+str(r['id']))
    placements={r['code']:r['id'] for r in choose_rows('Modules')}
    cards=[]
    index=[]
    for group in cats:
        for name,s in lib.items():
            if s['group']!=group:continue
            title=nice(name);i=placements[name]
            dims=' × '.join(f'{x:.3f}' for x in s['extent'])
            where=f'<a href="Plans.html#{places[name][0]}">Locate ↗</a>' if places[name] else ''
            cards.append(f'''<article data-family="{group}" id="{name}">
             <figure><a href="{s['path']}" download><img src="Guide/Parts/{name}.jpg" loading="lazy" width="320" height="320" alt="{title}"></a></figure>
             <span class="code">#{i:02d} · {group}</span>
             <h3>{title}</h3><p class="desc">{esc(s['description'])}</p>
             <p class="dim">{dims} m<br>{s['triangles']:,} triangles · {len(s['layers'])} {'layer' if len(s['layers'])==1 else 'layers'}</p>
             <p class="origin"><b>Origin</b> &nbsp;{esc(s['origin'])}</p>
             <div class="links"><a href="{s['path']}" download>GLB ↓</a>{where}</div></article>''')
            index.append([i,name,group,s['path'],*s['extent'],*(s['site'] or ['','']),s['origin'],s['triangles'],len(s['layers']),s['bytes'],s['description']])
    with (K/'Plans'/'Catalogue.csv').open('w',newline='') as fp:
        csv.writer(fp).writerows([['Module gallery ID','Module','Category','File','X extent m','Y extent m','Z extent m','Plot X m','Plot Y m','Origin','Triangles','Layers','Bytes','Notes']]+sorted(index))
    body='''<main><div class="subhead"><div class="kicker">Library &nbsp; / &nbsp; 80 modules</div><h1>Pick a part</h1>
<p>Download any model below or append its <code>WH |</code> collection from <a href="Scenes/Modules.blend">Modules.blend</a>. Numbers match the gallery. Dimensions show the mesh bounds in Blender X, Y and Z. Use the <a href="Plans/Catalogue.csv">size table</a> for the larger snap plots.</p></div>
<section class="tools" aria-label="Find a module">
<label><span class="filter-label">Search</span><input type="search" placeholder="Try bell, helmet or bench" id="query"></label>
<label><span class="filter-label">Group</span><select id="family"><option value="">All parts</option>'''+opts+'''</select></label>
<button id="clear">Clear</button><output id="count">80 / 80</output></section>
<p hidden id="noResults">No match. Clear the search or try another group.</p><section id="items" class="catalogue">'''+''.join(cards)+'''</section></main>
<script>'''+(HERE/'library.js').read_text()+'''</script>'''
    page('Library',body)
def plan_viewer():
    info={'maps':{},'lib':{k:{col:v[col] for col in ['description','origin','path']} for k,v in lib.items()}}
    info['lib']['Service-Bell']={**info['lib']['Day-Bell'],'path':'GLB/First-Ring.glb'}
    for m in maps:
        name=m['name'];assert m['sha256']==sha(K/'Scenes'/(name+'.blend'))
        info['span']=m['span_m'];info['edge']=m['edge']
        info['maps'][name]={'rows':list(choose_rows(name)),'tiles':(W/'checks'/(name+'-rle.txt')).read_text()}
    js=json.dumps(info,separators=(',',':'),ensure_ascii=True).replace('<','\\u003c')
    body='''<main><div class="subhead"><div class="kicker">Plan desk &nbsp; / &nbsp; 3 m grid</div><h1>Find a placement</h1>
<p>Pick a visible surface or use the list to look beneath a roof. The pin shows the root in metres, measured from the southwest corner of the inner court. North is +Y. East is +X.</p></div>
<div class="jump"><div class="modes"><button data-layout="Test-Loop">Test Loop</button><button data-layout="Hire-Row">Hire Row</button></div>
<div class="links"><a href="Scenes/Test-Loop.blend" id="blend">Blender</a><a id="layout" href="GLB/Test-Loop.glb">Scene GLB</a><a id="csv" href="Plans/Test-Loop.csv">Positions</a></div></div>
<div class="desk"><section class="plan"><div id="map"><img id="image" src="Guide/Map-Test-Loop.jpg" alt="Test Loop from above"><canvas id="overlay" aria-hidden="true"></canvas></div>
<p class="micro" id="mapHint" role="status">Select a part on the plan.</p></section>
<section class="inspector"><label><span class="filter-label">Find a placement</span><input type="search" id="search" placeholder="Try #170, track or Otis"></label>
<label><span class="filter-label">Scene ID &nbsp; / &nbsp; module</span><select id="pick"></select></label>
<div class="row"><button id="back">Previous</button><output id="total"></output><button id="next">Next</button></div>
<div class="selected" id="selected"><img id="preview" src="Guide/Parts/Cycle-Works.jpg" alt="Cycle Works"><div id="tag" class="kicker"></div>
<h3 id="where">Cycle Works</h3><p id="explain"></p>
<dl class="details"><div><dt>Blender X</dt><dd id="value-x"></dd></div><div><dt>Blender Y</dt><dd id="value-y"></dd></div>
<div><dt>Blender Z</dt><dd id="value-z"></dd></div><div><dt>Yaw around Z</dt><dd id="value-yaw"></dd></div></dl>
<p><b>Origin</b> &nbsp;<span id="origin"></span></p><p id="reason"></p>
<div class="links" id="modelLinks"><a id="part" download href="GLB/Parts/Buildings/Cycle-Works.glb">Part GLB ↓</a><a id="entry" href="Library.html#Cycle-Works">In catalogue ↗</a></div></div>
</section></div><noscript>Use <a href="Plans/Test-Loop.csv">Test Loop</a> and <a href="Plans/Hire-Row.csv">Hire Row</a> for positions without JavaScript.</noscript>
<aside class="note">Scene IDs belong to this layout. A repeated model can have several IDs. In Blender, select the parent Empty and use the values above in the Item panel. The <a href="START.html#streets">street guide</a> explains the 39 m shared edge and the 45 m full pitch.</aside></main>
<script type="application/json" id="data">'''+js+'''</script><script>'''+(HERE/'pick.js').read_text()+'''</script>'''
    page('Plans',body)
def publish_local():
    GUIDE.mkdir(exist_ok=True)
    shutil.copyfile(HERE/'book.css',GUIDE/'book.css')
    for n in ('ART-LICENCE.txt','STUDIO-SOFTWARE.txt','README.txt'):shutil.copyfile(HERE/n,K/n)
    start();shelf();plan_viewer()
    print('Generated guide with',len(lib),'parts and',sum(m['instances'] for m in maps),'placements')
if __name__=='__main__':publish_local()

