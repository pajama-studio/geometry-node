"""Interiors behind the shops. Every tool has a working surface and a use."""
from lots import *
def table(k,x,y,a,top,tools):
    return [rec(k,x,y,a,FLOOR)]+group([rec(name,u,v,angle) for name,u,v,angle in tools],x,y,a,FLOOR+top)
def farm(x,y,a,*tools):
    return table('Farm-Table',x,y,a,.829,tools)
def workshop(k):
    if k=='Post':
        return farm(1.462,3.473,90,
            ('Telegraph-Sounder',-.637,.196,-2),('Morse-Key',-.355,-.221,-17),
            ('Letter-Trays',.741,.281,0),('Pen-and-Inkwell',.285,.281,4),('Sealed-Letter',.241,-.239,-19))+[
            mov('Clerks-Stool',2.368,3.316),mov('Mailbag-Frame',1.337,1.666,90),mov('Mail-Sack',2.433,4.639,35)]+table(
                'Sorting-Table',4.611,2.469,-90,.882,[('Buff-Mailer',.509,.016,6),('Chart-Tube',-.351,.317,-3),
                ('Letter-Case',-.447,-.186,14)])
    if k=='Books':
        return farm(1.391,4.103,90,
            ('Book-Sewing-Frame',-.531,.166,0),('Paper-Ream',.529,.153,2),('Composing-Stick',.163,-.286,-17))+[
            mov('Ladder-Chair',2.273,3.643,-87)]+table(
            'Proofing-Bench',4.632,2.23,-90,.959,[('Paper-Cutter',-.643,.031,0),
                ('Printing-Galley',.244,-.052,-2),('Ink-Tin',.782,.234,0)])+farm(1.423,1.893,90,
                ('Lake-Print',-.409,-.113,8),('Map-Roll',-.397,.331,-2),('Magnifier',.281,-.215,-21),
                ('Feather-Ink',.617,.239,17),('Readers-Compass',.691,-.203,3))
    if k=='Mill':
        return [mov('Mill-Hopper',1.489,4.429),mov('Millstone',1.514,1.612),mov('Wheat-Sack',1.254,2.761,21),
            mov('Wheat-Sack',1.951,2.598,-11)]+table('Kneading-Table',4.565,2.197,-90,.844,
            [('Cottage-Loaf',-.793,-.163,0),('Bakery-Scale',-.163,.121,2),('Flour-Scoop',.654,-.273,6),
                ('Proofing-Basket',.618,.228,-11)])+farm(2.806,3.513,90,('Bread-Peel',-.278,-.11,-90),('Flour-Sieve',.466,.179,0))
    if k=='Photo':
        return table('Print-Worktop',2.117,4.622,0,.887,[('Solution-Caddy',-.781,.166,0),('Exposure-Timer',-.132,.134,-2),
            ('Developing-Tank',.319,.064,0),('Film-Reel',.784,.064,1),('Negative-Strip',-.353,-.328,-7)])+farm(
            4.56,2.756,-90,('Twin-Lens',-.752,.216,2),('Pocket-Camera',-.594,-.228,-14),
            ('Folding-Camera',.027,.076,13),('Petzval-Lens',.589,.19,-26),('Filter-Wallet',.59,-.239,8))+farm(
            1.497,2.037,90,('Family-Diptych',.353,.274,9),('Contact-Sheets',.427,-.121,-7),
            ('Light-Meter',-.441,-.238,23),('Glass-Plate-Holder',-.534,.163,-2))+[
            mov('Camp-Stool',2.489,2.392,-23),mov('Studio-Flood',1.314,3.47,47)]
    if k=='Tailor':
        return table('Ironing-Board',1.102,3.433,90,1.0265,[('Charcoal-Iron',.366,0,-9)])+farm(
            4.576,2.064,-90,('Hand-Crank-Machine',-.406,.027,-4),('Straw-Bonnet',.57,.184,24),
            ('Darning-Mushroom',.061,-.246,1),('Sewing-Box',.606,-.343,-2))+[
            mov('Garment-Rail',2.571,4.431,0),mov('Washing-Hamper',1.327,1.702,-17),mov('Foot-Pouf',3.548,2.474)]
    raise KeyError(k)
SHOPS=('Post','Books','Mill','Photo','Tailor')
def last_details(k):
    if k=='Inn':return [rec('Painted-Screen',5.689,7.927,-3,INN_LEVEL)]
    if k=='Railway':
        return [rec('Point-Levers',4.454,8.418,180),mov('Ticket-Dispenser',3.102,3.813,86,1.1645),
            mov('Morning-Paper',8.343,1.507,164,.617),mov('Field-Glasses',8.907,1.494,186,.617)]
    if k=='Post':return [rec('Drop-Box',-1.364,3.127,-6)]
    if k=='Glasshouse':
        return [mov('Water-Lily',6.911,4.319,13,.684),mov('Koi',6.292,4.813,114,.457),
            mov('Digging-Fork',17.163,4.977,-90),mov('Trowel',16.426,6.248,88,.958),
            mov('Hand-Rake',16.831,6.174,87,.958),mov('Herbarium',16.634,6.936,-73,.958),
            mov('Farm-Table',16.649,6.406,-90)]
    return []
