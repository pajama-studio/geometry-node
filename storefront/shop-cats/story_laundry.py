"""The last load. The two linen tops spring back as the paws lift."""
from story_stage import *
def cloth(o,tone):
    # The relief is an actual rib stitch at garment scale, per object.
    m=material('Brushed cotton / '+tone,tone,.87)
    nt=m.node_tree;shader=nt.nodes.get('Principled BSDF');shader.inputs['Sheen Weight'].default_value=.39
    tex=nt.nodes.new('ShaderNodeTexCoord');w=nt.nodes.new('ShaderNodeTexWave');w.wave_type='BANDS';w.bands_direction='X'
    w.inputs['Scale'].default_value=128.;w.inputs['Distortion'].default_value=.0
    bump=nt.nodes.new('ShaderNodeBump');bump.inputs['Distance'].default_value=.00025;bump.inputs['Strength'].default_value=.19
    nt.links.new(tex.outputs['Object'],w.inputs['Vector']);nt.links.new(w.outputs['Fac'],bump.inputs['Height'])
    nt.links.new(bump.outputs[0],shader.inputs['Normal']);o.data.materials[0]=m
def fold(st,ref,p,x,y,angle,z,pigment,stripe,tone):
    tr=tcpt(x,y,angle)
    g=Model('Folded sleep shirt')
    g.cube('Fold',pigment,(0,0,-4.83),(36.55,49.44,3.66),1.66,corner=3.17,q=6)
    g.cube('Roll',tone,(0,-.56,-2.78),(35.66,48.85,3.86),1.73,corner=3.02,q=6)
    for j in [-1,1]:
        g.cube('Sleeve',pigment,(j*17.,.08,-3.95),(4.86,45.1,5.01),2.2,aim(z=j*1.25),q=6)
        g.cube('Cuff',tone,(j*17.,-17.28,-3.72),(4.94,8.73,5.63),1.76,aim(z=j*1.25),q=6)
        g.loop('Welt',stripe,(j*17.,-15.17,-3.72),(2.482,2.82),.138,aim(x=90),seg=36,tube=8)
    g.cube('Placket',tone,(0,-1.56,-.13),(2.22,45.27,.56),.233,q=4)
    g.cube('Binding',stripe,(-1.135,-1.65,.093),(.244,44.81,.18),.087,q=3)
    for k in range(6):
        y1=-21.51+7.53*k
        g.lathe('Button',milk,(0,y1,0),[(.113,.721),(.227,.814),(.422,.777),(.475,.677),(.427,.518)],seg=26)
        for j in [-1,1]:g.pod('Stitch',tone,(j*.206,y1,.418),(.113,.102,.071),seg=10,bands=8)
    g.cube('Pocket',tone,(11.46,-15.11,-.026),(7.63,9.361,.255),.127,corner=1.066,q=6)
    g.cube('Binding',stripe,(11.46,-11.54,.074),(7.624,.352,.197),.095)
    g.badge('Star',gold,(11.46,-15.314,.077),star(5,1.938,.466),.121)
    for k in range(12):
        g.cube('Stitch',stripe,(8.45+k*.553,-19.369,.114),(.332,.114,.116),.056,q=1)
    for j in [-1,1]:
        g.cord('Collar',tone,[(j*10.25,21.96,-1.39),(j*8.42,20.12,.27),(j*6.625,18.62,1.42),(j*3.54,16.73,.91),(j*.17,15.61,.362)],(.838,.693),(1,0,0))
        g.cord('Collar piping',stripe,[(j*10.25,21.96,-1.24),(j*8.42,20.12,1.01),(j*6.625,18.61,2.159),(j*3.54,16.73,1.664),(j*.17,15.61,.956)],.17,(1,0,0))
    for k in range(1):
        g.cube('Front piping',stripe,(0,-24.69,-4.14),(31.41,.414,.21),.103)
    for j in [-1,1]:
        g.cord('Hem',stripe,[(j*t,-24.695+.22*sin(.183*t),-1.91-.087*sin(.243*t))for t in np.linspace(.1,15.1,32)],.139,(0,1,0))
    h=g.item(st.fg,(x,y,z),angle,.85)
    # Top panel. Keep a flat load-bearing area at z = 0 and round off the outer seam.
    fabric=Model('Quilted shirt | '+p.name)
    nx,ny=75,97
    with fabric.piece('Panel',pigment):
        rows=[]
        for j in range(ny):
            v=2*j/(ny-1)-1
            row=[]
            for i in range(nx):
                u=2*i/(nx-1)-1
                xx=17.9*u*(1.-.083*abs(v)**13*abs(u)**9);yy=24.9*v*(1.-.074*abs(u)**11*abs(v)**10)
                taper=max(0,(abs(u)-.837)/.163,(abs(v)-.838)/.162)
                zz=-.005-1.199*taper**2.8-.118*taper*(sin(yy*1.34)+cos(xx*1.9))
                row.append((xx,yy,zz))
            rows.append(fabric.ring(row))
        for j in range(1,ny):
            for i in range(nx-1):fabric.f.append((rows[j-1][i],rows[j-1][i+1],rows[j][i+1],rows[j][i]))
        perimeter=rows[0]+[r[-1] for r in rows[1:]]+rows[-1][-2::-1]+[r[0]for r in rows[-2:0:-1]]
        last=perimeter
        for q,d in [(1.003,-1.81),(.978,-2.64),(.946,-2.911)]:
            end=fabric.ring([(fabric.v[i][0]*q,fabric.v[i][1]*q,d)for i in perimeter])
            fabric.join(last,end);last=end
        fabric.cap(last)
    o=fabric.item(st.fg,(x,y,z),angle,.85);cloth(o,pigment)
    base=o.shape_key_add(name='Folded linen',from_mix=False)
    for side in [-1,1]:
        k=o.shape_key_add(name='Loft'+lr(side),from_mix=False)
        for i in range(nx*ny):
            u,v,w=fabric.v[i]
            gain=exp(-(((u-4.92*side)/2.684)**4+((v+14.74*p.L)/4.27)**4))
            k.data[i].co.z+=gain*.00621
        vals=[]
        for t in range(1,st.s.frame_end+1):
            st.s.frame_set(t)
            coords=deformed(ref)*100
            sel=coords[(coords[:,0]*side>0)&(coords[:,1]<-4.)]
            low=max(0.,float(np.min(sel[:,2])))
            k.value=min(1,low/.79)
            k.keyframe_insert(data_path='value',frame=t);vals.append([t,round(low,5),round(k.value,4)])
        put(ST/'qa'/(p.name+'-loft'+lr(side)+'.json'),vals)
    return h,o
