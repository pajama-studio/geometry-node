"""Bundle one buyer archive and independently verifiable seller media."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED,ZIP_STORED
from html.parser import HTMLParser
from urllib.parse import unquote,urlsplit
from PIL import Image
import html,unicodedata,sys,json,re,hashlib,shutil,csv,io,collections

P=Path(__file__).resolve().parent
D=P.parent/'build/block'
src,out=map(lambda s:Path(s).resolve(),sys.argv[1:3])
assert out.name in ('Quayside-Block','QB') and src.is_file()
B=out/'Quayside-Block'
L=out/'Listing'
M=L/'Media'
V=out/'Verification'
zipname='Quayside-Block-v2.0.2.zip'
def sha(raw):return hashlib.sha256(raw).hexdigest()
def digest(p):return sha(p.read_bytes())
assert src.name=='Quayside-v1.0.2.zip' and digest(src)==(src.parent/'Verification/Input.sha256').read_text().split()[0]
def read(key):return json.loads((D/(key+'.json')).read_text())
def save(p,data):
    p.parent.mkdir(parents=True,exist_ok=True)
    if isinstance(data,str):data=data.encode('utf-8')
    if not p.is_file() or data!=p.read_bytes():p.write_bytes(data)
    return p
def copy(p,t):return save(t,p.read_bytes())
def csvfile(rows,name):
    stream=io.StringIO()
    csv.writer(stream,lineterminator='\n').writerows(rows)
    save(B/'Plans'/name,stream.getvalue())
def validate_text(text,name):
    s=html.unescape(unicodedata.normalize('NFKC',text))
    for c in s:
        if c.isalpha():assert 'LATIN' in unicodedata.name(c,''),(name,c)
    assert not re.search(r'\b(?:chinese|bilingual|multilingual|dual[ -]language|zh(?:[-_][a-z]+)?)\b|@@|/Users/',s,re.I),name
class Scan(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs=[];self.ids=[];self.lang=[];self.pics=[]
    def handle_starttag(self,t,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if 'lang' in a:self.lang.append(a['lang'])
        if 'href' in a:self.refs.append(a['href'])
        if t=='img':
            assert a['src'] and a['alt']
            self.refs.append(a['src'])
            self.pics.append(a['src'])
        assert t not in ('script','button','select','iframe') and 'hreflang' not in a

exp=read('exports')
imp=read('reimport')
geo=read('geometry-report')
hh=read('house-report')
ww=read('window-report')
assert exp.keys()==imp.keys() and len(exp)==27
assert all(v['bad_samples']==0 and not v['issues'] and v['triangles']==exp[n]['triangles'] for n,v in geo.items())
houses=sorted(n for n in exp if n[0].isnumeric())
assert len(houses)==8 and sorted(ww)==houses[1:]
balcony=ww[houses[5]]
rays={k:[v['visible_upper_furnishing_hits'] for v in t['through_panes'] if 'visible_upper_furnishing_hits' in v] for k,t in balcony.items()}
assert len(rays['blend'])==3 and min(rays['blend'])>0 and rays['glb']==rays['blend'],rays
ray_string=', '.join(str(x) for x in rays['blend'])
assert sum('Upper room' in hh[h]['layers'] for h in houses)==4
assert len(hh)==10 and hh['extension']['road_rays']==960
allparts=[n for n in exp if n not in houses+['Block-A','Block-B','Modules']]
tiles=allparts[:5]; loose=allparts[5:]
assert all(k.endswith(('x3','x6')) for k in tiles) and len(loose)==11
rows=[['name','x_min_m','y_min_m','z_min_m','x_max_m','y_max_m','z_max_m','displayed_triangles','mesh_nodes']]
for n,stats in exp.items():
    file=D/'glb'/(n+'.glb')
    assert stats['sha256']==digest(file) and stats['triangles']==imp[n]['triangles']
    rows.append([n,*stats['bounds'][0],*stats['bounds'][1],stats['triangles'],stats['meshes']])
    folder='Pieces' if n in allparts else 'Houses' if n in houses else ''
    copy(file,B/'GLB'/folder/file.name)
    if n not in allparts:
        blend=D/(n+'.blend')
        copy(blend,B/('Houses' if n in houses else 'Scenes')/blend.name)
csvfile(rows,'Bounds.csv')
for n in ('Block-A','Block-B'):
    rows=[['id','collection','piece','x_m','y_m','z_m','z_rotation_degrees']]
    rows.extend([i,cat,name,*[round(p,6) for p in xyz],round(rot,7)] for i,(cat,name,xyz,rot) in enumerate(read(n)))
    assert len(rows)==247
    csvfile(rows,n+'.csv')
guide=(P/'START.html').read_text()
detail=['Cutter, ribbed hull and a furnished repair bench','Clock workshop and study','Dining room, counter and guest room','Oven, bread and preparation table',
        'Wheel, pottery and drying bench','Sitting room, desk and bedroom','Rolls of sailcloth, hoist and cutting table','Sitting room and upstairs dining table']
def house_row(i,n):
    h=exp[n]['bounds'][1][-1]
    display=n.replace('-',' ').replace('Potters',"Potter's")
    return f'<tr><td><a href="Houses/{n}.blend">{display}</a></td><td>{h:.2f} m</td><td>{detail[i]}</td><td><a href="GLB/Houses/{n}.glb">GLB</a></td></tr>'
def link(n):return '<a href="GLB/Pieces/'+n+'.glb">'+n.replace('-',' ')+'</a>'
guide=guide.replace('@@HOUSES@@','\n'.join(house_row(i,n) for i,n in enumerate(houses)))
guide=guide.replace('@@TILES@@',''.join('<li>'+link(n)+'</li>' for n in tiles))
guide=guide.replace('@@LOOSE@@',' · '.join(link(n) for n in loose))
guide=guide.replace('@@TRIS@@',format(exp['Block-A']['triangles'],','))
save(B/'START.html',guide)
for f in sorted((D/'gallery/Guide').glob('*.jpg')):copy(f,B/'Guide'/f.name)
with ZipFile(src) as z:
    assert len(z.namelist())==38 and z.testzip() is None
    for item in z.namelist():
        t=B/'Original'/Path(item).relative_to('Quayside')
        assert t.resolve().is_relative_to(B)
        save(t,z.read(item))
for f in ['Listing-EN.md','Seller-notes.md']:copy(P/f,L/f)
inventory=B/'FILES.txt'
save(inventory,'')
def visible(folder):
    return sorted(p for p in folder.rglob('*') if p.is_file() and not any(x.startswith('.') for x in p.relative_to(folder).parts))
files=visible(B)
save(inventory,'QUAYSIDE / MODEL BOAT WORKS & TOWN BLOCK   2.0.2\n\nExtract all files and open START.html. Open Scenes/Block-A.blend for the complete scene.\nThe editable Blender scenes were saved in 5.0.1. GLBs use glTF 2.0 and Y-up.\nOriginal contains the earlier storefront release and its own guide.\n\n'+'\n'.join(str(f.relative_to(B)) for f in files)+'\n')
stat=collections.Counter(f.suffix for f in files)
assert stat['.blend']==16 and stat['.glb']==49 and stat['.py']==1 and stat['.html']==2
assert set(stat)=={'.py','.blend','.glb','.html','.txt','.csv','.jpg'}
hstats={}
for f in files+list(L.glob('*.md')):
    validate_text(f.name,f)
    if f.suffix in {'.html','.py','.txt','.csv','.md'}:validate_text(f.read_text(),f)
    if f.suffix=='.html':
        doc=Scan()
        doc.feed(f.read_text())
        assert doc.lang==['en']
        for path in doc.refs:
            target=urlsplit(path)
            assert not target.scheme and not target.netloc and not path.startswith('/')
            if target.path:assert (f.parent/unquote(target.path)).resolve() in files,path
            elif target.fragment:assert target.fragment in doc.ids,path
        for im in doc.pics:
            with Image.open(f.parent/im) as pic:pic.verify()
        hstats[str(f.relative_to(B))]=dict(images=len(doc.pics),links_and_images=len(doc.refs),lang=doc.lang[0])
print('BUYER READY',len(files),stat,hstats,flush=True)
if '--draft' in sys.argv:sys.exit()

# Only the final views, plus sheets based on those same views, go into the gallery.
adj=read('adjacent')
assert adj['ground_cells']==420 and adj['duplicates']==0
pics={}
for d in (D/'views',D/'gallery'):
    for f in d.iterdir():
        if f.is_file() and re.match(r'^(\d\d-|Cover-|Ridge-detail)',f.name) and f.suffix in ('.png','.jpg'):
            with Image.open(f) as im:
                w,h=im.size
                assert w>=1050 and h>=630
                if f.name.startswith(('Cover-itch','Cover-shop')):assert (w,h)==(1260,1000)
                im.verify()
            copy(f,M/f.name)
            validate_text(f.name,f)
            pics[f.name]=[w,h]
assert {int(n[:2]) for n in pics if n[:2].isnumeric()}==set(range(1,58))-{38,41,42,44}
assert {f.name for f in visible(M)}==set(pics)
assert len(pics)==58
for j in ('exports','reimport','geometry-report','house-report','window-report','adjacent'):
    copy(D/(j+'.json'),V/(j+'.json'))
copy(M/'Ridge-detail.png',V/'Flashing-close.png')
for f in ('Glass-proof.jpg','Window-before-after.jpg'):
    if (D/'gallery'/f).exists():copy(D/'gallery'/f,V/f)
save(V/'Gallery.json',json.dumps(dict(sorted(pics.items())),indent=2))
# Additional authoring code belongs outside the download. The legacy source remains in its project.
for f in list(P.glob('*'))+[P.parent/'quayside.py',P.parent/'dev/studio.py',P.parent/'dev/parts.py',P.parent/'dev/edges.py']:
    if f.is_file() and f.suffix in ('.py','.md','.cjs','.html'):
        copy(f,V/'Source'/f.relative_to(P.parent))
hashes={str(f.relative_to(out)): digest(f) for f in files}
tmp=D/(zipname+'.tmp')
with ZipFile(tmp,'w',compression=ZIP_DEFLATED,compresslevel=5,allowZip64=True) as z:
    for f in files:
        z.write(f,str(f.relative_to(out)),compress_type=ZIP_STORED if f.suffix in ('.blend','.jpg') else ZIP_DEFLATED)
with ZipFile(tmp) as z:
    assert set(z.namelist())==set(hashes) and len(z.namelist())==len(files)
    # Reading to EOF checks the CRC as well as the extracted content hash.
    for name,h in hashes.items():assert sha(z.read(name))==h
archive=out/zipname
shutil.copyfile(tmp,archive)
assert digest(archive)==digest(tmp)
tmp.unlink()
sumfile=lambda items:''.join(f'{v}  {k}\n' for k,v in sorted(items.items()))
save(V/'SHA256SUMS.txt',sumfile({zipname:digest(archive),**hashes}))
save(V/'Listing-SHA256SUMS.txt',sumfile({str(p.relative_to(out)):digest(p) for p in visible(L)}))
summary=dict(release='2.0.2',download=zipname,archive_size=archive.stat().st_size,archive_sha256=digest(archive),
         uncompressed_size=sum(f.stat().st_size for f in files),files=len(files),crc_and_content_hashes_matched=len(files),
         file_types=stat,guide_check=hstats,images_outside_archive=len(pics),legacy_archive_input_sha256=digest(src),
         blender='5.0.1',blender_sources_reopened=11,glb_reimported=27,carried_forward_files=38,
         unique_modules=len(exp)-3,distinct_buildings=len(houses),levels_across_distinct_buildings=12,
         all_new_window_studies_match=True,adjacent=adj)
save(V/'Release.json',json.dumps(summary,indent=2))
save(V/'README.md',f"""# Quayside 2.0.2 · Build review

