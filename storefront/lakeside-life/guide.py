"""Write a portable, searchable field guide with literal links to every delivered model."""
from html import escape as esc
from collections import Counter
import shutil
from atlas import *
VERSION='1.0.0'
book=read('Build')
design=read('Recipes')
parts=book['library']
codes=book['short']
routes=book['path']
titles=book['labels']
themes=book['sets'][1:]+['Common']
sets_by_code={v:k for k,v in codes.items()}
main='Lakeside-Town'
week='Weekend-by-Rail'
program={
'Railway':('Clockwater-Station','Last call for the lake','Ada has her ticket ready. Silas raises the signal paddle as the railcar draws in behind the hall.',
  'Open the long ticket hall to reach the baggage scale, drawers and benches. The railcar, buffers, canopy, signal hut and track are separate modules. The short platform ends within this set.',
  'The platform and railcar','Boarding at the station',[('Station-Hall','The glazed station entrance')]),
'Post':('Parcel-Post','The noon pickup','Iris checks the next address while Jules balances two parcels on a dispatch tray.',
  'Move parcels between the sorting cases and scale. The street has a letter pillar, van and bicycle. Try the telegraph office for a second room in a different building.',
  'Behind the post counter','Iris and Jules outside the post office',[('Red-Brick','The brick façade and pillar box')]),
'Books':('Ink-and-Paper','Fresh off the press','Liv carries a finished volume outside. Otto is still holding the ink roller.',
  'The compact bookshop has a working area for printing, a reading counter and tall shelves. Open the bindery preset for a second workspace. The newspaper kiosk stands by itself.',
  'At the press','A new book and an ink roller',[('Corner-Bookshop','The bay window and painted fascia')]),
'Glasshouse':('Palm-House','The first cuttings','Nell brings water to the door. Remy carries the smallest plants in the collection.',
  'Remove the curved glass roof for a clear view of plant staging and the lily pool. The potting lodge has its own furniture. Plants, propagation tools, water lilies and pots are individual models.',
  'Beside the lily pool','A tray of plants at the door',[('Sunroom','The central barrel vault')]),
'Mill':('Mill-and-Oven','Bread before breakfast','Wren brings out a board of loaves. Sol has a measure of grain for the next batch.',
  'The bakery and its oven occupy the main floor. The wheel sits on a separate stone channel outside. Choose the Scene version for the wheel and bridge. The bread workshop adds equipment for processing grain.',
  'The waterwheel and leat','The first batch of bread',[('Mill-Corner','The corner of the mill')]),
'Photo':('Silverlight','A portrait sitting','June has taken her mark. Kit closes a hand on the cable release.',
  'Use the daylight studio with the backdrop, portrait camera and reflector. The darkroom booth is a model within the building. The camera workshop contains more processing equipment.',
  'Inside the studio','Kit and June in the studio',[]),
'Tailor':('Needle-and-Thread','Choosing a colour','Bram brings a paper pattern to the door. Mai has a selection of coloured reels.',
  'Look inside for a curtained fitting space, treadle machine, cutting table and dress form. The pressing room preset places a separate sewing station in the smaller Coach House.',
  'The cutting table','Pattern paper and thread',[('Silk-Shop','The striped awning and curved display')]),
'Inn':('Lakeside-Inn','Rooms by the water','Flora sets out tea on the terrace while Ellis waits near the door with a brass key.',
  'Use Roofs off to see the two furnished bedrooms and stair landing. Choose Roofs off + inn lobby to reach the reception desk and piano. The skiff, jetty and water are in the small scene.',
  'The lobby','Tea on the veranda',[('Waterfront','Balconies overlooking the jetty'),('The-Key','Ellis with the room key'),('Landing','Looking down the stairwell')]),
'Common':('Concert-Pavilion','Music on the green','Conrad calls the band to order. Alma is ready for the first note.',
  'The shared set supplies the central park, five additional buildings, street tiles, vehicles, wildlife, instruments, street furniture and eight people. Some pieces are used in the surrounding districts instead of the park scene.',
  'The gelato stand','On the bandstand',[('The-Bandstand','The concert pavilion'),('Picnic','A picnic on the grass'),('Spaniel','A walk with the spaniel'),('Lily-pond','At the pond'),('The-Reader','A quiet spot to read'),('Ice-Cream','Gelato in the park'),('Artist','A painter at work')])}
