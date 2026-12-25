"""01 | Individual room. Furniture on a common seat datum."""
from figures import *
def make_elm():
    s=room_set(1)
    put=s.piece
    on=s.on
    put('Woven-Reeds','Rug','Triple border woven rug with a repeated reed motif.',study_rug,(0,.071),4.20,3.198,'Twill','Cypress','Terra',0)
    a=put('Myrtle-Chair','Seating','Upholstered low club chair with piping and a rolled arm.',lounge,(-1.21,.286,.016,65),'SofaSage','Lichen','Walnut',0,.944,.852,1.018)
    b=put('Butternut-Chair','Seating','Fluted shell armchair with an ash frame.',lounge,(1.223,.286,.016,-65),'Terra','Rattan','Cherrywood',4,.984,.865,1.093)
    person(s,0,on(a),'Seated with notebook and pencil, glancing up from the page.')
    person(s,1,on(b),'Seated speaker with one hand open.')
    person(s,2,None,'Standing with a warm drink on a saucer.')
    t=put('Button-Table','Table','Turned pedestal and brass rim, 480 mm surface.',roundtable,(-.055,-.575,.016),.867,.48,'Teak',3,'Walnut')
    put('Linen-Tissues','Personal','A folded tissue raised from a textile box.',tissue,on(t,.005,.147,.48,8),'Lichen')
    put('Tea-in-Glaze','Personal','Celadon tea cup, string and saucer.',teacup,on(t,-.181,-.127,.48,-12),'Glaze',-1,.099,True,'Coffee',True)
    put('Marigold-Mug','Personal','A short ochre mug.',teacup,on(t,.215,-.101,.48,11),'Saffron',1,.088)
    put('Library-Arch','Storage','Tall bookcase with a separately selectable layer of books.',shelving,(-2.485,.693,0,90),1.44,.403,2.192,'Walnut','Cypress',1,5,2,'books',1)
    put('Elm-Floor-Lamp','Light','Turned walnut stem with a folded linen shade.',talllamp,(-1.69,1.984),0,'Brass','Tusk',1.706,.29,lights=((0,0,1.389,23),))
    put('Fern-Urn','Plant','A floor plant in a ridged stoneware pot.',plant,(2.039,1.993),0,1.279,'Clay','Vine',2)
    s.wall('Dawn-Relief','Framed horizon, cut from layers of coloured card.',wall_art,(-2.82,-1.184,1.291,90),1.418,.992,0)
    return s
elm=make_elm()
