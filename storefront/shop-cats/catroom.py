"""Room-scale pieces: felts, toys, a reading nook and a record shop."""
from shopmodel import *
rose='cc685a';moss='67854a';indigo='364665';dust='b78081';straw='dca660';wheat='eed09c'
@item('Shipping-box','Open parcel with four folds',.799)
def parcel(g):
    # Open, painted corrugated box. 23 x 14 inner pocket, 9.4 cm clear above its base.
    card='c7864b';cut='e0ae70';fold='a36336'
    g.cube('Base',card,(0,0,.286),(24.24,15.24,.572),.114)
    for s in [-1,1]:
     g.cube('End',card,(s*11.805,0,5),(.631,15.16,10),.125)
     g.cube('Side',card,(0,s*7.324,5),(23.21,.648,10),.13)
     # Hinges are actual rolled scores and the flaps clear the floor.
     g.cord('Score',fold,[(s*11.8,-6.905,9.91),(s*11.8,6.905,9.91)],.322)
     g.cord('Score',fold,[(-11.36,7.32*s,9.91),(11.36,7.32*s,9.91)],.322,axis=(0,1,0))
     g.cube('End flap',cut,(s*14.62,0,11.438),(6.462,13.84,.43),.132,aim(y=-27.8*s),q=4)
     g.cube('Long flap',cut,(0,s*10.57,8.974),(22.76,6.94,.444),.144,aim(x=-16.33*s))
     g.cube('Parcel tape','efa54f',(s*11.98,0,4.9),(.345,4.17,9.22),.107)
    g.cube('Slip',milk,(0,-7.625,4.044),(9.71,.149,4.91),.066)
    for j in range(12):
     g.cube('Code',ink,(.05+.346*j,-7.714,4.14),(.102+.087*(j%2),.043,2.44),.015,q=2)
    for j in range(3):g.cube('Address',clay,(-2.59,-7.708,3.067+j*1.03),(3.12-.412*j,.064,.284),.03,q=2)
@item('Felt-mouse','Felt mouse on a cord')
def mouse(g):
    g.pod('Felt',blue,(0,.6,2.37),(3.47,4.36,2.37),power=.898,seg=28,bands=18)
    g.pod('Snout',blue,(0,-2.34,2.09),(2.17,2.55,1.77),power=1.28)
    g.pod('Nose',rose,(0,-4.77,2.06),(.519,.466,.429),power=.94)
    for side in [-1,1]:
      g.pod('Ear',blue,(side*2.21,-1.39,4.18),(1.34,.412,1.396),aim(11,side*21,side*22))
      g.pod('Pink felt',dust,(side*2.30,-1.616,4.25),(.92,.326,.961),aim(11,side*21,side*22))
      g.pod('Seed bead',ink,(side*1.54,-3.43,2.77),(.351,.339,.348),seg=16,bands=10)
    g.cord('Twine',rose,[(0,4.27,2.26),(.47,5.39,.93),(1.38,6.13,.222),(3.11,6.77,.201),(5.49,6.51,.201),(6.52,6.9,.21),(7.33,8.43,.211),(7.64,9.41,.212)],.198,(1,0,0),seg=12)
@item('Ball-of-yarn','Wound yarn with a loose end')
def yarn(g):
    g.pod('Core',rose,(0,0,5.02),(4.84,4.84,4.84),seg=28,bands=18)
    for j in range(4):
     mat=aim(17+j*51,23+j*64,72*j)
     for k in range(-2,3):
      z=k*.731+(j-.5)*.004
      g.loop('Merino',[clay,rose,'db7067','c9554d'][j],V3((0,0,5.02))+mat@V3((0,0,z)),sqrt((4.79+.018*j)**2-z*z),.383,mat,seg=40,tube=8)
    g.cord('Loose end',rose,[(3.14,-.67,2.12),(4.37,-.1,.95),(5.77,.04,.34),(6.84,-.44,.34),(7.73,-1.84,.34),(8.63,-3.24,.34),(9.93,-3.61,.34),(11.95,-3.25,.34),(13.61,-3.56,.34)],.336,axis=(0,0,1))
    z=g.bounds()[0][2];g.v=[(x,y,h-z)for x,y,h in g.v]
