"""Alternate story angles. Keep all production scene files intact."""
from stories import *
def shoot(key,angle,t=None,name=None,small=False):
    s=loadshoot(key)
    c=bpy.data.objects[angle]
    if angle=='Two-pairs':
        # A straight view through the shop window. Both cats are looking at us.
        aim=cm((-9.9,-31,31.5));v=V3((.012,-1,.018)).normalized()
        c.location=aim+v*(74*c.data.lens/3600.)
        c.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler()
        c.data.dof.focus_distance=v.dot(c.location-cm((-10,-32,30)))
        c.data.dof.aperture_fstop=5.
    s.camera=c
    s.frame_set(c['Frame'] if t is None else 1+t)
    w=896 if small else 2880
    s.render.resolution_x=w
    s.render.resolution_y=round(w/c['Aspect'])
    dest=ST/('drafts' if small else 'posters')/(key+'-'+(name or angle)+'.png')
    photo(dest,11 if small else 58)
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:]
    for key,angle,t,name in [('Window','Two-pairs',4,'All-quiet'),('Sunbeam','Before-work',None,None),('Parcel','Box-seat',None,None),('Reading','First-sentence',None,None),('Laundry','Pajamas',None,None)]:
        if len(args)==1 or key in args:shoot(key,angle,t,name,args[0]=='proof')
