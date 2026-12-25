"""Loose garden and counter tools."""
from animals import *

@item('Watering-can','Zinc can with overhead handle, long spout and brass rose.')
def water_can(b):
    hollow(b,'Zinc',[(0,.14),(.022,.163),(.291,.163),(.318,.145),(.329,.109)],.009,18)
    for z,r in ((.02,.164),(.035,.164),(.205,.164),(.285,.164),(.328,.111)):
        trim(b,'Steel',z,r,.006,18)
    handle(b,'Steel',[(.151,.09),(.237,.091),(.27,.152),(.266,.239),(.21,.287),(.156,.266)],.014)
    handle(b,'Steel',[(-.117,.308),(-.124,.402),(-.079,.461),(.077,.461),(.13,.409),(.119,.314)],.013)
    b.rod('Oiled',(-.078,0,.461),(.078,0,.461),.019,10)
    b.pipe('Zinc',[(-.144,0,.061),(-.236,0,.116),(-.477,0,.368)],[.051,.034,.018],12)
    b.beam('Steel',(-.319,0,.2),(-.139,0,.249),.012,.018)
    with b.at(-.474,0,.365,ry=-.717):
        b.turn('Brass',0,0,[(-.018,.021),(.052,.07),(.071,.072)],13)
        for u,v in ring(8):b.oval('Iron',u*.047,v*.047,.071,.005,.005,.003,5,3)

@item('Broom','Bound reed broom with three lashing bands.')
def broom(b):
    b.rod('Birch',(0,0,.251),(0,0,1.539),.021,10)
    for k in range(19):
        x=(k-9)*.015
        b.pipe('Rush' if k%3 else 'Sand',[(x,.014*cos(k*2.39),.001),(.681*x,0,.131),(.324*x,0,.341+.035*sin(k*1.76))],[.021,.024,.013],6)
    for k in range(3):
        with b.at(matrix=Matrix.Diagonal((1.626,.89,1.,1.))):
            trim(b,'Poppy' if k==1 else 'Loop',.224+.029*k,.058-.004*k,.009,14)
    b.oval('Birch',0,0,1.533,.021,.021,.024)

@item('Long-spade','Garden spade with a metal blade and a turned D grip.')
def spade(b):
    b.profile('Steel',[(0,0),(.102,.059),(.132,.18),(.121,.304),(-.121,.304),(-.132,.18),(-.102,.059)],-.017,.018)
    b.rod('Pewter',(0,-.014,.109),(0,-.004,.387),.032)
    b.rod('Grain',(0,0,.24),(0,0,1.146),.023)
    for s in (-1,1):
        handle(b,'Rail',[(0,1.127),(s*.074,1.209),(s*.074,1.251)],.016)
    b.rod('Oak',(-.089,0,1.248),(.089,0,1.248),.02)

@item('Hand-rake','Small garden rake with a carved handle and five curved steel tines.')
def rake(b):
    b.rod('Grain',(0,0,.152),(0,0,.513),.021,10)
    for i in range(5):
        x=(i-2)*.036
        b.pipe('Steel',[(x,0,.173),(x,-.004,.072),(x,-.041,.016),(x,-.074,.006)],[.011,.01,.007,.004],7)
    b.box('Marine',0,0,.175,.183,.036,.037,.005)
    trim(b,'Brass',.219,.019,.005,9)
    b.oval('Oiled',0,0,.482,.027,.026,.064)

@item('Honey-dipper','Wooden dipper resting on a ceramic spoon dish.')
def dipper(b):
    with b.at(matrix=Matrix.Diagonal((1.22,.546,1.,1.))):plate(b,.134,.023,'WhiteSlip','Jade')
    with b.at(.02,0,.044,ry=1.469):
        b.rod('Birch',(0,0,-.155),(0,0,.15),.01,8)
        for i in range(6):
            h=.069+i*.014
            b.turn('Grain',0,0,[(h,.028),(h+.008,.031)],12)
        b.oval('Birch',0,0,-.146,.017,.017,.031)

@item('Kneading-board','Oiled pastry board with dough and a rolling pin.')
def knead(b):
    b.box('Birch',0,0,.019,.574,.451,.038,-.007)
    for i in range(5):
        b.box('Cut',0,(i-2)*.081,.038,.536,.003,.002)
    b.oval('Flour',.037,-.039,.052,.184,.119,.028,16,7)
    with b.at(-.023,.041,.113,.179,ry=pi/2):
        b.rod('Oak',(0,0,-.275),(0,0,.275),.021,10)
        b.rod('Cut',(0,0,-.18),(0,0,.18),.047,15)

@item('Coffee-grinder','Hand mill with a small pull drawer and crank.')
def grind(b):
    b.box('Oak',0,0,.104,.234,.226,.208,-.008)
    b.box('Oiled',0,0,.026,.256,.242,.038,-.005)
    drawer(b,0,-.119,.105,.179,.089)
    b.box('Oiled',0,0,.208,.25,.241,.029,-.006)
    b.turn('Brass',0,0,[(.218,.086),(.246,.083),(.275,.055),(.326,.11),(.341,.106),(.287,.03)],13)
    b.rod('Iron',(0,0,.235),(0,0,.379),.011)
    b.beam('Iron',(0,0,.371),(.162,0,.384),.014,.027)
    b.turn('Grain',.162,0,[(.373,.014),(.386,.021),(.423,.024),(.437,.016)],9,True)

@item('Hanging-scales','Twin brass weighing pans on a tabletop beam balance.')
def brass_balance(b):
    b.box('Rail',0,0,.033,.431,.311,.066,-.014)
    b.turn('Brass',0,0,[(.06,.086),(.115,.049),(.161,.032),(.526,.023),(.582,.04),(.63,.026)],12)
    b.box('Bronze',0,0,.579,.781,.043,.04,-.006)
    b.rod('Iron',(0,-.058,.579),(0,.051,.579),.023,9)
    b.rod('Poppy',(0,-.052,.578),(.021,-.056,.432),.009)
    for s in (-1,1):
        x=.346*s
        b.turn('Brass',x,0,[(.187,.051),(.263,.186),(.273,.186),(.271,.169),(.201,.046)],18)
        for u,v in ring(3):
            b.rod('Bronze',(x,0,.575),(x+.176*u,.176*v,.264),.004,5)
        b.oval('Brass',x,0,.582,.026,.029,.026)

