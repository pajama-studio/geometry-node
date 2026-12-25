"""Create a portable HTML field guide, search catalogue and scale index."""
from html import escape as esc
from pathlib import Path
from collections import defaultdict
import os,json,csv
HERE=Path(__file__).resolve().parent
BASE=Path(os.environ.get('MD_OUT',HERE/'Output')).resolve()
KIT=BASE/'Market-Day'
CHECK=BASE/'Verification'
def data(k):
    return json.loads((CHECK/(k+'.json')).read_text())
info=data('Build')
version=info['version']
assert version=='1.1.0'
scenes={
 'First-Sale':('6 × 6 m','Start with the apple handoff, a stand and a delivery cart. The tree canopy extends past the base.'),
 'Honey-Kiosk':('9 × 9 m','A one-bay hatch, stocked counter, honey cart, hives and a customer.'),
 'Tea-Lane':('9 × 12 m','A deep two-bay café, awning, outdoor seating and a barista.'),
 'Kiln-Yard':('12 × 12 m','A potter paints a vase beside her kiln shop and a rack of finished pieces.'),
 'Ferry-Landing':('15 × 12 m','A timber landing, footbridge, dinghy, fish stand and delivery van.'),
 'Stocked-Hall':('9 × 12 m','Eight counters under one portico. Start here to replace a stall.'),
 'Hall-Square':('45 × 45 m','A central covered exchange, fruit stands and seven shops.'),
 'Canal-Market':('45 × 45 m','The long canal, arch bridge, landing, willows and fish exchange.'),
 'Honey-Gardens':('45 × 45 m','A bandstand, beehives, nursery and open-air dining.'),
 'Open-Street':('45 × 45 m','An outdoor lane of stands in front of the covered market.'),
 'Market-Town':('84 × 84 m','Four connected blocks with 29 building placements, nine junctions and ten extra street deliveries.'),
 'Modules':('Native scale','Every part at its actual size. Each collection asset has an individual preview.'),
}
def pretty(k):return k.replace('-',' ')
def frame(file,alt,w=700,h=556):
    return f'<a class="photo" href="Guide/{file}.jpg"><img src="Guide/{file}.jpg" width="{w}" height="{h}" alt="{esc(alt)}" loading="lazy"></a>'
def scene_grid():
    for k,(size,note) in scenes.items():
        d=info[k]
        pic=frame('modules' if k=='Modules' else k,pretty(k)+' overview')
        yield f"""<article class="scene" id="scene-{k}">{pic}
        <div class="base"><div class="eyebrow">{size} &nbsp; / &nbsp; {d['parts']:,} placements</div>
        <h3>{pretty(k)}</h3><p>{note}</p><div class="load"><a href="Scenes/{k}.blend">Blender</a>
        <a href="GLB/{k}.glb">GLB</a><a href="Plans/{k}.csv">Plan CSV</a></div>
        <small>{d['placed_triangles']:,} triangles · {d['stored_meshes']:,} stored meshes</small></div></article>"""
def cost_rows():
    for k in scenes:
        d=info[k]
        yield f"""<tr><th scope="row">{pretty(k)}</th><td>{d['blend_bytes']/1048576:.1f} MiB</td>
        <td>{d['glb_bytes']/1048576:.1f} MiB</td><td>{d['stored_triangles']:,}</td>
        <td>{d['placed_triangles']:,}</td></tr>"""
def rooms():
    for key,item in data('Rooms-and-pitches')['rooms'].items():
        row=info['library'][key]
        x,y,z=item['example_position']
        a,b,width=item['entrance_intervals_m'][0]
        yield f"""<article class="room">
        {frame(key+'-inside',pretty(key)+' with the roof hidden',584,544)}
        <div class="base"><h3><a href="{row['path']}">{pretty(key)}</a></h3>
        <p>{esc(row['description'])}</p><small>Front opening &nbsp; {width:.2f} m</small>
        <div class="number">({x:.3f}, {y:.3f}, {z:.3f})</div></div></article>"""
