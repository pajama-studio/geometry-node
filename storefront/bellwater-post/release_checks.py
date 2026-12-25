"""Validate the local studio folder, originals, offline links and the reopened delivery."""
from assemble import *
from game_zip import check_archive,DEST
from html.parser import HTMLParser
from urllib.parse import unquote,urlparse
from collections import Counter
from datetime import datetime,timezone
from zoneinfo import ZoneInfo
import unicodedata
class ResourceLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs=[]
    def handle_starttag(self,tag,attrs):
        for k,v in attrs:
            if k in ['href','src']and v and not v.startswith('#'):
                self.refs.append(v)
def links(writing=False):
    html=(POST/'Album.html').read_text()
    page=ResourceLinks()
    page.feed(html)
    md=(POST/'SOURCES.md').read_text()
    refs=page.refs+re.findall(r'\]\(([^)]+)\)',md)
    for s in refs:
        url=urlparse(s)
        assert not url.scheme and not url.netloc,s
        f=(POST/unquote(url.path)).resolve()
        if writing and f==POST/'Verification'/'CHECKS.md':continue
        assert f.exists() and f.is_relative_to(ART),s
    assert 'COMPOSITION STUDY'not in html and '__CATALOGUE__'not in html
    embedded=json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>',html).group(1))
    assert embedded['index']==compact(POST/'index.json')==order()
    assert embedded['series']==[list(s)for s in SERIES]
    assert (POST/'References'/'Pajama.css').read_text().startswith((P.parent/'pajama-ui/pajama.css').read_text())
    assert (POST/'References'/'FONT-LICENCES.txt').read_text().count('SIL OPEN FONT LICENSE')>=2
    return len(refs)
def check_final_island():
    from itertools import product
    from math import hypot
    d=allshots[100]
    assert d['k']==atlas and d['frame']==2 and not d.get('lens') and not d.get('shift')
    a,b,c=d['eye'];x,y,z=d['at'];r=hypot(a,b);q=hypot(r,c)
    horiz=[];vert=[]
    assert set(gallery)==set(range(1,101))
    for n,t,angle,lo,hi in gallery.values():
        for X,Y,Z in product(*zip(lo,hi)):
            u=(-(X-x)*b+(Y-y)*a)/r
            v=(-(X-x)*a*c/r-(Y-y)*b*c/r+(Z-z)*r)/q
            horiz.append(.5+u/d['width']);vert.append(.5-v/d['width']*9/8)
    assert min(horiz)>0 and max(horiz)<1 and min(vert)>0 and max(vert)<1
    return min(min(horiz),1-max(horiz)),min(min(vert),1-max(vert))