hands=['Ada-Boarding','Iris-Delivery','Jules-Sorting','Liv-Binder','Nell-Gardener','Remy-Botanist','Wren-Baker','Kit-Photographer','Mai-Dressmaker','Ellis-Porter','Celia-Painter','Lewis-Reader','Lina-Sundae','Joy-Walker']
annex=design['annex']
listing_order=list(design['parts'])
used=set()
def as_code(key):
    chars='0123456789abcdefghijklmnopqrstuvwxyz'
    p=listing_order.index(key)
    return chars[p//36]+chars[p%36]
def fmt(name):return esc(name.replace('-',' '))
def img(pic,caption,fast=False):
    used.add(pic)
    return f'<img src="Guide/{pic}.jpg" alt="{esc(caption)}" decoding="async" loading="{"eager" if fast else "lazy"}">'
def portrait(pic,caption,cls='',fast=False):
    return f'<figure class="{cls}"><a class="light" href="Guide/{pic}.jpg">{img(pic,caption,fast)}</a><figcaption>{esc(caption)}</figcaption></figure>'
def builder(kind,key,label,cls='chip'):
    return f'<a class="{cls}" href="Builder/index.html#{kind}/{key}">{esc(label)}</a>'
def grab(path,label,cls='chip'):
    return f'<a class="{cls}" href="{path}" download>{esc(label)}</a>'
def scene(item,ext='blend',label=None,cls='chip'):
    return grab(routes[item]+'.'+ext,label or ('Blender' if ext=='blend' else ext.upper()),cls)
def sizes(item):
    low,high=book[item]['world_bounds_m']
    return ' × '.join(f'{b-a:.3f}'.rstrip('0').rstrip('.') for a,b in zip(low[:2],high[:2]))+' m'
def kit_names(k):
    return [n for n in listing_order if parts[n]['group']==k]
def section(k,n):
    entry,tag,blurb,inside,focus,story,other=program[k]
    title=titles[k]
    short=codes[k]
    alt=[('Story-'+k,story),('Inside-'+k,'The park stage' if k=='Common' else 'Ground floor with the roof removed'),('Rear-'+k,'Looking across the back'),('Focus-'+k,focus)]
    alt.extend([('Focus-'+pic,caption) for pic,caption in other])
    if k=='Inn':alt.append(('Guest-rooms','The upper floor and two bedrooms'))
    alt.append(('District-'+k,'Street plan for LL1-'+short+'0'))
    views=''.join(portrait(*p) for p in alt)
    numbers='00' if k=='Common' else f'{n:02d}'
    return f'''<details class="stop" name="stop" id="stop-{k}">
    <summary><div class="cover">{img('Set-'+k,title+' in its small scene')}<b>{numbers}</b></div>
    <div class="intro"><span class="kicker">{len(kit_names(k))} models &nbsp; / &nbsp; {sizes(k)} scene</span>
    <h3>{title}</h3><p>{tag}</p><span class="expand" aria-hidden="true"></span></div></summary>
    <div class="route"><div class="slice"><div>{portrait('Set-'+k,title+' from the front')}</div>
    <div class="note"><h3>{tag}</h3><p>{blurb}</p><p>{inside}</p>
    <div class="actions">{scene(k)}{scene(k,'glb')}{builder('sets',short,'Small scene')}{builder('rooms',entry,'Furnished assembly')}{builder('town','LL1-'+short+'0','Street block')}</div>
    <p><a href="#catalogue" data-find="{k}">See all {len(kit_names(k))} parts</a> &nbsp; · &nbsp;
    {builder('tray',''.join(map(as_code,kit_names(k))),'Open a tray of this set','plain')}</p></div></div>
    <div class="pictures">{views}</div></div></details>'''
def cast_strip(i):
    names=[n.split('-')[0] for n in design['people'][(i-1)*4:i*4]]
    return portrait('Cast-'+str(i),', '.join(names[:-1])+' and '+names[-1])
def assembly(k,rows):
    s=parts[rows[0][0]]['site']
    w=' × '.join(map(str,s))+' m'
    n=annex.get(k,k.replace('-',' '))
    if k.startswith('Annex-'):cover='Annex-'+k[6:]
    else:cover='Index/'+k
    return f'''<article class="room">{portrait(cover,n)}
    <div class="room-text"><h4>{esc(n)}</h4><p>{w} · {len(rows)} {"piece" if len(rows)==1 else "pieces"}</p>
    {builder('rooms',k,'View and export ↗','plain')}</div></article>'''
def row(k):
    r=book[k]
    suffix=' · '+sizes(k) if k!='Catalogue' else ''
    return f'''<tr><th scope="row">{titles[k]}<small>{esc(routes[k])}</small></th><td>{r['parts']:,} placements{suffix}<small>{r['placed_triangles']:,} drawn · {r['stored_triangles']:,} stored triangles</small></td>
    <td><div class="actions">{scene(k,'blend',f"BLEND {r['blend_bytes']/1e6:.1f} MB")}{scene(k,'glb',f"GLB {r['glb_bytes']/1e6:.1f} MB")}{scene(k,'csv')}</div></td></tr>'''
def card(key):
    r=parts[key]
    title=fmt(key)
    ident=as_code(key)
    dims=' × '.join(f'{v:.3f}'.rstrip('0').rstrip('.') for v in r['extent'])+' m'
    site=(' · '+ ' × '.join(map(str,r['site']))+' m site') if r['site'] else ''
    return f'''<article class="object" data-id="{ident}" data-name="{key}" data-theme="{r['group']}" data-category="{r['category']}">
    <a class="light" href="Guide/Index/{key}.jpg">{img('Index/'+key,title)}</a>
    <div class="copy"><span class="cat">{esc(r['theme'])} · {esc(r['category'])}</span>
    <h4>{title}</h4><p>{esc(r['description'])}</p>
    <small>{dims}<br>{r['triangles']:,} triangles{site}<br>{esc(r['anchor'])}</small>
    <div class="actions">{grab(r['path'],'GLB')}{builder('part',key,'View') }
    <button type="button" class="pick js" aria-label="Add {title} to tray" aria-pressed="false">+ Add</button></div></div></article>'''
def options(seq):return ''.join(f'<option value="{esc(k)}">{esc(label)}</option>' for k,label in seq)
def chips(items):return ''.join(f'<a href="#catalogue" data-kind="{name}">{label}</a>' for name,label in items)
def build_guide():
    order=sorted(parts,key=lambda n:(themes.index(parts[n]['group']),parts[n]['category']!='Building',parts[n]['category']!='People',parts[n]['category'],n))
    defs=Counter(t['category'] for t in parts.values())
    assert len(order)==400 and len(set(as_code(k) for k in order))==400
    markup=(ROOT/'guide.template.html').read_text()
    panels={
       'drawn':format(book[main]['placed_triangles'],','),'stored':format(book[main]['stored_triangles'],','),
       'style':(ROOT/'guide.css').read_text(),'script':(ROOT/'guide.js').read_text(),
       'brand':(ROOT/'index.html').read_text().split('<svg',1)[1].split('</svg>',1)[0],
       'stops':''.join(section(k,n+1) for n,k in enumerate(themes)),
       'tiles':''.join(card(k) for k in order),'cast':''.join(cast_strip(i) for i in range(1,7)),
       'hands':''.join(portrait('Hands-'+k,fmt(k)) for k in hands),
       'levels':''.join(portrait('Levels-'+k,titles[k]) for k in ['Inn','Railway','Glasshouse','Tailor']),
       'assemblies':''.join(assembly(k,r) for k,r in design['rooms'].items()),
       'filelist':''.join(row(k) for k in book['keys']),
       'themes':options((k,titles[k]+' ('+str(len(kit_names(k)))+')') for k in themes),
       'kinds':options((k,k+' ('+str(n)+')') for k,n in sorted(defs.items())),
       'codes':''.join(f'<li><b>{codes[k]}</b>{titles[k]}</li>' for k in themes),
       'links':chips([('Building','Buildings'),('People','Figures'),('Vehicle','Vehicles'),('Furniture','Furniture'),('Ground','Ground tiles'),('Plants','Plants')]),
       'town':portrait('Overview-'+main,'Lakeside Town from the southeast','',True),
       'townplan':portrait('Map-'+main,'Nine districts · North up'),
       'week':portrait('Overview-'+week,'Weekend by Rail · Four districts'),
       'weekplan':portrait('Map-'+week,'Weekend by Rail · North up'),
       'tryTray':builder('tray',''.join(map(as_code,['Ada-Boarding','Postal-Van','Tag-Suitcase','Letter-Pillar','Signal-Hut','Potted-Palm'])),'Try a six-piece selection ↗','plain'),
       'hero':portrait('Set-Harbour-Walk','Harbour Walk · Eight locations on one waterfront','',True),
       'evening':portrait('Harbour-Evening','Harbour Walk at blue hour'),
       'quay':''.join(portrait('Harbour-'+name,caption) for name,caption in [
             ('Quay','Along the quay in daylight'),('Twilight','The same camera at dusk'),('Festival','On stage in the afternoon'),
             ('Music','The evening concert'),('Station','Arrival at Clockwater'),('Night-Station','Last light at the station'),
             ('Plan','The 45 m square seen from above')]),
       'feature':portrait('Story-Mill','Wren and Sol at the mill'),
       'ui':''.join(portrait('Builder-'+k,t) for k,t in [('Town-plan','Select a plot from the map'),('Station-3D','Check the block in 3D'),('Custom-3D','A different four-block street plan'),('Inn-lobby','Choose Roofs off + inn lobby'),('Inn-separated','Set Separate levels to 4.5 m in the complete inn'),('Part-3D','Inspect a single model'),('Tray-3D','A selection with a rotated roofless building')])}
    for k,s in panels.items():
        tag='[['+k+']]'
        assert tag in markup,k
        markup=markup.replace(tag,s)
    assert '[[' not in markup
    shutil.copyfile(ROOT/'ART-LICENCE.txt',KIT/'ART-LICENCE.txt')
    (KIT/'START.html').write_text(markup)
    print('Guide',len(markup),'characters.',len(used),'linked images.')
if __name__=='__main__':build_guide()
