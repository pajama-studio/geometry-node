"""Motion guide for the wastepaper. Local space is in cm."""
from story_stage import *
def guide(key=72,r=2.85,cy=-26.66):
    st=Studio('Guide',80)
    rt,obs=st.play(key,11,0,0)
    ob=obs['Torso'];faces=[q.vertices[:]for q in ob.data.loop_triangles]
    stats={}
    for t in list(range(14,37))+list(range(41,64)):
        st.s.frame_set(t+1);sgn=1 if t<=36 else -1
        v=data_world(ob);tree=BVHTree.FromPolygons(v.tolist(),faces,all_triangles=True)
        def where(y):
            def d(x):return tree.find_nearest((sgn*x,y,r))[3]-r
            x=-8;last=x;z=0
            for i in range(35):
               z=d(x)
               if z<.0002:break
               x+=max(.004,z)
               if x>16:return '-'
            return round(x,2) if z<.001 else '-'
        a=v[(v[:,0]*sgn>0)&(v[:,1]<-10)&(v[:,2]<12)]
        b=a[a[:,2]<a[:,2].min()+.29]
        print(t,round(a[:,1].min(),2),np.round(b.mean(0),2),*[where(u) for u in [-24,-25,-26,-27,-28,-29,-30]])
if __name__=='__main__':guide()