def fullcheck():
    studio=compact(POST/'sources.json')
    sealed=compact(POST/'Verification/Art-check.json')
    embedded=compact(BW/'browser-check.json')
    support=compact(BW/'placement.json')
    check_archive(DEST,BW/'game-test')
    nlinks=links(writing=True)
    models=compact(POST/'References'/'Market-Day-objects.json')
    assert len(models)==256
    for r in models:
        assert digest(ART/r['glb'])==r['glbSha256']and (ART/r['preview']).is_file()
    assert not embedded['errors']and embedded['externalRequests']==0 and embedded['decoded']==200
    files=input_digests()
    assert files==compact(BW/'origin-sha256.json')
    for key,value in files.items():
        assert studio['scenes'][key]['sha256']==value==digest(ART/studio['scenes'][key]['file'])
    assert len(studio['stamps'])==len(sealed['images'])==100
    for i,v in enumerate(studio['stamps'],1):
        assert v['id']==i and v['series']==1+(i-1)//10
        assert (ART/v['sourcePath']).is_file()
        assert v['gameSha256']==digest(POST/v['gameFile'])==sealed['images'][i-1]['sha256']
        assert v['cleanSha256']==digest(POST/v['cleanFile'])
        assert all(v[q]==order()[i-1][q]for q in ('id','title','titleEn','series'))
        assert all(m['source']in files for m in v['modules'])
        assert match(i)[0]['sha256']==v['cleanSha256']
    assert sealed['decoded']==100 and sealed['pairs']==4950
    assert sealed['series']==[10]*10 and all(sealed['checks'].values())
    assert not any(z['intersections']for q in support for z in q['modules'])
    assert {q['id']for q in support}=={q['id']for q in studio['stamps']if q['modules']}
    assert sum(len(t['modules']) for t in support)==sum(len(t['modules'])for t in studio['stamps'])
    qa=POST/'Verification';qa.mkdir(exist_ok=True)
    store(qa/'Offline-check.json',embedded);store(qa/'Placement-check.json',support)
    xMargin,yMargin=check_final_island()
    assert all(int(q['sampleCount'])==int(q['pavingRays']) for s in support for q in s['modules'])
    assert all(q['maxWithin']<q['minBetween']for q in sealed['serials'])
    count=sum(len(q['modules'])for q in support)
    nRays=sum(item['pavingRays'] for q in support for item in q['modules'])
    mm=max(item['nearestClearanceMm']for q in support for item in q['modules'])
    mins=sum(match(i)[0]['seconds']for i in range(1,101))/60.
    main=DEST.name
    h=digest(DEST)
    frames=sum((POST/v['cleanFile']).stat().st_size for v in studio['stamps'])
    now=datetime.now(tz=ZoneInfo('America/Toronto')).strftime('%Y-%m-%d %H:%M %Z')
    report=f"""# Bellwater Post · Art checks

Verified locally on {now}. This is a flattened game image collection. No models, source projects, customer files, store records, references or review pages are in the game ZIP.

## Handoff

- [Download the game files](../Delivery/{main}) or use the numbered files and [index](../index.json) at the top of the delivery.
- ZIP contents are exactly 001.webp through 100.webp and index.json. The archive expands into the target folder without a second directory. All 101 CRC checks and byte comparisons passed after extraction.
- ZIP size is {DEST.stat().st_size:,} bytes. SHA-256 is §{h}§.
- [Album](../Album.html) can be opened from the full local folder without a server. [Overview](../overview.jpg) is a single contact sheet. [64 px proof](64px.png) shows the decoded sprites on light and dark surfaces at 1∶1 when viewed at original size.
- [Clean frames](../Masters/) contain 100 RGB PNGs at 684 × 608, {frames:,} bytes total. These include the original scene backgrounds and any lettering on physical props. No stamp border, title or number has been applied.
- [Local sources](../SOURCES.md), [shot metadata](../sources.json) and [crosswalk](../References/Scene-crosswalk.csv) record naming and source references. Raw models are kept in the studio library and are not copied into the delivery.

## Tested

1. The 100 IDs are consecutive, with 10 ordered groups of 10. Chinese and English titles are separately unique. There are no extra properties on the four-field game entries. The file name uses the ID padded to three digits.
2. The 100 camera frames were rendered from {len(files)} studio Blender scenes in Cycles on CPU. All launch paths were reopened as local inputs. Hashes at final audit match the recorded input snapshot. Final frames account for {mins:.1f} minutes of sequential render time including file opens, excluding proof and superseded frames.
3. [Sprite checks](Art-check.json) read all 100 deliveries from the extracted archive. All are 512 × 512 with alpha. The shared die cuts give 20 paper teeth per side separated by 19 half-holes, with quarter cuts at the corners. Every mask has {sealed['cut']['transparentPixels']:,} clear pixels, {sealed['cut']['opaquePixels']:,} opaque pixels and {sealed['cut']['edgePixels']:,} antialiased pixels. Every mask is identical after a 90° turn. The outer six-pixel perimeter is fully transparent. Thresholded numerals were compared by position and letterform across all ten ink colours. Every digit was closer to its own reference glyph than to other digits in that position.
4. The image area of each stamp was compared to its corresponding clean frame on a 36 × 32 RGB grid after excluding the print rules. Mean absolute error was {sealed['meanError']} on a 0–255 scale. Maximum mean error per pair was {sealed['maxError']}. All 4,950 cross-stamp comparisons passed the near-duplicate screen. Closest images were {sealed['similar'][0]['ids'][0]:03d} and {sealed['similar'][0]['ids'][1]:03d}. Deliberately flattened, blank and mismatched inputs failed the audit as expected.
5. On stamp 100 the projected bounds of all 100 lighthouse sites fit inside the picture. Minimum horizontal margin was {100*xMargin:.1f}%, minimum vertical margin {100*yMargin:.1f}%. These are framing checks, not a claim that each tower is unobstructed or readable at thumbnail size.
6. [Set dressing](Placement-check.json) checks are specific to {count} newly placed modules in {len(support)} scenes. {nRays} vertical ray hits on the stone surface were recorded across sampled contact vertices. The maximum of the nearest per-object vertical clearances was {mm:.3f} mm. Both shoes of the added ice-cream customer were sampled separately. No intersecting surface triangles were detected between those additions and visible above-ground props. Existing production scenes were reviewed as images, without a new exhaustive topology audit.
7. [Offline browser checks](Offline-check.json) in {embedded['engine']} passed. The browser independently decoded 100 WebPs and 100 master PNGs. Search by English, Chinese and number, all ten filters, forward and backward wrap, the backing switch, scene switch and direct fragment link worked. {len(embedded['sizes'])} viewport widths from 320 to 1580 px were exercised. No outside network requests. {nlinks} static links from the album and local source notes, plus 256 model references and 256 preview paths, were checked.
8. At 64 px the artwork and series colour are the intended cues. Display the number and translated title from the index as interface text for small thumbnails. Do not depend on the miniature footer being legible at that size. A 512 px RGBA texture requires 1 MiB uncompressed at full resolution. Loading all 100 at once would use 100 MiB before mipmaps, graphics driver overhead or duplicate buffers.

## Boundaries

The checks cover the artwork, studio viewer and extracted game payload. No game repository, live client, server, seller listing or existing retail asset was edited. No engine-specific import or device performance test was run. The public-facing game only needs the game ZIP. Asset paths in the studio notes resolve against the local shared output tree.
"""
    (qa/'CHECKS.md').write_text(report.replace('§',chr(96)))
    for f in [*POST.rglob('*.json'),*POST.rglob('*.csv'),*POST.rglob('*.md'),*POST.rglob('*.html')]:
        data=f.read_text('utf8')
        assert '/Users/' not in data and 'file:///'not in data and 'https://drive.' not in data and '@gmail.'not in data,f
    assert links()==nlinks
    reportlinks=re.findall(r'\]\(([^)]+)\)',report)
    for s in reportlinks:assert (qa/s).resolve().exists(),s
    assert not list(POST.rglob('*.pending'))
    record=POST/'SHA256SUMS.txt'
    parts=sorted(f for f in POST.rglob('*') if f.is_file()and f!=record and not f.name.startswith('.'))
    record.write_text(''.join(digest(f)+'  '+f.relative_to(POST).as_posix()+'\n'for f in parts))
    for line in record.read_text().splitlines():
        d,where=line.split('  ',1);assert d==digest(POST/where)
    print('Manifest verified',len(parts),'files',sum(f.stat().st_size for f in parts),'bytes. ZIP',DEST.stat().st_size,h)
if __name__=='__main__':fullcheck()