@item('Kibble-bowl','Stoneware feeding dish',.415)
def dish(g):
    g.lathe('Stoneware',blue,(0,0,0),[(0,8.22),(.15,8.59),(1.07,8.75),(1.16,8.75,cream),(1.42,8.72,cream),(1.51,8.71),(4.49,7.976),(4.83,7.741),(4.93,7.56,cream),(4.93,7.26,cream),(4.79,7.14,cream),(1.77,6.61,cream),(1.42,6.31,cream),(1.24,5.95,cream),(1.2,4.93,cream)],seg=64)
    for i in range(3):
      for j in range(7+i*5):
       a=j*tau/(7+i*5)+.57*i;r=1.62+i*1.77
       g.pod('Biscuit',[oak,ochre,bark][(j+i)%3],(r*cos(a),r*sin(a),1.592),(.77,.766,.426),aim(z=i*31+j*43),power=.761,seg=12,bands=8)
    g.pod('Biscuit',oak,(0,0,1.596),(.766,.79,.469),power=.852,seg=12,bands=8)
@item('Round-bed','Corduroy bed with a level cushion')
def bed(g):
    # Broad flat centre at 5.6 cm allows contacts for an action without a floating paw.
    def oval(r):return (r*.793,r)
    g.lathe('Pillow','e3b160',(0,0,0),[(0,oval(25.3)),(.45,oval(27.57)),(1.39,oval(29.36)),(2.38,oval(29.68)),(4.71,oval(29.34)),(5.48,oval(28.22)),(5.6,oval(27.53)),(5.6,oval(26.93))],seg=80)
    g.lathe('Bolster',ochre,(0,0,0),[(.18,oval(27.96)),(0,oval(29.23)),(0,oval(33.3)),(.83,oval(35.22)),(2.42,oval(36.47)),(7.56,oval(36.91)),(10.17,oval(36.18)),(11.73,oval(34.23)),(12.09,oval(32.61)),(12,oval(31.22)),(11.01,oval(29.26)),(9.71,oval(28.13)),(8.04,oval(27.52)),(5.13,oval(27.33)),(1.54,oval(27.11))],seg=80,loop=True)
    g.loop('Piping',cream,(0,0,7.45),oval(36.81),.469,seg=80)
    g.loop('Seat welt',ecru,(0,0,5.692),oval(27.06),.309,seg=80)
    for i in range(36):
     a=i*tau/36
     g.cord('Stitch',cream,[(oval(32.42)[0]*sin(t),32.42*cos(t),12.032)for t in [a-.04,a,a+.04]],.108,axis=(0,0,1),seg=8)
    g.cube('Maker patch',pine,(0,-36.54,5.06),(7.1,1.38,5.42),.44)
    g.badge('Star',cream,(0,-37.1,5.04),star(5,1.86),.23,aim(x=90))
@item('Catnip-trout','Striped cotton toy fish')
def fish(g):
    g.pod('Body',lagoon,(-1.017,0,2.41),(7.13,2.41,3.81),aim(x=90),power=1.116,seg=28,bands=18)
    for k in [-1,1]:
     g.pod('Fin',pool,(6.2,1.48*k,2.23),(3.61,1.386,1.06),aim(z=k*37),power=.899)
     g.pod('Flipper',pool,(-1,k*3.13,2.29),(2.02,1.32,.65),aim(z=k*24))
    g.pod('Eye',cream,(-4.27,-.46,4.165),(.91,.91,.322),aim(y=-21))
    g.pod('Pupil',ink,(-4.41,-.46,4.327),(.601,.601,.318),aim(y=-21))
    for j in range(3):
      g.pod('Pattern',cream,(.12+j*1.25,-.24,4.526-j*.163),(.214,1.53,.274),aim(2,j*5,-14),seg=14,bands=10)
