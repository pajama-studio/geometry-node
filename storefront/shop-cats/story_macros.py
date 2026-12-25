"""Synchronized close angles to make small prop contacts legible on phones."""
from stories import *
angles={
 'Breakfast':(('Ding',(-21.41,-24.51,7.7),(1.05,-1,.164),37.8,(-19.1,-27.,7.14),5.82),60,100,[69,82,92,99]),
 'Play':(('Swat',(-5.11,-21.6,7.04),(-.19,-1,.304),34.8,(-6.16,-22.94,5.51),6.74),10,80,[12,25,53,79]),
 'Laundry':(('One-paw',(-21.74,-19.4,6.21),(.206,-1,.275),29.6,(-21.5,-19.6,2.55),7.12),4,70,[8,22,36,57])
}
def runmacro(key,proof):
    (angle,at,towards,span,focus,aperture),first,stop,tests=angles[key]
    s=loadshoot(key)
    s.camera=c=bpy.data.objects[angle]
    cam=c.data
    v=V3(towards).normalized()
    c.location=cm(at)+v*(span*cam.lens/3600.)
    c.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler()
    cam.dof.focus_distance=v.dot(c.location-cm(focus))
    cam.dof.aperture_fstop=aperture
    w=560 if proof else 960
    s.render.resolution_x=w;s.render.resolution_y=w*5//8
    s.render.use_persistent_data=True
    folder=ST/('proof-up' if proof else 'macro')/key
    folder.mkdir(parents=True,exist_ok=True)
    for t in (tests if proof else range(first,stop)):
        s.frame_set(t+1)
        f=folder/f'{t-first:04d}.png'
        if proof or not f.exists():photo(f,9 if proof else 16)
if __name__=='__main__':
    args=sys.argv[sys.argv.index('--')+1:]
    for key in args[1:]or angles:runmacro(key,args[0]=='proof')
