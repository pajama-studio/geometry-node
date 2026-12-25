"""Generate an English, file:// guide with real thumbnails and placement tables."""
from atlas import *
from html import escape as esc
from collections import Counter
from string import Template
from urllib.parse import quote
def pretty(k):return k.replace('-',' ')
def size(x):return f'{x/1048576:.1f} MiB' if x>=1048576 else f'{x/1024:.0f} KiB'
book=read('Build')
recipe=read('Recipes')
parts=book['library'];labels=book['labels']
themes=recipe['themes'];sets=themes+['Kit']
def studio(k):
    return 'Builder/index.html#'+('room=' if k in themes else 'practice=')+k
def links(k):
    base=book['path'][k]
    urls=[f'<a href="{base}.{ext}" download>{name}</a>' for ext,name in [('blend','Blender'),('glb','GLB'),('csv','CSV')]]
    if k!='Catalogue':urls.append(f'<a class="go" href="{studio(k)}">Studio ↗</a>')
    return '<div class="links">'+''.join(urls)+'</div>'
copy=[
 'A check-in bell, a telephone, tea and room for an arriving visitor.',
 'Two angled chairs, a notebook and a low table between them.',
 'A loveseat, a separate armchair and a set of conversation cards.',
 'A shared table with a small village, loose pegs and a drawing pad.',
 'A reading tent, a wooden train, a dollhouse and a rocking pony.',
 'An easel, a painting table, a rolling cart and a clay workbench.',
 'A circle of chairs, a sketch board and a tea trolley.',
 'A desk, camera, microphone and a screen with a removable illustration.'
]
def room_card(i,k):
    return f'''<article class="room"><a class="picture" href="{studio(k)}"><img src="Guide/Rooms/{k}.jpg" alt="{labels[k]} with the roof and two walls removed" loading="lazy"></a><div class="pad">
    <small>ROOM {i+1:02d} &nbsp; / &nbsp; {book[k]['parts']} PLACEMENTS</small>
    <h3>{labels[k]}</h3><p>{copy[i]}</p>{links(k)}</div></article>'''
def locations():
    for k,image,headline,spec,body in [
        ('First-Visit','First-Visit','First Visit','12 × 9 m','Open reception and one counseling room side by side. Start here for a smaller scene with six figures.'),
        ('Kit','Kit','Open day courtyard','12 × 9 m','Try the House Kit in a little outdoor workspace with a coffee counter, two pergolas and a laptop.'),
        ('Willow-House','Willow-House@Inside','Willow House','36 × 21 m','Eight rooms flank a 3 m gallery. Roofs start hidden in Blender. The GLB includes the complete roof.'),
        ('Garden-Practice','Garden-Practice','Garden Practice','33 × 39 m','Four pairs face a fountain court. Hide the roofs to look inside. The two entries are on opposite sides.')]:
        yield f'''<article class="location"><a class="picture" href="{studio(k)}"><img loading="lazy" src="Guide/Photos/{image}.jpg" alt="{headline}"></a><div class="pad"><small>{spec} &nbsp; / &nbsp; {book[k]['parts']} PLACEMENTS</small><h3>{headline}</h3><p>{body}</p>{links(k)}</div></article>'''
def file_row(k):
    s=book[k]
    return f'''<tr><th>{labels[k]}<code>{book['path'][k]}</code></th><td>{s['parts']:,}</td><td>{s['placed_triangles']:,}</td><td>{s['stored_triangles']:,}</td>
<td><a href="{book['path'][k]}.blend" download>{size(s['blend_bytes'])}</a></td><td><a href="{book['path'][k]}.glb" download>{size(s['glb_bytes'])}</a></td><td><a href="{book['path'][k]}.csv" download>CSV</a></td></tr>'''
def shell_row(k):
    s=recipe['rooms'][k]
    def part(c):return f'<a href="Builder/index.html#part={c}">{c}</a>'
    return f'''<tr><th>{labels[k]}</th><td>{part(s['box'])}</td><td>{part(s['walls'][1][0])}</td><td>{part(s['roof'])}</td><td>{s['back'][0][1]:.3f}</td></tr>'''
def part_card(code):
    p=parts[code]
    label=pretty(code)
    dim=' × '.join(f'{int(round(x*1000)):,}' for x in p['extent'])+' mm'
    return f'''<article class="part" data-code="{code}" data-kind="{esc(p['category'])}" data-family="{p['group']}" data-tri="{p['triangles']}">
    <button class="miniature" aria-pressed="false" aria-label="Add {label} to tray" title="Add or remove {label}"><img loading="lazy" src="Guide/Parts/{code}.jpg" alt="{label}" width="228" height="228"><span aria-hidden="true">+</span></button>
    <div class="parttext"><small>{esc(p['category'])} &nbsp; / &nbsp; {esc(p['theme'])}</small><h4>{label}</h4><p>{dim}</p>
    <details><summary>{p['triangles']:,} triangles</summary><p>{esc(p['description'])}</p><p><b>Origin</b> · {esc(p['anchor'])}</p><code>{code}</code></details>
    <div class="links"><a href="{p['path']}" download>GLB</a><a class="go" href="Builder/index.html#part={code}">Inspect ↗</a></div></div></article>'''
def select(keys,label):return ''.join('<option value="'+esc(k)+'">'+esc(label(k))+'</option>' for k in keys)
def make_guide():
    assert len(parts)==400
    source=Template((ROOT/'guide.template.html').read_text())
    val=source.substitute(logo=(ROOT/'index.html').read_text().split('<svg',1)[1].split('</svg>')[0],
            rooms='\n'.join(room_card(i,k) for i,k in enumerate(themes)),
            examples='\n'.join(locations()),shells='\n'.join(shell_row(k) for k in themes),
            sets=select(sets,lambda k:labels[k]),categories=select(sorted({v['category'] for v in parts.values()}),lambda k:k),
            cards='\n'.join(part_card(k) for k in parts),files='\n'.join(file_row(k) for k in book['keys']))
    (KIT/'START.html').write_text(val)
    for name in ('guide.css','guide.js'):shutil.copyfile(ROOT/name,GUIDE/name)
    print('Guide',len(val),len(parts),len(themes),len(book['keys']))
if __name__=='__main__':make_guide()

