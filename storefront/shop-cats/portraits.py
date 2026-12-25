"""Portraits used in the contact sheets, browser and printed catalogue."""
from stage import *
REST=[(1,0,.77),(8,36,.86),(5,26,-.51),(2,13,.638),(9,46,.62),(1,42,1.081),(5,55,.52),(7,15,.61),(11,33,.74),(4,42,-.625)]
def paper(color='f1e2cc',z=0):
    c=col('Photography')
    m=bpy.data.meshes.new('Sweep')
    m.from_pydata([(-20,-20,z),(20,-20,z),(20,20,z),(-20,20,z)],[],[(0,1,2,3)])
    m.materials.append(material('Paper',color));return new(c,'Paper',m)
def portrait(p,size=512,n=11):
    root,obs=openfile(K/'Blender'/(p.label+'.blend'))
    k,t,u=REST[(p.j+p.f*3)%10]
    switch(root,k,t)
    angle=(p.turn*u,-1,.248+.057*cos(p.ph))
    paper('efdfcc')
    scale=fit(obs,angle,.09,size,size)
    photo(W/'thumbs'/(p.code+'.png'),n)
    put(W/'portraits'/(p.code+'.json'),dict(id=p.code,action=CLIPS[k][0],frame=t+1,angle=angle,spanM=scale))
if __name__=='__main__':
 a=sys.argv[sys.argv.index('--')+1:]
 for i in range(int(a[0]),int(a[1])+1):portrait(profile(i))

