"""The working day in ten districts. Each row is a specific pose, outfit and piece of equipment."""
from dataclasses import dataclass
from pathlib import Path
import re,math
groups=['Health & care','Food & drink','Growing & gardens','Building & repairs','Arts & performance',
        'Learning & culture','Public services','The waterfront','Shops & studios','Science & technology']
fits={'A':'One palm','B':'Both palms','C':'Upright grip','D':'Carry handle'}
# Garment, lining and trim, trousers, shoe leather. Colours are swatch names in core.py.
dyes={
 'fern':('Laurel','Euca','Tusk','WalnutShade','Leather'),
 'ink':('Inkwood','Lake','Honey','BottleBlue','WalnutShade'),
 'denim':('DenimWash','Tusk','Cherrywood','Inkwood','WalnutShade'),
 'clay':('Terra','Tusk','Cayenne','Storm','Leather'),
 'sand':('Tweed','Ivory','Walnut','Lapis','WalnutShade'),
 'oat':('Oatmilk','Teak','Cypress','BottleBlue','Walnut'),
 'ochre':('Turmeric','Tusk','Maroon','Inkwood','Leather'),
 'pool':('Lido','Ivory','Pond','Storm','WalnutShade'),
 'shell':('BrickBlush','Oatmilk','BerryInk','Fig','Walnut'),
 'rose':('Madras','BlushWall','Maroon','WalnutShade','Inkwood'),
 'sea':('Cypress','Tusk','Brass','Storm','Leather'),
 'milk':('Ivory','Glaze','Lido','Inkwood','Tusk'),
 'gold':('Butterscotch','Laurel','Tusk','BottleBlue','Leather'),
 'mint':('Agave','Oatmilk','Canal','Cypress','Tusk'),
 'wine':('Fig','Honey','Tusk','BottleBlue','WalnutShade'),
 'navy':('ShadowBlue','Tusk','Gold','Storm','WalnutShade'),
 'lilac':('Crocus','Twill','Fig','BlueInk','Maroon'),
 'potter':('ApronClay','Cameo','Ivory','Inkwood','Leather'),
 'fog':('Dove','DeepGrey','Maroon','Storm','Inkwood'),
 'moss':('Fennel','RyeWall','Laurel','WalnutShade','Walnut'),
 'red':('Maroon','Honeysuckle','Ivory','Inkwood','WalnutShade'),
 'shore':('BlueInk','Mist','Ivory','DenimWash','WalnutShade'),
 'sun':('Raincoat','MarineBlue','Gold','DeepGrey','Inkwood'),
 'sage':('SofaSage','PaleWillow','Ivory','DarkLinen','Walnut')
}
# Name | role | object | socket, hand and off-hand gesture | coat | swatches | hair or hat | hair pigment, tone and expression | gaze
spec="""
Iona|Counselor|Listening journal|ARo|cardigan|fern|bun|Chestnut 5 glasses|-14
Gus|Family Doctor|Medical case|DLg|lab|milk|waves|BlackHair 2 beard|12
Tess|Nurse|Bandage tray|BBx|scrubs|mint|tied|BrownHair 4 smile|-7
Ravi|Dentist|Dental mirror|CRd|lab|fog|quiff|BlackHair 6 glasses|18
Dara|Optician|Trial lens set|ALw|waistcoat|wine|bob|Cinnamon 4 freckles|-8
Asha|Paramedic|Response bag|DRo|rescue|pool|crop|BlackHair 3 smile|-19
Kai|Physiotherapist|Rolled exercise mat|BBx|track|shore|band|Plait 5 smile|9
Moira|Midwife|Folded swaddle|ALg|smock|lilac|braid|SilverHair 1 glasses|15
Nico|Pharmacist|Mortar and pestle|ARd|lab|milk|part|BrownHair 8 moustache|-12
Zuri|Veterinarian|Pet carrier|DLo|scrubs|pool|puffs|BlackHair 7 freckles|-4

Pia|Baker|Three breakfast loaves|BBx|apron|oat|kerchief|Chestnut 4 freckles|-13
Ren|Barista|Cappuccino|ARg|bib|potter|bun|BlackHair 1 glasses|11
Luc|Chef|Wooden spoon|CLo|chef|oat|toque|BrownHair 2 moustache|-22
Faye|Pastry Chef|Cherry layer cake|ALd|chef|shell|toque|BrownHair 6 smile|15
Bo|Grocer|Market basket|DRw|apron|fern|cap|BlackHair 8 smile|-9
Elsa|Cheesemaker|Wedge and wheel|BBx|smock|mint|kerchief|SilverHair 4 glasses|8
Eli|Waiter|Cloche|ARo|waistcoat|navy|part|BrownHair 3 smile|21
Noor|Tea Merchant|Tea caddy|ALo|tunic|rose|wrap|BlackHair 6 smile|-18
Otis|Beekeeper|Honey pail|DLd|utility|sand|straw|SilverHair 1 beard|10
Willa|Chocolatier|Bonbon selection|BBx|chef|wine|bob|Cinnamon 8 freckles|-11

Poppy|Florist|Tulip bunch|CLg|apron|fern|side|Chestnut 4 smile|14
Anil|Gardener|Transplanting trowel|CRo|overalls|moss|straw|BlackHair 6 moustache|-15
June|Orchard Grower|Apple crate|BBx|bib|clay|cap|SilverHair 8 freckles|12
Evan|Botanist|Fern specimen|ALo|jacket|sage|waves|Plait 2 glasses|-11
Sol|Dairy Farmer|Milk churn|DRg|overalls|denim|flat|BrownHair 4 smile|14
Hana|Seed Seller|Seed packets|ARw|smock|gold|braid|BlackHair 5 smile|-16
Will|Groundskeeper|Leaf rake|CRd|utility|fern|beanie|BrownHair 1 beard|9
Rosa|Nursery Worker|Seedling tray|BBx|apron|rose|kerchief|Plait 7 glasses|13
Ellis|Park Ranger|Field binoculars|ALd|ranger|moss|ranger|BlackHair 2 smile|-12
Mai|Mushroom Grower|Woven mushroom trug|DLo|tunic|potter|bun|BlackHair 4 freckles|15

Mika|Carpenter|Joiner's plane|ALg|bib|denim|pencil|BrownHair 5 glasses|11
Lars|Bricklayer|Brick hod|BBx|overalls|potter|hardhat|BlackHair 3 smile|-17
Ria|Electrician|Voltage tester|CRg|utility|gold|hardhat|Chestnut 1 freckles|14
Benji|Plumber|Pipe wrench|CLd|overalls|shore|cap|BlackHair 2 beard|-9
Frida|House Painter|Paint kettle|DRo|bib|oat|scarf|Blonde 4 smile|-14
Hugo|Glazier|Suction lifter|DLo|utility|sea|flat|SilverHair 8 moustache|15
Toni|Bicycle Mechanic|Spoke wheel|BBx|overalls|ink|puffs|BlackHair 7 freckles|5
Jamie|Surveyor|Range pole|CRw|rescue|sun|hardhat|BlackHair 8 glasses|-17
Cora|Locksmith|Key rack|ARd|waistcoat|ochre|bob|Chestnut 6 smile|16
Dev|Road Worker|Hazard lamp|DLg|rescue|gold|hardhat|BrownHair 1 moustache|-14

Leon|Portrait Painter|Long paintbrush|CRo|smock|pool|beret|BlackHair 2 beard|-11
Vita|Violinist|Violin case|DLw|jacket|wine|tied|BrownHair 4 smile|13
Milo|Photographer|Twin lens camera|ARd|jacket|sand|cap|BlackHair 6 glasses|8
Etta|Ceramic Artist|Carved stoneware|ALg|bib|potter|bun|SilverHair 3 smile|-19
Ana|Dancer|Ballet slippers|BBx|track|lilac|bun|Plait 8 freckles|11
Lou|Theater Director|Prompt book|ARo|tunic|ink|waves|BlackHair 7 glasses|-15
Vik|Stage Technician|Work light|DRd|utility|fog|headset|Chestnut 4 beard|16
Mira|Puppeteer|Rabbit puppet|CLo|cardigan|clay|puffs|BlackHair 6 smile|15
Alf|Orchestra Conductor|Ivory baton|CRg|jacket|navy|part|SilverHair 4 glasses|-16
Bess|Singer|Stage microphone|CLd|jacket|red|side|Cinnamon 5 smile|10

Leila|Librarian|Returns stack|BBx|cardigan|wine|wrap|BrownHair 6 glasses|-12
Owen|Schoolteacher|Lesson slate|ALo|jacket|fern|quiff|Blonde 4 freckles|16
Nia|Archivist|Index drawer|BBx|waistcoat|sand|bob|BlackHair 7 smile|12
Jacob|Museum Guide|Tour pennant|CRo|uniform|sea|part|Chestnut 1 glasses|-15
Paz|Geography Teacher|Table globe|ARg|cardigan|shore|braid|BlackHair 8 smile|11
Esmé|Conservator|Dusting brush|CLd|lab|oat|tied|SilverHair 5 glasses|-18
Suri|Music Teacher|Handbell|CRw|tunic|ochre|waves|Plait 2 smile|-12
Remy|Bookbinder|Clothbound folio|ARd|bib|rose|pencil|BrownHair 4 moustache|17
Mabel|Preschool Teacher|ABC blocks|BBx|smock|shell|puffs|BrownHair 6 freckles|8
Tao|Interpreter|Translation receiver|ALw|jacket|fog|crop|BlackHair 1 glasses|-13

Jasper|Postal Worker|Letter bundle|ARw|uniform|shore|visor|BrownHair 4 freckles|-8
Ada|Tram Driver|Ticket punch|CLg|uniform|navy|visor|BlackHair 7 smile|17
Nell|Crossing Guard|Crossing paddle|CRw|rescue|gold|cap|SilverHair 8 glasses|-11
Clem|Street Sweeper|Straw broom|CLd|utility|mint|beanie|BlackHair 3 moustache|14
Una|Waste Collector|Recycling caddy|DRo|rescue|fern|cap|Chestnut 1 smile|-9
Sam|Firefighter|Hose coil|BBx|rescue|red|helmet|BlackHair 6 smile|10
Dion|Bus Driver|Fare box|ALg|uniform|ink|visor|BrownHair 8 beard|-16
Lula|Delivery Courier|Parcel pair|BBx|track|sun|helmetbike|BlackHair 2 freckles|13
Omar|Town Clerk|Official stamp|CRo|waistcoat|navy|quiff|Plait 6 glasses|-19
Hazel|Hotel Concierge|Desk bell|ALd|uniform|red|pillbox|BlackHair 5 smile|10

Reed|Boatwright|Clinker hull|BBx|bib|sea|beanie|Chestnut 4 beard|9
Pearl|Ferry Captain|Signal flag|CLo|peacoat|navy|visor|SilverHair 7 glasses|-16
Bea|Deckhand|Rope coil|ARd|sailor|shore|beanie|BrownHair 8 freckles|11
Yuri|Fish Seller|Silver catch|BBx|apron|pool|scarf|BlackHair 2 smile|-15
Pip|Lighthouse Keeper|Storm lantern|DLg|peacoat|sun|souvenir|BrownHair 1 moustache|13
Eden|Harbor Pilot|Chart tube|CRd|peacoat|sea|visor|BlackHair 6 smile|-10
Zane|Sailmaker|Waxed thread spool|ALo|smock|sand|pencil|BlackHair 4 glasses|15
Ruth|Lake Ecologist|Water test kit|DRo|ranger|sage|ranger|BrownHair 3 smile|-12
Jo|Rowing Coach|Rowing paddle|CLw|track|clay|cap|BlackHair 5 freckles|16
Drew|Dock Attendant|Mooring buoy|ARg|rescue|sun|beanie|SilverHair 8 beard|-5

Mina|Tailor|Dress form|ALg|waistcoat|fern|tied|BlackHair 4 glasses|14
Sal|Cobbler|Last and shoe|ARd|apron|potter|flat|SilverHair 2 moustache|-9
Kit|Clockmaker|Mantel clock|BBx|waistcoat|ink|part|BrownHair 6 glasses|12
Amal|Jeweler|Ring box|ALo|jacket|wine|wrap|BlackHair 3 smile|-14
Robin|Barber|Striped barber pole|CRg|waistcoat|rose|quiff|BrownHair 8 moustache|16
Mae|Weaver|Hand loom|BBx|tunic|mint|braid|Cinnamon 4 freckles|-13
Emil|Toymaker|Wind-up train|ARw|bib|ochre|pencil|Chestnut 5 smile|15
Sunny|Candle Maker|Dipped tapers|CLo|smock|lilac|kerchief|BlackHair 7 glasses|-12
Ivy|Leatherworker|Satchel|DRd|bib|clay|bob|BrownHair 4 freckles|18
Rory|Hat Maker|Ribboned boater|ALg|apron|pool|beret|Plait 6 smile|-11

Ellie|Astronomer|Brass telescope|ARo|cardigan|ink|side|Cinnamon 4 freckles|11
Finn|Weather Observer|Cup anemometer|CLg|ranger|sun|beanie|BrownHair 6 glasses|-16
Tali|Architect|Scale house|BBx|jacket|oat|tied|BlackHair 5 smile|10
Noah|Geologist|Rock hammer|CRd|ranger|potter|ranger|BlackHair 1 beard|15
Maya|Lab Technician|Sample rack|ALo|lab|milk|bun|Plait 7 glasses|-14
Ari|Sound Engineer|Field recorder|DRg|utility|ink|headset|Chestnut 4 smile|18
Lina|Robotics Engineer|Tabletop rover|BBx|overalls|sea|puffs|BlackHair 6 freckles|-11
Ash|Programmer|Laptop computer|ALd|track|denim|waves|BrownHair 2 glasses|15
Indy|Cartographer|Contour model|BBx|smock|sage|band|Blonde 4 smile|-13
Leo|Radio Host|Broadcast microphone|CRo|cardigan|red|headset|BlackHair 3 moustache|7
"""
@dataclass
class Entry:
    id:int
    name:str
    role:str
    tool:str
    fit:str
    hand:int
    action:str
    outfit:str
    palette:str
    hair:str
    colour:str
    tone:int
    expression:str
    look:int
    @property
    def group(self):return groups[self.id//10]
    @property
    def code(self):return '%03d-'%(self.id+1)+re.sub('( |[^a-zA-Z0-9])+','-',self.role)
    @property
    def height(self):return [1.008,.969,1.044,.988,1.016,.931,1.072,.965,1.031,1.0,1.109,.986,1.015][(self.id*7+1)%13]
entries=[]
for line in spec.strip().splitlines():
    if not line.strip():continue
    name,role,tool,suit,coat,look,hair,info,yaw=line.split('|')
    color,tone,expression=info.split()
    assert look in dyes and suit[0] in fits
    entries.append(Entry(len(entries),name,role,tool,suit[0],{'R':-1,'L':1,'B':0}[suit[1]],suit[2],coat,look,hair,color,int(tone),expression,int(yaw)))
assert len(entries)==len(set(e.role for e in entries))==len(set(e.tool for e in entries))==100
