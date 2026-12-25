"""Bellwater Grove, edition 014. The order is an asset contract."""
from pathlib import Path
import os, json
S=Path(__file__).resolve().parent
H=Path(os.environ.get('H',S/'release'))
W=Path(os.environ.get('W',S/'build'))
K=H/'Grove'
I=H/'Integration'
R=H/'Verification'
M=H/'Listing'/'Media'
NAMES="""Yoshino Cherry|Double Cherry|White Plum|Red Plum|Magnolia|Peach Blossom|Crabapple|Apricot Blossom|Crape Myrtle|Jacaranda
Fragrant Pear|Kumquat|Red Apple|Green Apple|Lemon|Loquat|Plum|Autumn Persimmon|Rowan|Pomegranate
Bodhi|English Oak|Zelkova|Elm|Plane|Chestnut|Hackberry|Linden|Camphor|Ash
Golden Birch|Sugar Maple|Japanese Maple|Ginkgo|Smoke Tree|Beech|Chinese Tallow|Sweetgum|Golden Elm|Copper Plum
Silver Birch|White Poplar|Balsam Poplar|Columnar Juniper|Italian Cypress|Lombardy Poplar|European Aspen|Pencil Cypress|Alder|Paper Birch
Spruce|Blue Spruce|Fir|Cedar|Hemlock|Redwood|Larch|Dawn Redwood|Japanese Cedar|Douglas Fir
Weeping Willow|Golden Willow|Corkscrew Willow|Weeping Cherry|Weeping Plum|Silver Willow|Weeping Birch|Weeping Pagoda|Weeping Elm|Weeping Beech
Shore Pine|Red Pine|Black Pine|Stone Pine|Buddhist Pine|Dwarf Pine|Huangshan Pine|Juniper|Chinese Pine|Masson Pine
Coconut Palm|Chinese Fan Palm|Date Palm|Windmill Palm|Areca Palm|Queen Palm|Blue Fan Palm|Parlour Palm|Royal Palm|Sugar Palm
Silk Tree|Golden Wattle|Royal Poinciana|Silk Cotton|Golden Trumpet|African Tulip|Hong Kong Orchid|Frangipani|Black Locust|Banyan""".replace('\n','|').split('|')
FAMILIES=['Blossoms','Orchard','Broadleaf','Autumn','Upright','Conifers','Weeping','Sculpted pines','Palms','Umbrella']
ATLAS=json.loads((S/'data'/'atlas.json').read_text())
assert len(ATLAS)==len(NAMES)==len(set(NAMES))==100
def spec(k):
 return dict(ATLAS[k-1],id=k,title=NAMES[k-1],family=FAMILIES[(k-1)//10])
def code(k):return '%03d'%k
def title(k):return code(k)+' '+NAMES[k-1]
def kinds(k):return ('Far','Mid','Near')[k]
def destination(k,t=2):return K/'GLB'/kinds(t)/(code(k)+'.glb')
def track(k):return W/'records'/(code(k)+'.json')
def write(p,x):
 p.parent.mkdir(parents=True,exist_ok=True)
 p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def which(args):
 import sys
 if '--' in args: args=args[args.index('--')+1:]
 if not args or args==['all']:return list(range(1,101))
 return [v for a in args for v in (range(int(a.split('-')[0]),int(a.split('-')[1])+1) if '-' in a else [int(a)])]
