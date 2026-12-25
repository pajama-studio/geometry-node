"""Provenance map. All locations are relative to the studio output library."""
from pathlib import Path
import os,sys,json,hashlib
from functools import lru_cache
P=Path(__file__).resolve().parent
ART=Path(os.environ['BASE'])
BW=Path(os.environ['BW'])
POST=Path(os.environ['POST'])
QA='Quality-2026-12-15/Final/'
roots={
 'Q':QA+'QB/Quayside-Block','M':QA+'MD/Market-Day','L':QA+'LL/Lakeside-Life','X':QA+'MX/Market-Day','B':QA+'Bonus/Quayside',
 'W':'006-Cycle-Works/Wheelhouse','F':'007-Bellwater/Bellwater','J':'011-Juniper-Line/Juniper-Line',
 'C':'012-Shop-Cats-Stories/Source/Scenes','D':'012-Shop-Cats/Shop-Cats/Scenes','H':'Lighthouse-100/Beacon-Atlas/Blender',
 'T':'Town-at-Work-100/Town-at-Work','O':'Town-at-Work-Encore/One-More-Turn'
}
def file(k):
    section,key=k.split(':',1)
    folder=ART/roots[section]
    if section in ('M','W','F','J','X'):folder=folder/'Scenes'
    if section=='L':
        if key in ['Harbour-Walk','Weekend-by-Rail','Lakeside-Town']:folder=folder/'Town'
        elif key=='Catalogue':folder=folder/'Library'
        else:folder=next((folder/'Sets').glob('??-'+key))
    f=folder/(key+'.blend')
    if not f.is_file():raise FileNotFoundError(f)
    return f
def rel(f):return f.relative_to(ART).as_posix()
def store(f,o):
    f.parent.mkdir(parents=True,exist_ok=True)
    f.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def number(i):return f'{int(i):03}'
def metadata(k):return BW/'inspect'/(k.replace(':','-').replace('/','--')+'.json')
def load(k):return json.loads(metadata(k).read_text())
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def opts():return sys.argv[sys.argv.index('--')+1:]
default="""Q:Original/Scenes/Quayside Q:Houses/01-Model-Boat-Works Q:Scenes/Block-A M:First-Sale M:Hall-Square M:Open-Street X:Ferry-Landing X:Canal-Market X:Honey-Kiosk X:Honey-Gardens X:Kiln-Yard B:Ferry-Stop/Ferry-Stop L:Palm-House L:The-Green L:Lakeside-Inn L:Clockwater-Station L:Parcel-Post L:Ink-and-Paper L:Mill-and-Oven L:Silverlight-Studio L:Needle-and-Thread L:Harbour-Walk W:Open-Bay W:First-Ring W:Test-Loop W:Hire-Row F:First-Out F:Last-Turn F:Roll-Call F:Through-Shift J:Morning-Milk J:Evening-Post J:Last-Bell H:Beacon-Hill T:Duck-Crossing O:One-More-Turn D:Double-Take D:If-It-Fits D:Side-A D:Special-Delivery D:Make-Biscuits C:Breakfast C:Sunbeam C:Window C:Parcel C:Play C:Reading C:Laundry""".split()