def nightlamp(st,x,y,z):
    g=Model('Ribbed bedside light')
    g.lathe('Foot','70482e',(0,0,0),[(0,8.1),(.46,8.42),(1.65,8.07),(2.43,6.62),(2.58,4.63)],seg=46)
    g.lathe('Stand','bd8548',(0,0,0),[(1.82,2.3),(3.21,2.01),(3.76,1.221),(22.9,1.21),(23.22,2.61)],seg=32)
    h=Model('Pleated shade')
    with h.piece('Pleats','ffd286'):
        rows=[]
        for r,a in [(14.,20.66),(8.9,41.),(8.6,40.92),(13.62,20.66)]:
            rows.append(h.ring([((r+(-1)**i*.38)*sin(i*tau/96),(r+(-1)**i*.38)*cos(i*tau/96),a) for i in range(96)]))
        for u,v in zip(rows,rows[1:]+rows[:1]):h.join(u,v)
    for r,a in [(14.,20.66),(8.76,41)]:g.loop('Tape','cd7641',(0,0,a),r,.498,seg=56)
    for j in range(3):g.cord('Wire',brass,[(0,0,21.),(14*sin(j*tau/3),14*cos(j*tau/3),20.62)],.11,(0,0,1),seg=7)
    g.item(st.stage,(x,y,z),0,.44)
    shade=h.item(st.stage,(x,y,z))
    m=material('Night light','feb865',.9)
    bs=m.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Emission Color'].default_value=(*rgb('ffb654'),1);bs.inputs['Emission Strength'].default_value=3.5
    shade.data.materials[0]=m
    st.light('Bedside glow',(x,y,z+22),(0,0,0),5.76,5.38,'ffbb68',kind='POINT')
def laundry():
    st=Studio('Laundry',90,.072,'6973b0',-.76)
    a=19;d=-17
    one,co=st.play(98,7,-26.4,-6.,0,a,at=2)
    two,cb=st.play(65,7,26.37,5.,0,d,at=21,speed=1.012)
    fold(st,co['Torso'],profile(98),-26.4,-6.,a,0,'376974','ffedcf','345f67')
    fold(st,cb['Torso'],profile(65),26.37,5.,d,0,'93474b','ffe1aa','833b46')
    st.line('Bedspread','4b627a',(0,5.1,-12.42),(134,111,11.52),5.6)
    for j in [-1,1]:
        g=Model('Pillow');g.pod('Cotton','b7bda8' if j==-1 else 'aeb399',(0,0,0),(35.8,11.,21.5),aim(x=-17,y=j*7,z=j*4),power=.46,seg=40,bands=30)
        g.item(st.stage,(j*36.4,48.48,-6.66-g.bounds()[0][2]))
    st.line('Night wall','26334c',(0,94.,16.),(321.,6.,167.),.3)
    st.line('Headboard','754230',(0,72.,13.),(268,6.871,102.),1.31)
    st.line('Nightstand','8a5037',(-86,-3.,-28.),(38.,58.,43.58),2.1)
    nightlamp(st,-80.9,2.,-6.21)
    st.light('Left lamp',(-60,2.,42.),(-23,-7,17),13.,33,'ffb15e',39)
    st.light('Moon',(46.,39.,60.),(9,-9,20),13.5,27,'92c4ff',36)
    st.light('Sheet',(27.,-68.,36.),(6.,1.,17),7.45,57,'ffdcb6',32)
    st.light('Fill',(-40,-83.,46.),(-10,-16,20),4.13,51,'bdcfff',52)
    st.shot('Laundry',(.6,-6.,15.26),(.105,-1,.302),117.6,1.61,73.,4.92,(1.,-13.,15.),22)
    st.shot('Pajamas',(-3.,-7.,13.2),(-.123,-1,.645),119.,1.48,70.,5.83,(1.,-13,12),36)
    st.shot('Together',(-15.,-6.,14.6),(.154,-1,.28),154.,1.787,79.,3.93,(.0,-12,13.),21)
    st.shot('One-paw',(-24.,-15.,17.3),(-.19,-1,.231),55.,1.019,75.,4.92,(-20,-20.,10.),22,group='detail')
    st.shot('Two-paws',(-2.,-12.,11.5),(.071,-1,.325),94.,1.497,82.,4.63,(-1.,-14,6.),36,group='detail')
    st.mark(Fresh_laundry=0,One_pair_of_paws=10,Another_pair=29,Nodding_off=43,Lights_out=90)
    return st.done()