@item('Scratching-post','Sisal scratcher with hanging bobble')
def scratching(g):
    g.cube('Base',pine,(0,0,1.57),(29.42,29.42,3.14),.81,corner=5.32,q=5)
    g.lathe('Column',wheat,(0,0,0),[(2.74,4.681),(41.45,4.681)],seg=36)
    g.cord('Sisal',straw,[(4.64*cos(j*tau/25),4.64*sin(j*tau/25),3.36+j*.04)for j in range(926)],.46,axis=(0,0,1),seg=7)
    g.lathe('Top',pine,(0,0,0),[(40.16,4.88),(40.26,5.68),(42.45,5.68),(42.89,5.48),(43,4.78)])
    g.cube('Rod',pine,(6.47,0,41.63),(14.41,2.23,1.47),.54)
    g.cord('Tie',wheat,[(12.66,0,41.38),(12.66,.28,24.53)],.137)
    g.pod('Bobble',clay,(12.66,.28,23.36),(3,3,3))
@item('Library-book','Clothbound book')
def volume(g):
    g.cube('Paper',cream,(.333,0,1.88),(15.91,22.46,3.26),.193)
    for s in [-1,1]:
      g.cube('Endpaper',clay,(0,0,1.88+s*1.643),(17.45,23.23,.474),.157,corner=.51)
    g.cube('Spine',berry,(-8.271,0,1.881),(1.22,23.14,3.762),.474)
    for y in [-9,-7.94,7.94,9]:g.cube('Gilt',gold,(-8.765,y,1.88),(.336,.379,3.45),.115)
    g.cube('Label',cream,(.618,1.43,3.762),(10.24,8.99,.081),.029,corner=1.41)
    g.badge('Stamp',clay,(.58,1.43,3.754),star(8,3.41,.368),.055)
    for i in range(3):g.cube('Leaves','dbbb8c',(.33,-11.234,.93+.81*i),(15.67,.06,.062),.022,q=2)
@item('Reading-lamp','Brass reading lamp',.287)
def lamp(g):
    g.lathe('Foot',pine,(0,0,0),[(0,8.4),(.25,8.94),(.67,8.96),(1.12,8.44),(1.3,7.96),(1.89,7.49),(2.4,6.33),(2.58,5.78)],seg=48)
    g.lathe('Socket',brass,(0,1.33,0),[(2.19,1.88),(3.55,1.58),(3.71,.91)])
    g.cord('Gooseneck',brass,[(0,1.33,3.4),(0,1.97,13),(0,2.74,22),(0,2.35,29),(0,1,34),(0,-3.04,38),(0,-7.24,39.28),(0,-11.47,38.4),(0,-13.33,36),(0,-13.33,33.51)],.764,(1,0,0),seg=14)
    g.lathe('Shade',pine,(0,-13.33,34.56),[(.31,1.17),(-.12,2),(-.82,2.23),(-2.93,2.6),(-3.68,5.12),(-5.73,7.81),(-8.79,9.27),(-10.55,9.63),(-10.82,9.61,gold),(-11.13,9.52,gold),(-11.17,9.04,cream),(-10.48,9.02,cream),(-8.61,8.74,milk),(-5.84,7.23,milk),(-4.42,5.02,milk),(-3.84,2.53,brass)],seg=48)
    g.pod('Bulb',milk,(0,-13.33,27.05),(3.65,3.65,4.551))
    g.pod('Switch',clay,(0,-5.37,2.67),(1.129,1.129,1.129))
@item('Book-crate','Low wooden crate')
def crate(g):
    for i in [-1,0,1]:
     g.cube('Floor',elm,(0,i*7.65,.48),(34.98,7.33,.96),.192)
    for s in [-1,1]:
     g.cube('End',oak,(s*17.99,0,7.53),(1.389,24.41,15.06),.316)
     for j in range(3):g.cube('Slat',elm,(0,s*11.947,2.19+5.336*j),(36.95,1.192,4.21),.164)
     for k in [-1,1]:
      g.cube('Joiner',oak,(s*16.61,k*10.26,7.51),(2.56,2.56,14.83),.27)
      for j in range(3):
       g.pod('Tack',ink,(16.71*s,k*12.537,2.25+j*5.35),(.316,.1,.316),seg=10,bands=7)
