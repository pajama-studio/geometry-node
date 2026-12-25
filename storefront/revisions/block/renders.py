import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from compose import *
shots={}
def shot(key,scene,cam,x,y,samples,hide=(),sun=None):
    shots[key]=(scene,cam,x,y,samples,hide,sun)
A='Block-A';B='Block-B'
bird=((13.5,13.5,1.104),(-28,-38,37),66.399)
shot('01-Block-A',A,bird,2400,1700,29)
shot('02-Boat-corner',A,((3.301,3.313,3.722),(-14,-15,6.5),14.759),1860,1395,29)
shot('03-Ground-plan',A,top,1680,1680,20)
shot('04-Block-B',B,bird,2150,1536,23)
shot('22-Plan-B',B,top,1680,1680,19)
shot('05-Boat-Works',BOAT,housecam,1664,1456,31)
shot('06-Rear',BOAT,((2.99,3.041,3.781),(17,15,8),12.731),1530,1360,27,sun=(1,.632,1.51))
shot('07-East-side',BOAT,((2.91,2.846,3.71),(28,-3,5),11.997),1530,1360,25,sun=(1,-.3,1.674))
shot('08-Roof',BOAT,((2.987,2.995,4.047),(-5,-3,32),10.251),1530,1360,24)
shot('09-Lift-off',BOAT,((3.047,2.965,1.721),(-2,-4,25),9.88),1600,1500,29,('Roof','Lantern glass'))
shot('10-Workshop',BOAT,((3.039,3.101,1.653),(-10,-15,14),9.26),1812,1500,32,
     ('Roof','Lantern glass','Glass','Entrance','Frames display','Cutter display'))
shot('11-Lantern-curb',BOAT,((2.483,2.414,5.641),(-13,-16,8.34),4.551),1540,966,29)
shot('12-Courtyard',A,((13.5,13.5,1.289),(-7,-9,17.801),22.733),1736,1360,26)
for i,label in enumerate(('South','East','North','West')):
    p=sidepos(i,13.5,3.041)
    a=i*pi/2
    ca=(*p,5.041),(sin(a)*35,-cos(a)*35,3.54),36.347
    shot(f'{13+i}-{label}',A,ca,2048,1060,24,sun=(.53*cos(a)+sin(a),.53*sin(a)-cos(a),1.514))
shot('17-Houses','Modules',((.06,.1,2.81),(0,-21,17.95),34.232),2160,1650,25)
shot('18-Kit','Modules',((.06,-5.448,2.79),(0,-23,24),43.841),1980,1485,23)
shot('19-Props','Modules',((.006,-19.798,.942),(0,-24,13),32.588),2130,680,22)
shot('Cover-itch-1260x1000',A,((13.5,13.5,.557),(-31,-42,45.1),64.667),1260,1000,28)
shot('Cover-shop-1260x1000',A,((3.25,3.165,3.591),(-14,-15,7.3),13.214),1260,1000,25)
shot('20-Reverse',A,((13.5,13.5,1.671),(32,25,20.719),67.032),2100,1275,23,sun=(.716,1,1.493))
shot('21-Studio-floor',BOAT,((3.127,3.922,1.49),(-3,-13,8.351),5.913),1600,1264,23,
     ('Roof','Lantern glass','Glass','Entrance','Frames display','Cutter display'))
shot('23-Glass',BOAT,((5.512,3.092,2.134),(13,-5,2.97),5.175),1456,1092,34,sun=(.92,-.355,1.4))
shot('24-Rowhouse',HOUSES[5],((2.882,.099,4.691),(-8,-15,2.289),6.627),1440,1050,30)
shot('25-Display',BOAT,((4.098,.315,2.064),(-5,-15,3.86),4.756),1440,1050,34)
shot('26-Sail-loft',HOUSES[6],((3.031,3.12,5.872),(-9,-12,6.953),6.097),1440,1050,26)
shot('27-Ferry-Inn',HOUSES[2],((3,2.892,4.306),(-9,-18,6.816),14.887),1484,1340,23)
shot('28-Quayside-glass',A,((3.294,.212,1.941),(-1.306,-15,.931),6.211),1540,1100,31)
shot('29-Sailboat',A,((.276,4.15,1.774),(-17,-15.613,2.191),4.653),1496,1145,33)
shot('Ridge-detail',BOAT,((2.35,2.33,5.699),(-13,-16,8.34),3.62),1530,872,36)
for i in range(1,8):
    hide=('Roof','Lantern glass')
    if i in (1,2,5,7):
        shot(f'{38+i}-Upper',HOUSES[i],((3,3,5.201),(-5,-10,32),9.221),1344,1260,20,hide)
    shot(f'{45+i}-Ground',HOUSES[i],((3,3,3.71 if i in (1,2,5,7) else 2.59),(-4,-6,38 if i in (1,2,5,7) else 24),9.647),1280,1200,21,hide+('Upper room',))
shot('53-Through-glass',HOUSES[5],((2.69,.182,4.985),(-1,-15,3.811),5.193),1440,1050,26)
shot('54-Reading',HOUSES[5],((2.99,2.748,3.466),(-4,-18,9.19),10.937),1620,1161,26,('Roof','Street wall','Frontage','Glass'))
if __name__=='__main__':
    fast=os.environ.get('PROOF')
    keys=os.environ.get('SELECT','').split()
    target=sorted(shots,key=lambda k:(shots[k][0]!=HOUSES[5],shots[k][0]))
    current=''
    for name in target:
        if keys and not any(name.startswith(k) for k in keys):continue
        file,cam,x,y,samples,hidden,sun=shots[name]
        if current!=file:
            bpy.ops.wm.open_mainfile(filepath=str(D/(file+'.blend')))
            current=file
        for ob in ctx.scene.objects:
            if ob.type=='MESH':
                ob.hide_render=ob.get('layer') in hidden
                if name=='17-Houses' and ob.parent and ob.parent.get('category')!='Buildings':ob.hide_render=True
                if name=='19-Props' and ob.parent and ob.parent.get('category')=='Buildings':ob.hide_render=True
            elif ob.type=='LIGHT' and ob.data.type=='SUN':
                direct=Vector(sun or (-.624,-.9,1.444))
                ob.rotation_euler=(-direct).to_track_quat('-Z','Y').to_euler()
        samples=max(11,round(samples*(.58 if file in ('Modules',A,B) or int(name[:2] if name[:2].isdigit() else 1)>36 else .74)))
        if fast:
            y=round(y*732/x);x=732;samples=int(os.getenv("P_SAMPLES","6"))
        render(('proof-' if fast else '')+name,cam,x,y,samples)

