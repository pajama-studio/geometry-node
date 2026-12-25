"""District stories and hand details, all captured on actual shipped scene geometry."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from press import *
STORIES={
 'Railway':((5.186,-.993,1.049),(-4.335,-4.973,1.74),65,3.27),
 'Post':((5.063,-1.039,1.058),(1.926,-5.483,1.476),63,3.52),
 'Books':((3.152,-.984,.995),(-1.669,-5.668,1.679),61,2.92),
 'Glasshouse':((5.16,-1.207,1.013),(-1.255,-5.829,1.545),61,3.751),
 'Mill':((5.428,-1.242,.989),(-1.867,-5.892,1.452),62,3.1),
 'Photo':((5.973,4.281,1.154),(2.099,-2.861,1.499),31,4.286),
 'Tailor':((5.492,-1.144,1.031),(-1.745,-5.11,1.59),64,3.64),
 'Inn':((9.679,-1.293,1.064),(.213,-6.237,1.851),61,3.414),
 'Common':((13.409,12.373,1.45),(-.237,-5.714,1.039),53,3.35)}
DETAILS={
 'Railway':((6.812,10.481,1.956),(-6.023,16.351,6.31),51,5.62),
 'Post':((4.311,4.379,1.498),(-.231,-2.756,1.096),28,3.76),
 'Books':((1.851,7.124,1.207),(2.054,-2.231,1.411),33,4.15),
 'Glasshouse':((6.061,4.731,1.055),(.581,-3.326,2.741),43,4.521),
 'Mill':((10.078,4.424,2.332),(7.184,-6.922,3.216),53,5.751),
 'Photo':((2.378,7.226,1.252),(.442,-1.655,.858),26,5.407),
 'Tailor':((6.142,3.111,1.098),(-1.757,-1.321,1.925),42,5.1),
 'Inn':((3.136,5.696,1.235),(1.221,-3.483,1.51),42,4.613),
 'Common':((19.191,9.919,1.114),(.795,-2.447,1.3),26,3.58)}
EXTRA=[
 ('Books','Corner-Bookshop',(2.437,1.527,2.47),(5.38,-13.137,5.733),45,4.434),
 ('Railway','Station-Hall',(5.477,2.032,2.879),(-5.182,-14.531,6.137),44,3.931),
 ('Glasshouse','Sunroom',(6.03,3.611,2.812),(8.25,-15.172,7.365),41,4.21),
 ('Mill','Mill-Corner',(6.311,1.49,2.982),(8.181,-13.827,7.215),39,4.621),
 ('Tailor','Silk-Shop',(4.314,1.661,2.237),(7.105,-12.728,5.528),44,4.411),
 ('Post','Red-Brick',(5.759,1.752,2.688),(6.335,-11.324,5.945),39,4.84),
 ('Inn','Waterfront',(6.213,1.093,3.264),(8.004,-16.742,8.25),36,4.916),
 ('Common','The-Bandstand',(13.376,12.832,2.308),(3.951,-12.941,6.412),40,4.47),
 ('Common','Picnic',(4.607,19.008,.881),(2.981,3.677,3.114),41,3.218),
 ('Common','Spaniel',(14.911,7.181,.773),(1.807,-2.596,1.613),32,3.131),
 ('Common','Lily-pond',(2.548,9.459,.153),(.925,-3.777,3.577),42,3.912),
 ('Common','The-Reader',(4.19,14.168,1.073),(1.533,-4.683,1.526),59,2.677),
 ('Common','Ice-Cream',(19.59,9.126,1.006),(1.938,-1.058,.856),27,3.182),
 ('Common','Artist',(17.893,4.559,1.025),(2.921,2.296,1.331),48,3.733),
 ('Inn','The-Key',(5.862,-1.318,1.131),(2.584,-4.224,1.163),56,3.125),
 ('Inn','Landing',(10.424,4.546,2.845),(-.157,3.39,5.341),29,7.12)]
GRIPS=[
 ('Ada-Boarding','Right hand',(-.379,-.96,.671),.639),
 ('Iris-Delivery','Left hand',(.45,-1.,.521),.518),
 ('Jules-Sorting','Left hand',(.877,-.476,.324),.721),
 ('Liv-Binder','Right hand',(-.383,-.71,.618),.722),
 ('Nell-Gardener','Left hand',(.481,-1,.313),.548),
 ('Remy-Botanist','Right hand',(-.979,-.656,.384),.615),
 ('Wren-Baker','Left hand',(.785,-.657,.378),.681),
 ('Kit-Photographer','Left hand',(.573,-.738,.412),.492),
 ('Mai-Dressmaker','Left hand',(.568,-.997,.521),.491),
 ('Ellis-Porter','Left hand',(.633,-.666,.62),.565),
 ('Celia-Painter','Left hand',(.448,-.611,.687),.627),
 ('Lewis-Reader','Right hand',(-.793,-.53,.54),.648),
 ('Lina-Sundae','Right hand',(-.377,-.894,.326),.512),
 ('Joy-Walker','Right hand',(-.818,-.711,.438),.548)]
def photo(label,spec,w=1830,h=1372,n=23):
    pos,delta,lens,aperture=spec
    close(label,pos,delta,w,h,n,lens,aperture)
def make_hands(k,side,eye,width):
    label='Hands-'+k
    clean()
    root=create([rec(k)])[0]
    studio_for([root],(.3,-1,.6),1344,1072,1.07,'WarmPaper')
    hand=next(ob for ob in root.children if ob.get('ll_layer')==side)
    cloud=np.array([tuple(hand.matrix_world@v.co) for v in hand.data.vertices])
    # Focus on the fingers and palm, ignoring the sleeve end.
    target=cloud.mean(0)
    d=Vector(eye).normalized()*width*2
    close(label,target.tolist(),d,1400,1100,20,72,8.46,.048)
if __name__=='__main__':
    for k in DISTRICTS:
        story='Story-'+k;detail='Focus-'+k
        if requested('stories',story) and need(story):
            load(k)
            photo(story,STORIES[k])
        if requested('details',detail) and need(detail):
            load(k)
            if k not in ('Railway','Mill','Common'):cut(True,True)
            photo(detail,DETAILS[k])
    for k,label,*spec in EXTRA:
        name='Focus-'+label
        if requested('extra',name) and need(name):
            load(k)
            if label=='Landing':
                cut(True)
                window(name,(9.314,4.618,2.915),(.113,.357,1.378),12.448,1600,1512,19)
            else:photo(name,spec,2016,1512,24)
    for k,*spec in GRIPS:
        if requested('hands','Hands-'+k) and need('Hands-'+k):make_hands(k,*spec)
    for j in range(6):
        label='Cast-'+str(j+1)
        if requested('cast',label) and need(label):
            clean()
            roots=create([rec(NAMES[4*j+i],1.506*(i-1.5),.011*i,(-17,17,-12,9)[i]) for i in range(4)])
            studio_for(roots,(.074,-1.881,.53),2144,960,1.071,'WarmPaper')
            shot(label,s=23)
    for k in SHOPS:
        label='Annex-'+k
        if requested('workshops',label) and need(label):
            clean()
            p=address(COACH,0,0,0,k)
            actors=create(p)
            studio_for(actors,(.322,-.494,1.173),1512,1404,1.074,'WarmPaper')
            for c in actors[0].children:
                if c.get('ll_layer') in CANOPY:c.hide_render=True
            window(label,(3.,2.965,1.05),(-.192,-.496,2.067),8.439,1512,1404,18)