**Download** — {zipname} · {summary['archive_size']:,} bytes. All {len(files)} ZIP entries matched the extracted directory by SHA-256. Run shasum -a 256 -c Verification/SHA256SUMS.txt from the release folder. Listing media and production tools are separate.

## Geometry

- Block A and B each cover 45 × 45 m with 12 complete house placements, 246 parent assemblies and {geo['Block-A']['triangles']:,} displayed triangles. Each uses the same set of eight types. All twelve lots change assignments. Both scenes have 225 of 225 grid cells surfaced once and 104 road cells in one connected component. The 12 building lots occupy 48 distinct cells. All four junctions connect.
- In each layout the check sampled 8,400 seam points, 13,640 pavement points on a one-metre strip, 13,500 road points, 7,424 points along four 2.25 m entrance strips and 1,812 around the fountain. No sampled obstruction or missing surface. Pairwise mesh tests found no intersections between different above-ground assemblies. Surface tiles, planted foundations and contacts within a single assembly are excluded from this pairwise test. This is sampled geometry evidence, without a game-engine walk test.
- Physical extension test imported one separate crossroads and four separate road GLBs, turned two and extended the junction 6 m north and east. All 960 joint probes found road. The adjacent exercise placed Block B 39 m east of A and shared 13 road parts. The resulting 24 houses span 420 unique ground cells. See 37-Shared-street.png. The joined exercise is illustrated, with the two source blocks supplied separately.
- Reopened eight house files individually, checked ground pivots, moved and turned each complete hierarchy and tested {sum(hh[h]['roof_and_base_pairs'] for h in houses):,} paired roof and foundation locations. Sampled all four elevations of every building. The Boat Works front is intentionally open at the angled door. See house-report.json. The tests do not certify watertight or printable geometry.
- Ground rooms in all eight types. Four designs have separate upstairs meshes and stair openings. The Boat Works has a dedicated workroom. Window tests sampled the other seven furnished buildings in Blender and again after GLB import. The three Blue Rowhouse balcony openings were also tested in the direction of the published camera. The first opaque surface behind the glass belonged to the upper room on {ray_string} sample rays respectively in both formats. These are per-window line-of-sight samples. See window-report.json. Small decorative transoms and roof lanterns may have opaque linings.

## Files

All eleven new Blender scenes were reopened from disk. They have no linked libraries or external image dependencies. Reimported all 27 new GLBs into Blender 5.0.1 and compared triangle counts, mesh nodes, bounds to 0.1 mm and parent transforms. Glass uses a thin transparent and reflective surface in Blender, and alpha-blended materials in the exports. No separate engine, other Blender version or platform uploader was exercised for the new scenes. Portable materials look different under other lighting. The 38 original release files are carried forward byte-for-byte under Original. The original ZIP hash appears in Release.json.

Buyer text, manifest, source add-on, guide links and images were checked offline. Production files are under Source. Earlier previews under First-pass and Window-study are internal design history and never enter the gallery or buyer ZIP. The direct-sale copy in Launch uses the separate art licence added by block/launch.py. No upload or publication was performed.
""")
print('VERIFIED',json.dumps(summary,indent=2),flush=True)

