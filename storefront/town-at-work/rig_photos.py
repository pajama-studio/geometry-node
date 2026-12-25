"""Record camera coordinates of the supplied bones and custom shapes, projected over true renders."""
import sys,os,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from stills import *
def project(r):
    s=ctx.scene;c=s.camera
    width,height=s.render.resolution_x,s.render.resolution_y
    def xy(p):
        a=world_to_camera_view(s,c,r.matrix_world@p)
        return [round(a.x*width,1),round((1-a.y)*height,1)]
    joints={};controls={}
    for b in r.pose.bones:
        if b.bone.use_deform:
            joints[b.name]=[xy(b.head),xy(b.tail)]
        elif b.custom_shape:
            item=b.custom_shape
            verts=[xy(b.matrix@v.co)for v in item.data.vertices]
            controls[b.name]=[[verts[a],verts[b]]for a,b in [e.vertices for e in item.data.edges]]
    assert len(joints)==57 and len(controls)==11
    return dict(actor=r['tw_code'],width=width,height=height,joints=joints,controls=controls)
def photo(label,r,aim,delta,span,w,h,samples=23):
    camera(aim,delta,span,w,h);ctx.view_layer.update()
    data=project(r)
    (PICTURES/(label+'.json')).write_text(json.dumps(data))
    render(label,samples,PICTURES)
def shoot_rig():
    clean()
    r=newposer(6,31,(0,0,0),-14)
    studio((0,-.05,.936),(0,-8,1.26),2.22,-.0004,'Parchment',1100,1540,5.93)
    photo('Anatomy',r,(.131,-.081,.896),(0,-8,1.96),2.265,1180,1540,25)
    c=r.matrix_world@((r.pose.bones['Middle.01.L'].head+r.pose.bones['Hand.L'].tail)*.5)
    ctx.scene.objects['Paper floor'].hide_render=True
    bones=r.pose.bones
    forward=bones['Middle.02.L'].head-bones['Hand.L'].head
    axis=bones['Index.01.L'].head-bones['Little.01.L'].head
    direction=r.matrix_world.to_3x3()@forward.cross(axis).normalized()
    if direction.z<0:direction=-direction
    direction.normalize()
    photo('Free-hand',r,c,direction*6+Vector((0,-1.23,.331)),.391,1280,850,24)
    photo('Hand-reverse',r,c,-direction*6+Vector((0,-1.23,-.423)),.401,1280,850,22)
    if os.getenv('ONLY'):return
    clean()
    r=newposer(11,34,(0,0,0),0)
    studio((0,-.1,.93),(0,-8.4,1.23),2.3,-.0004,'Parchment',1100,1540,5.03)
    c=r.matrix_world@r.pose.bones['Carry'].head
    photo('Two-hands',r,c+Vector((0,0,.062)),(-3.86,-7.21,-.879),.899,1330,784,25)
    clean()
    r=newposer(6,23,(0,0,0),-11,'WALK')
    studio((0,-.08,.925),(0,-8.4,1.23),2.3,-.0004,'Parchment',1100,1540,5.63)
    photo('Stride',r,(.024,-.049,.375),(7.92,-3.58,1.64),1.235,1290,867,26)
    clean()
    r=newposer(21,46,(0,0,0),-13)
    studio((0,-.1,.924),(0,-8.4,1.23),2.3,-.0004,'Parchment',1100,1540,6.1)
    c=r.matrix_world@r.pose.bones['Hand.L'].tail
    photo('Stems',r,c+Vector((.029,-.055,.104)),(3.83,-6.491,2.206),.61,1460,1510,24)
    clean()
    r=newposer(96,30,(0,0,0),-11)
    studio((0,-.08,.95),(0,-8.13,1.39),2.3,-.0004,'Parchment',1100,1540,6.2)
    s=side(entries[95].hand)
    c=r.matrix_world@r.pose.bones['Hand'+s].tail
    photo('On-air',r,c+Vector((0,-.01,-.075)),(-3.682,-7.06,2.56),.613,1210,1243,29)
if __name__=='__main__':shoot_rig()

