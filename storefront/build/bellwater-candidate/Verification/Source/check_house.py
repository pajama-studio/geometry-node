"""Inspect surfaces, disassembly and the vehicle swept area on a native or imported copy."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from houses import *
from shells import *
def probes(key,items,verbose=False):
    items=list(items);h=HOUSES[key]
    main=Audit(items)
    if verbose:
        print(key,'support groups',len(main.groups),main.issues,flush=True)
        print('  fits',[(a,b) for (a,b) in main.hits if (a.startswith('Room') or b.startswith('Room')) and 'Floor' not in a+b],flush=True)
    top=main.gather(lambda k,m:k.startswith('Roof'))
    floor=main.gather(lambda k,m:k=='Floor and foundation')
    pane=main.gather(lambda k,m:k=='Glazing')
    wallt=main.gather(lambda k,m:not k.startswith(('Room','Roof','Glazing')))
    equip=main.gather(lambda k,m:k.startswith('Room'))
    rows={}
    for label,skip in [('open',('Roof',)),('unfurnished',('Room',)),('shell',('Room','Roof'))]:
        g=Audit((k,m,t) for k,m,t in items if not k.startswith(skip))
        rows[label]=[len(g.groups),g.issues,g.disconnected[:4]]
        if verbose and (len(g.groups)>1 or g.issues):print(label,rows[label])
    count=0;missing=[];step=[]
    for x in np.arange(.685,h.w-.684,.0621):
        for y in np.arange(.685,h.d-.684,.0632):
            p=(x,y,1.13)
            r=top.ray_cast(p,(0,0,1),20)[0]
            if r is None or r.z<h.h-1.2:missing.append((round(x,3),round(y,3)))
            d=floor.ray_cast(p,(0,0,-1),2)[0]
            if d is None or d.z<Z-.006 or d.z>Z+.005:step.append((x,y,getattr(d,'z',-10)))
            count+=1
    if verbose:print('   Floor/roof',count,len(missing),missing[:3],len(step),step[:3],flush=True)
    view=[];error=[];gates=[]
    for i,(u,v,a,L) in enumerate(walls(h)):
        m=pose(u,v,0,a);rot=m.to_3x3()
        for x,w,z0,z1,kind,n in slots(h,i):
            if n:
                good=0;behind=0
                for k in range(n):
                    for hh in [.243,.811]:
                        start=m@Vector((x+w*((k+.46)/n-.5),0,z0+(z1-z0)*hh))
                        dire=rot@Vector((0,1,0))
                        glass=pane.ray_cast(start,dire,.812)[0]
                        through=wallt.ray_cast(start,dire,.8)[0]
                        if glass is None or through is not None:error.append((i,x,k,hh,at(through) if through else None))
                        else:good+=1
                        if equip.ray_cast(start,dire*1.0,20)[0]:behind+=1
                view.append([SIDENAMES[i],x,good,behind])
            elif kind in ('bay','open'):
                lo=[];hi=[];ceilings=[]
                for f in [.072,.12,.159,.331,.392,.45,.53,.61,.679,.784,1.12]:
                    for z in np.arange(.172,z1-.03,.0899):
                        start=m@Vector((x,f,z))
                        for s,l in [(-1,lo),(1,hi)]:
                            hit=wallt.ray_cast(start,rot@Vector((s,0,0)),w*.6)[0]
                            if hit:l.append((hit-start).length)
                    for xx in np.linspace(-w*.447,w*.447,22):
                        r=wallt.ray_cast(m@Vector((x+xx,f,.1)),(0,0,1),9)[0]
                        if r:ceilings.append(r.z-Z)
                gates.append([kind,SIDENAMES[i],x,round(min(lo)+min(hi),6),round(min(ceilings),6)])
    if verbose:print('   window misses',len(error),error[:3],'gates',gates,flush=True)
    return dict(layer_sets=rows,roof_samples=count,missing_roof=len(missing),missing_floor=len(step),glazing=view,misses=error,gates=gates)
if __name__=='__main__':
    for key in HOUSES:
        clean()
        probes(key,list(rawdata(anchored(building(Builder(),key),key))),True)
