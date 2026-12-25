from elm import elm
from objects import *
def furnish_elm(s):
    put=s.piece
    on=s.on
    # Low storage at the north window leaves the curtains free.
    c=put('Low-Drawer-Bank','Storage','Four panel cabinet below the sill. Top at 710 mm.',shelving,(.101,2.238),2.564,.474,.71,'Walnut','Agave',3,1,4,'closed')
    put('Wren-Radio','Sound','Portable speaker with tuning scale, cane grille and handle.',radio,on(c,-.876,0,.71,7))
    put('Anemone-Posy','Plant','A stoneware bud vase and five stems.',bouquet,on(c,.959,-.047,.71),'Glaze',['Ivory','Pimento','Honeysuckle'],.229,5,0)
    put('Elm-Reader','Books','Three cloth bound volumes under the window.',stack,on(c,-.363,-.041,.71,-7),('Maroon','Tusk','Petrol'),.322,.205,.045)
    put('Pebble-Stack','Activity','Four river stones balanced on a dish.',stacked_stones,on(c,-.035,-.066,.71),.137,4,'Teak')
    put('Birch-Sandglass','Time','Small sand timer with a three post frame.',sand_timer,on(c,.667,.058,.71),.293,'Cherrywood','Saffron')
    put('Round-Aloe','Plant','Small succulent in a warm speckled-colour planter.',plant,(-2.511,1.113,2.192),2,.69,'Pimento','Agave',18)
    put('Pocket-Picture','Art','Freestanding framed paper landscape.',frame_photo,(-2.435,.466,2.192,79),'Tweed',.338,.296,2)
    s.wall('Elm-Clock','Simple analogue clock with a petrol blue rim.',timepiece,(2.315,2.82,1.82),'Canal',.264)
    s.wall('Wind-Chimes','Suspended tile mobile with seven pendants.',mobile,(-1.991,2.82,1.75),.933,.864)
    # Window-side tea stand and separate water service.
    t=put('Lacquer-Stand','Table','A tripod lamp table with lower shelf. Top at 630 mm.',roundtable,(1.765,-.804,.016),.573,.63,'Walnut',1,'Walnut')
    put('Elm-Water-Jug','Drink','Clear pitcher and a turned lid.',carafe,on(t,-.064,.075,.63,112),'Flint',True,.304)
    put('Tall-Water','Drink','A glass tumbler, part filled.',tumbler,on(t,.113,-.054,.63),.153,.051)
    put('Cork-Rounds','Drink','A short stack of coasters.',coasters,on(t,-.103,-.1,.63),'Cork',4,.061)
    # A low bench by the entrance holds a book bag and spare cushion.
    r=put('Cane-Bench','Seating','Entrance bench with an uninterrupted seat pad.',bench,(-2.432,-1.432,0,90),1.654,.477,.455,'Teak','Lichen',0)
    put('Counselor-Tote','Personal','Canvas satchel with buckles and two carry straps.',pouch,on(r,-.449,0,.455,11),'Leather','WalnutShade',1.162)
    put('Chevron-Pillow','Textile','A piped cushion with a line of chevrons.',cushion,on(r,.381,0,.455,-6),'Terra','Tusk',.476,.332,.156,1)
    put('Linen-Bin','Storage','Low woven container for spare linens.',woven_bin,(-1.749,-2.044,0,-9),.556,.413,.327,True)
    put('Folded-Blanket','Textile','Band stripes and knotted fringe.',blanket,(-1.74,-2.04,.358,-8),'Cypress','ReedLight',.501,.343,3)
    put('Pine-Needle','Plant','Long leaves and a hand-sized glazed pot.',plant,(-2.41,2.145),6,.759,'Rattan','Vine',237)
    put('Elm-Footrest','Seating','Round stitched pouffe for resting feet.',ottoman,(-1.364,-.988,.016), 'WoolRose','ClayPink',.624,.375,0)
    put('Bindery-Journal','Personal','Elastic-bound notebook with a loose pen.',notebook,(-1.338,-1.011,.391,-17),'Lido',.252,.187,True)
    s.wall('Please-Knock','Small removable door sign.',plaque,(-2.82,-2.358,1.573,90),'KNOCK',.529,.167,'Walnut')
    put('Session-Dial','Time','Visual countdown dial with a short marked sector.',dial,on(c,-.36,-.04,.845,6),.086,'Tusk',1)
    put('Pair-of-Books','Books','Two loose reading books for the entrance bench.',stack,on(r,-.018,-.041,.455,-5),('Glaze','Pimento'),.243,.165,.041)
furnish_elm(elm)
