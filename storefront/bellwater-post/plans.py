"""Individual camera choices. Width refers to the horizontal picture area in Blender metres."""
from library import *
SERIES=[('船模铺','Boat Works'),('集市','Market Day'),('轮渡','Ferry Route'),('花园','Glass Gardens'),('铁路','Juniper Line'),('猫','Shop Cats'),('救援','Fire & Rescue'),('单车','Cycle Works'),('街坊','Neighbours'),('灯塔','Beacon Hill')]
allshots={}
def stamp(i,title,en,k,at=None,eye=None,width=None,**opts):
    assert i not in allshots and 1<=i<=100
    allshots[i]=dict(id=i,series=1+(i-1)//10,title=title,titleEn=en,k=k,at=at,eye=eye,width=width,**opts)
a='Q:Original/Scenes/Quayside'
b='Q:Scenes/Block-A'
c='Q:Houses/01-Model-Boat-Works'
stamp(1,'转角船铺','Corner Boatworks',b,(2.72,2.71,3.57),(-14,-15,8),11.48)
stamp(2,'初升的帆','First Canvas',a,cam='03 Cutter',zoom=1.156,hide='Nell')
stamp(3,'掌中小艇','A Boat in Hand',a,(1.43,-1.2,.935),(.22,-1,.173),2.492,lens=64)
stamp(4,'窗前驻足','A Closer Look',a,(-3.51,1.44,1.246),(-.335,-1,.203),3.602,lens=70)
stamp(5,'一排船肋','Ribs on the Plan',a,cam='04 Frames',zoom=1.107)
stamp(6,'风里的招牌','The Hanging Sign',a,(1.19,-.628,2.79),(-.63,-.83,.043),1.224,lens=63,fstop=2.5)
stamp(7,'工作台上','Inside the Workshop',c,(3.37,3.29,1.27),(-7,-12,11),4.57,hide=' / (Roof|Lantern glass|Glass|Entrance|Frames display|Cutter display)$')
stamp(8,'屋顶风帆','The Sail Vane',b,(3.03,2.91,6.635),(-17,-10,8.2),5.17,lens=61,fstop=3.2)
stamp(9,'制帆阁','The Sail Loft',b,(18.,2.07,3.51),(-2,-16,5.),10.45,skip=['Linden'])
stamp(10,'灯下迷迭香','Rosemary at Dusk',a,(-1.27,-.35,1.531),(.145,-1,.118),3.7,lens=61,dusk=.93,ex=-.6,hide='Nell')
def cat(i,title,en,src,cam,zoom=1.,frame=None,**opts):
    stamp(i,title,en,'C:'+src,cam=cam,zoom=zoom,frame=frame,**opts)
cat(51,'早餐铃','Breakfast Bell','Breakfast','Breakfast',1.058,93)
cat(52,'拖鞋里的鼠','Slipper Mouse','Sunbeam','Sunbeam',1.062)
cat(53,'窗外的客人','A Robin Calls','Window','Two-visitors',1.04)
stamp(54,'黑胶午后','Side A','D:Side-A',(.152,-.089,.209),(.45,-1,.56),1.18,frame=47)
cat(55,'纸箱已满','Box Occupied','Parcel','Hello',1.015,shift=(-.034,0))
cat(56,'退稿一团','Paper Chase','Play','Play',1.165,26)
stamp(57,'刚好合身','Just My Size','D:If-It-Fits',(.012,-.06,.143),(-.48,-1,.617),.837,frame=96,skip=['Round-bed'])
stamp(58,'一尾布鱼','Felt Fish','D:Make-Biscuits',(.028,-.086,.134),(.294,-1,.582),.962,frame=28)
cat(59,'猫座星图','Star Reader','Reading','Bedtime',1.092)
cat(60,'睡衣面团','Pajama Kneading','Laundry','Laundry',1.021,42)

# Market Day. Doors open, shopping bags fill, then the bandstand takes over.
square='M:Hall-Square'
mkt='M:First-Sale'
hg='X:Honey-Gardens'
hk='X:Honey-Kiosk'
stamp(11,'市场开门','Doors Open',square,(13.43,10.8,2.24),(9,-20,10.2),18.382,skip=['Linden','Pear-tree'])
stamp(12,'第一颗苹果','First Apple',mkt,(0,-.86,1.045),(.15,-1,.285),2.997,lens=61,fstop=3.8)
stamp(13,'苹果装车','Orchard Run',mkt,(-2.217,.191,.887),(-.535,-1,.564),2.903,lens=57,fstop=5.1,skip=['Ada-Greengrocer','Theo-Cook'],borrow=[(hg,'Sunflower-tub',(-2.814,1.683,0.),-19)],extend=[(-6,-3),(-6,0),(-6,3),(-3,3),(0,3)])
stamp(14,'花车早班','Petal Cart',hk,(-1.48,.425,.685),(-.733,-1,.436),2.636,lens=60,fstop=3.9,skip=['Honey-cart','Pigeon'])
stamp(15,'满框蜂蜜','A Frame of Honey',hk,(1.915,-1.104,1.14),(-.205,-1,.308),3.42,lens=60,fstop=4.4,skip=['Pigeon'])
stamp(16,'两勺冰淇淋','Two Scoops',hg,(17.506,13.657,1.057),(.856,-1,.385),3.989,lens=47,fstop=3.85,skip=['Stand-Grove','Bakehouse'],borrow=[('L:The-Green','Lina-Sundae',(18.473,13.265,0.),16)])
stamp(17,'出炉快递','Bread Run',hg,(24.421,7.7,.591),(.395,-1,.53),2.945,lens=57,fstop=3.7,skip=['Tea-Garden','Parcel-stack'])
stamp(18,'莓果秤','Berry Season',hg,(18.27,7.023,1.208),(.1,-1,.474),2.721,lens=50,fstop=4.8,skip=['Bistro-table','Tea-service','Dining-chair'])
stamp(19,'陶轮慢转','The Potter', 'X:Kiln-Yard',(2.658,-1.727,.872),(-.26,-1,.313),2.918,lens=56,fstop=4.14)
stamp(20,'曲终人散','After the Fair',hg,(13.476,13.42,2.641),(-3,-17,5.81),8.836,lens=54,dusk=.77,ex=.03)
# The crossing. Working harbour, skiffs, crew and the last sail.
land='X:Ferry-Landing'
atlas='H:Beacon-Hill'
inn='L:Lakeside-Inn'
stamp(21,'开往铃湾','To Bellwater',atlas,(4.096,-30.79,2.28),(31,-19,17.2),21.6,lens=58,fstop=2.7)
stamp(22,'一张船票','One Ticket',land,(-1.497,7.421,1.935),(-.592,-1,.411),6.001,lens=58,fstop=4.6,borrow=[('B:Ferry-Stop/Ferry-Stop','Ferry-Stop', (-3.,6.,0.)),(hg,'Apple-tree', (-1.659,10.761,0.),54),(hg,'Box-hedge',(1.694,12.684,0.)),(hg,'Market-lamp',(3.619,12.891,0.))],skip=['Twin-lantern','Weeping-willow','Drinking-fountain'],extend=[(-6,3),(-6,6),(-6,9),(-6,12),(-3,12),(0,12),(3,12),(6,12),(9,12)])
stamp(23,'栈桥边的小艇','Beside the Pier',land,(2.3,4.104,.092),(-1.,-.327,.99),4.68,lens=68,fstop=4.3,skip=['Weeping-willow','Twin-lantern'])
stamp(24,'码头馋嘴鸥','Catch of the Day',land,(4.615,4.066,.376),(.331,-1,.541),2.053,lens=47,fstop=3.68)
stamp(25,'等鱼的狗','Waiting for Fish',land,(8.341,3.676,.356),(-.252,-1,.498),2.353,lens=57,fstop=3.7,skip=['Rack-of-oars','Box-van','Fish-on-ice','Eli-Fishmonger'],borrow=[(hg,'Box-hedge',(10.612,6.483,0.0),89)],move=[('Fish-trug',(7.782,3.348,0.),-7)])
stamp(26,'小鸭跟上','Stay Close',land,(1.842,10.791,.057),(-.238,-1,.477),1.726,lens=61,fstop=3.9,skip=['Footbridge-3x6'],extend=[(-3,12),(0,12),(3,12),(6,12)],borrow=[(hg,'Box-hedge',(2.256,12.862,0.0))])
stamp(27,'岸边救生圈','Ring on the Quay',inn,(3.12,-2.846,.765),(.74,-1,.388),2.684,lens=56,fstop=3.7)
stamp(28,'拖轮当班','Tug on Duty',atlas,(-162.87,-123.5,2.38),(-.332,-1,.366),12.99,lens=65,fstop=3.6)
stamp(29,'红帆借风','Red Sail',atlas,(-9.042,-95.51,4.962),(1,-.328,.46),15.566,lens=73,fstop=2.2)
stamp(30,'最后一班渡船','Last Ferry',atlas,(.68,-23.9,3.2),(-27,-58,31.55),46.4,lens=65,fstop=3.75,frame=2,ex=.67)
# Garden. Pass through the door, visit the growing house and walk beside the water.
palm='L:Palm-House'
park='L:The-Green'
stamp(31,'水晶花房','Palm House',palm,(6.02,3.856,3.391),(7.29,-17,7.53),17.116)
stamp(32,'分享新芽','New Shoots',palm,(5.234,-1.285,.94),(-.349,-1.,.295),2.994,lens=65,fstop=4.1)
stamp(33,'睡莲池','Lily Pond',palm,(6.115,4.51,.797),(.185,-1,.942),4.472,lens=50,fstop=4.3,hide=r'Palm-House \| (Roof|Trusses|Doors|Glass|Woodwork|Walls)')
stamp(34,'兰花初开','Orchid Season',palm,(10.77,4.665,1.862),(-1,-.126,.347),2.189,lens=49,fstop=3.7,hide=r'Palm-House \| (Roof|Trusses|Doors|Glass|Woodwork|Walls)|Plant-Staging \| Glass')
stamp(35,'橙树荫','Citrus Shade',palm,(10.19,1.836,1.679),(-.787,-.66,.292),4.627,lens=47,fstop=3.9,hide=r'Palm-House \| (Roof|Trusses|Doors|Glass|Woodwork|Walls)',skip=['Bay-Topiary'])
stamp(36,'兔子来访','Clover Visitor',palm,(-.654,7.105,.327),(.632,-1,.447),1.24,lens=54,fstop=3.23)
stamp(37,'天鹅慢游','Swan Drift',park,(3.402,9.063,.358),(-.185,-1,.544),2.489,lens=48,fstop=4.,skip=['Lewis-Reader','Quay-Gull','Mallard'])
stamp(38,'风筝歇脚','Kite at Rest',park,(5.318,20.671,.764),(.273,-1,.536),2.74,lens=54,fstop=5.,skip=['Theo-Picnic','Sun-Parasol'],hide='^Hazelnut-Squirrel')
stamp(39,'花园拱廊','Garden Gate',park,(13.5,1.56,1.578),(.422,-1,.364),5.697,lens=60,fstop=3.32)
stamp(40,'藏一颗榛子','A Hazelnut',park,(3.9,22.51,.245),(.35,-1,.509),.987,lens=55,fstop=3.54)


# Juniper Line. Morning cans, an exchange on the platform, the evening mail.
mil='J:Morning-Milk'
even='J:Evening-Post'
conductor='J:Last-Bell'
def train(i,title,en,k,at,eye,width,frame=1,**opts):
    stamp(i,title,en,k,at,eye,width,frame=frame,**opts)
train(41,'杜松小站','Juniper Halt',mil,(13.51,8.04,3.299),(5.912,-17,6.204),12.591,99,skip=['Shade-tree','Postbox', 'Semaphore','Tea-House','Parcel-Office'])
train(42,'松木号','Pine Engine',mil,(16.66,3.048,1.146),(4.017,-6.518,2.629),4.548,4,skip=['Postbox','Semaphore'],lens=63,fstop=5.92)
train(43,'准点钟声','Station Clock',mil,(13.52,8.822,5.864),(4.327,-10,2.774),4.776,78,lens=64,fstop=3.69)
train(44,'第一桶鲜奶','Milk Run',mil,(10.612,3.029,.886),(-4,-10,4.26),4.052,1,lens=53,fstop=5.09,skip=['Shade-tree','Bollard'])
train(45,'检票提灯','Signal Lantern',mil,(14.617,4.805,1.207),(2.167,-9.198,2.516),2.79,68,lens=58,fstop=3.78)
train(46,'旧皮箱','Travel Trunk',mil,(16.801,5.431,.973),(4.088,-10,3.581),2.16,92,lens=61,fstop=3.35)
train(47,'核对时刻','The Timetable',mil,(11.82,4.889,1.086),(-3.953,-8.599,3.178),2.463,102,lens=59,fstop=3.9)
train(48,'把信带走','Letter for Home',even,(16.069,1.2,.72),(.693,-1,.31),2.433,100,lens=48,fstop=2.98)
train(49,'弯道慢行','Round the Bend',mil,(20.989,5.036,1.091),(8.98,-6.785,7.233),12.484,55,skip=['Shade-tree','Bollard','Street-lamp'])
train(50,'暮色邮车','Evening Mail',even,(20.72,13.993,1.665),(12.011,-6.916,4.156),8.322,1,dusk=.98,ex=1.018,skip=['Shade-tree','Semaphore','Bollard','Street-lamp','Park-bench'])

# Down at Bellwater. An ordinary shift and a handful of small things that make it work.
roll='F:Roll-Call'
shift='F:Through-Shift'
stamp(61,'车库点名','Roll Call',roll,(9.58,7.651,5.041),(-3.281,-22.028,8.86),26.862,skip=['Shade-tree'])
stamp(62,'清晨第一车','First Out',roll,(9.04,2.937,1.451),(-1,-.6,.446),7.381,lens=55,fstop=4.57,skip=['Hydrant','Call-box','Bollard','Shade-tree'])
stamp(63,'多绕一圈','One Last Coil',roll,(12.022,2.91,.918),(.595,-6.93,2.172),3.939,lens=54,fstop=4.49,skip=['Air-set','Line-pack'])
stamp(64,'路边的红帽','Little Red Cap',roll,(5.336,1.81,.53),(-.37,-1,.324),1.608,lens=57,fstop=2.91)
stamp(65,'下水前','Ready to Launch',roll,(19.353,7.394,.426),(-.852,-1,.723),3.876,lens=43,fstop=4.79,skip=['Bollard','Winder','Engine-Hall','Line-pack','Ridge-Runner'])
stamp(66,'穿过码头','Quay Patrol',shift,(13.886,2.28,1.164),(.452,-1,.386),6.799,lens=59,fstop=4.48,skip=['Call-box','Shade-tree','Fence'])
stamp(67,'带上水泵','Portable Pump',roll,(17.067,4.603,.329),(-.673,-1,.41),1.339,lens=54,fstop=4.12,skip=['Stow-case'])
stamp(68,'晾晒水带','Drying Lines',roll,(20.322,22.913,2.679),(-.59,1,.37),8.366,lens=46,fstop=3.01,skip=['Shade-tree'])
stamp(69,'街角呼叫','Street Call',shift,(16.748,-1.75,.925),(.343,-1,.26),2.76,lens=54,fstop=3.31)
stamp(70,'塔上晚班','Watch at Dusk',roll,(3.032,8.996,9.432),(-.965,-1,.471),10.12,lens=59,fstop=3.41,dusk=.98,ex=.799)

# The workshop and the trip around the block.
loop='W:Test-Loop'
hire='W:Hire-Row'
stamp(71,'早班车行','The Cycle Shop',loop,(13.563,22.418,2.801),(8.33,-17.376,8.813),14.116,skip=['Shade-tree','Route-Club','Colour-Lab','Route-post'])
stamp(72,'叮铃一声','Ring Once',loop,(11.752,19.458,.893),(1.658,-5.341,1.97),3.621,lens=68,fstop=5.08,skip=['Floor-pump','Open-sign','Hoop-bench','Route-post','Flower-tub'])
stamp(73,'晾漆的车架','Fresh Paint',loop,(10.393,7.025,1.008),(-.379,1,.493),3.282,lens=45,fstop=3.61,skip=['Loop-gate','Bollard','Colour-Lab','Route-post','Path-lamp'])
stamp(74,'沿岸送货','Cargo Run',loop,(15.917,3.794,.619),(-.68,-.878,.295),3.321,lens=63,fstop=4.24,skip=['Garden-bed','Shade-tree','Route-post','Colour-Lab'])
stamp(75,'小小看守','The Keeper',loop,(16.877,19.491,.153),(.358,-1,.353),.782,lens=56,fstop=3.99,skip=['Paint-cart'])
stamp(76,'渡口租车','Bikes for Hire',loop,(3.044,12.01,2.261),(1,-.457,.349),11.231,lens=52,fstop=3.01,skip=['Shade-tree','Route-Club','Colour-Lab'])
stamp(77,'随时补气','Pump It Up',loop,(13.518,19.368,.453),(-.25,-1,.393),1.367,lens=54,fstop=3.96)
stamp(78,'选一辆吧','Choose a Ride',hire,(17.913,7.509,.557),(.437,-1,.721),4.249,lens=62,fstop=3.64,skip=['Shade-tree','Route-post','Cycle-shelter','Bollard','Ferry-Hire','Delivery-trailer','Keeper','Deckhand'],samples=34)
stamp(79,'下个路口','Which Way',loop,(16.658,13.217,1.375),(.318,-1,.439),3.92,lens=52,fstop=3.6)
stamp(80,'收车时分','All Parked',loop,(3.146,5.981,1.382),(.265,-1,.251),7.738,lens=57,fstop=3.32,dusk=.984,ex=1.107,skip=['Shade-tree','Route-post'])


# Neighbours. Follow a letter round the shops and into the Green.
stamp(81,'送件上门','Special Delivery','L:Parcel-Post',(5.058,-1.175,.927),(.03,-1,.287),3.127,lens=63,fstop=3.93,skip=['Letter-Pillar'])
stamp(82,'面包出炉','Fresh Loaves','L:Mill-and-Oven',(5.368,-1.456,.963),(.099,-1,.324),3.539,lens=68,fstop=4.63)
stamp(83,'选哪一卷','Matching Thread','L:Needle-and-Thread',(5.532,-1.083,.958),(.228,-1,.425),3.193,lens=61,fstop=3.95,skip=['Window-Cat'])
stamp(84,'看这里','Hold Still','L:Silverlight-Studio',(5.94,4.379,1.201),(.61,-1,.382),5.236,lens=42,fstop=5,hide=r'Silverlight \| (Front|Walls|Glass|Woodwork|Roof|Doors)',skip=['Studio-Flood','Plate-Stand','Portrait-Reflector'])
stamp(85,'旅馆迎客','The Porter',inn,(5.654,-1.318,.987),(.512,-1,.246),2.931,lens=64,fstop=4.38)
stamp(86,'牵着一片天','String of Skies',park,(9.786,7.903,1.49),(-.548,-1,.216),4.191,lens=53,fstop=3.46,skip=['Bunting-6m','Promenade-Lamp','Shell-Fountain','Lina-Sundae','Celia-Painter'])
stamp(87,'陪你散步','Walking Together',park,(14.884,7.202,.93),(-.614,-1,.476),3.02,lens=57,fstop=3.87,skip=['Bunting-6m','Promenade-Lamp'])
stamp(88,'午后读书','A Quiet Chapter',park,(4.612,13.94,1.047),(.437,-1,.316),3.032,lens=62,fstop=4.12,skip=['Dovecote','Park-Bin','Quay-Gull','Theo-Picnic'])
stamp(89,'在公园写生','Painting Outdoors',park,(18.09,4.483,.942),(1,-.476,.282),2.766,lens=58,fstop=3.45,skip=['Shell-Fountain','Bunting-6m','Joy-Walker','Shop-Spaniel','Promenade-Lamp','Lina-Sundae','Bo-Balloons','Lewis-Reader'])
stamp(90,'乐队起拍','On the Downbeat',park,(13.661,12.067,1.441),(-.345,-1,.225),3.939,lens=29,fstop=5.77,dusk=.52,ex=.538,fill=3.678,skip=['Bunting-6m','Promenade-Lamp'])

# A route through the three levels of Beacon Hill, ending with the whole island.
# Bearings are relative to each building's actual seaward orientation.
from math import radians,sin,cos,tan
gallery={int(n[:3]):(n,t,r,m,M) for n,t,r,m,M,*_ in load(atlas)['roots']if n[:3].isdigit()}
def beacon(i,title,en,unit,offset,el,span,level=.50,night=False,**opts):
    n,t,r,m,M=gallery[unit]
    a=radians(r+offset)
    pt=(t[0],t[1],t[2]+(M[2]-t[2])*level)
    eye=(sin(a),-cos(a),tan(radians(el)))
    stamp(i,title,en,atlas,pt,eye,span,frame=2 if night else 1,feature=n,**opts)
beacon(91,'蔓越莓海峡','Cranberry Sound',2,15,23,26.791,lens=63,fstop=3.4)
beacon(92,'无花果栈桥','Fig Pier',12,32,28,25.636,lens=61,fstop=3.72)
beacon(93,'黑白山岬','Barber Cape',1,44,28,42.981,lens=56,fstop=3.3)
beacon(94,'镇上钟塔','Town Clock',86,24,24,23.518,lens=56,fstop=3.5)
beacon(95,'红仓库','Red Warehouse',13,20,24,24.63,lens=59,fstop=3.12)
beacon(96,'燕子落脚处','Swallow Pier',19,19,31,25.821,lens=64,fstop=2.95)
beacon(97,'琥珀灯架','Amber Keys',47,16,21,36.814,lens=60,fstop=3.43)
beacon(98,'薄荷海滩','Peppermint Strand',95,-37,19,31.598,night=True,ex=.31,lens=58,fstop=3.95)
beacon(99,'第一盏引航灯','First Light',16,30,19,10.916,.814,True,lens=66,ex=.36,fstop=2.81)
stamp(100,'百灯归湾','The Lights of Home',atlas,(0,11,26),(9,-508,553),442.,frame=2,ex=1.044)