def presets():
    tests={}
    for sample in data('Stand-tests')['tests']:
        tests.setdefault(sample['kind'],sample)
    assert len(tests)==12
    for key,opt in tests.items():
        file='Stand-'+key.title()
        caption=info['library'][file]['description'].split(' / ')[0]
        shade=f"{opt['reach']*100:g}%"
        stock=f"{opt['stocked']*100:g}%"
        note=opt['stripe']+' stripes · '+shade+' shade · '+stock+' stock · '+('with scale' if opt['weigh'] else 'no scale')
        short=f"{opt['width']:.2f} m · {opt['count']} containers"
        yield f"""<figure data-notes="{note}"><a href="Guide/{file}.jpg" aria-label="Preview {caption}">
        <img src="Guide/{file}.jpg" alt="{caption} stand" loading="lazy" width="678" height="529"></a>
        <figcaption><b>{caption}</b><small>{short}</small><span class="fallback">{note}</span></figcaption></figure>"""
def catalogue():
    families=defaultdict(list)
    table=[['ID','Module','Family','Standalone GLB','Site width m','Site depth m',
         'X min m','Y min m','Z min m','X max m','Y max m','Z max m','X span m','Y span m','Z span m',
         'Triangles','GLB bytes','Mesh layers','Description']]
    for i,(k,d) in enumerate(info['library'].items(),1):
        dim=' × '.join(f'{v:.3f}'.rstrip('0').rstrip('.') for v in d['extent'])+' m'
        site=d['site']
        lot=f'<small>Module &nbsp; {site[0]} × {site[1]} m</small>' if site else ''
        family=d['group']
        label=pretty(k)
        layers=' · '.join(d['layers'])
        families[family].append(f"""<article class="asset" data-id="{i}" data-code="{esc(k)}" data-tris="{d['triangles']}">
        <a class="icon" href="Guide/Index/{k}.jpg"><img loading="lazy" src="Guide/Index/{k}.jpg" width="256" height="256" alt="{esc(label)} preview"></a>
        <div class="base"><div class="eyebrow">No. {i:03d} &nbsp; / &nbsp; {esc(family)}</div>
        <h4>{esc(label)}</h4><p>{esc(d['description'])}</p><small>{dim}</small>{lot}
        <details><summary>{d['triangles']:,} triangles</summary><small>{esc(layers)}</small></details>
        <a class="take" href="{d['path']}" download="{k}.glb">{k}.glb</a></div></article>""")
        table.append([i,k,family,d['path'],*(site or ['','']),*d['minimum'],*d['maximum'],*d['extent'],
                    d['triangles'],d['bytes'],' | '.join(d['layers']),d['description']])
    with (KIT/'PARTS.csv').open('w',newline='') as fp:csv.writer(fp).writerows(table)
    index=[]
    options=[]
    assert len(families)==18 and len(table)==257
    for name,items in families.items():
        index.append(f'<section class="family" data-group="{name}"><h3>{name}<span>{len(items)}</span></h3><div class="assets">'+''.join(items)+'</div></section>')
    for name,items in sorted(families.items()):
        options.append(f'<option value="{name}">{name} ({len(items)})</option>')
    return index,options
def build_guide():
    page=(HERE/'START.template.html').read_text()
    index,options=catalogue()
    for k,gen in [('SCENES',scene_grid()),('ROOMS',rooms()),('INDEX',index),('COST',cost_rows()),
        ('OPTIONS',options),('PRESETS',presets())]:
        marker='[['+k+']]'
        assert page.count(marker)==1,marker
        page=page.replace(marker,'\n'.join(gen))
    assert '[[' not in page
    (KIT/'START.html').write_text(page)
    print('Built 256 part cards, 9 room examples, 12 stand previews and 12 scene records.')
if __name__=='__main__':build_guide()

