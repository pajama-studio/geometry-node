"""Build the offline English index and CSV from the verified part data."""
from pathlib import Path
from html import escape
import json,os,csv,sys
from collections import defaultdict
HERE=Path(__file__).resolve().parent
BASE=Path(os.environ.get('MD_OUT',HERE/'Output')).resolve()
KIT=BASE/'Market-Day'
info=json.loads((BASE/'Verification'/'Build.json').read_text())
version=info['version']
def build_guide():
    page=(HERE/'START.template.html').read_text()
    scenes=[]
    for k in ('First-Sale','Stocked-Hall','Hall-Square','Open-Street','Modules'):
        d=info[k]
        scenes.append(f"""<tr><td><b>{k.replace('-', ' ')}</b></td>
          <td><a href="Scenes/{k}.blend">.blend · {d['blend_bytes']/1048576:.1f} MiB</a></td>
          <td><a href="GLB/{k}.glb">GLB · {d['glb_bytes']/1048576:.1f} MiB</a></td>
          <td><a href="Plans/{k}.csv">CSV</a></td><td>{d['parts']}</td>
          <td>{d['stored_meshes']}</td><td class="cost">{d['placed_triangles']:,}</td></tr>""")
    cards=[]
    for key,n,controls,note in (
        ('Orchard','Orchard','2.76 m · 4 crates · 83% stock','Poppy stripes. Fully extended shade and a scale on the right.'),
        ('Roots','Root cellar','2.28 m · 3 crates · 100% stock','Moss stripes, 75% shade extension and a scale.'),
        ('Florist','Flower shop','2.53 m · 4 pails · 94% stock','Delft blue stripes and a 90% shade extension.'),
        ('Packing','Closing time','1.95 m · 3 crates · empty','Maize stripes. Front shade rolled back and the scale packed away.')
    ):
        path=f'Guide/Stand-{key}.jpg'
        cards.append(f'<figure data-notes="{note}"><a href="{path}"><img loading="lazy" src="{path}" alt="{n} preset"></a><figcaption><b>{n}</b><span>{controls}</span></figcaption></figure>')
    by_category=defaultdict(list)
    index=[]
    tab=[['ID','Module','Family','Standalone GLB','Site width m','Site depth m',
         'X min m','Y min m','Z min m','X max m','Y max m','Z max m','X span m','Y span m','Z span m',
         'Triangles','GLB bytes','Mesh layers','Description']]
    for i,(k,d) in enumerate(info['library'].items(),1):
        dims=' × '.join(f'{v:.2f}' for v in d['extent'])+' m'
        site=d['site']
        lot=f' · {site[0]} × {site[1]} m lot' if site else ''
        name=escape(k)
        by_category[d['group']].append(f"""<article class="asset">
        <a href="{d['path']}"><img src="Guide/Index/{name}.jpg" alt="" width="210" height="210" loading="lazy"><b>{name}</b></a>
        <p>{escape(d['description'])}</p><small>{dims}</small><small>{d['triangles']:,} tris{lot}</small></article>""")
        tab.append([i,k,d['group'],d['path'],*(site or ['','']),*d['minimum'],*d['maximum'],*d['extent'],
                    d['triangles'],d['bytes'],' | '.join(d['layers']),d['description']])
    for name,items in by_category.items():
        index.append(f'<div class="asset-family" data-name="{name}"><h3 class="asset-heading">{name} · {len(items)}</h3><div class="asset-grid">'+''.join(items)+'</div></div>')
    with (KIT/'PARTS.csv').open('w',newline='') as stream:
        csv.writer(stream).writerows(tab)
    for k,l in [('[[SCENES]]',scenes),('[[INDEX]]',index),('[[PRESETS]]',cards)]:
        assert page.count(k)==1
        page=page.replace(k,'\n'.join(l))
    (KIT/'START.html').write_text(page)
    print('Built',len(tab)-1,'part cards and',len(scenes),'scene rows.')
if __name__=='__main__':build_guide()
