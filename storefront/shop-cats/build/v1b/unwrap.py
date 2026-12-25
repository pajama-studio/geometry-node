"""Stable shared charts for editable UV colour. Split a cage quad only if cut by a UV seam."""
from studio import *
import hashlib
SIZE=1024
H=950
MAJOR=('Head','Torso','Tail','Bib')
def graph(g):
    # Use consistent input winding for parameterisation. Keep vertex order.
    mesh=bpy.data.meshes.new('Charts')
    mesh.from_pydata(g.v,[],g.f)
    bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(mesh);bm.free();mesh.update()
    tris=np.array([q.vertices[:] for q in mesh.loop_triangles],np.int32)
    faces=[tuple(q.vertices[:]) for q in mesh.polygons]
    ix=[[] for f in faces]
    for j,t in enumerate(mesh.loop_triangles):ix[t.polygon_index].append(j)
    bpy.data.meshes.remove(mesh)
    return tris,faces,ix
def bary(t):
    # Cached sample correspondence in texel centres.
    a,b,c=t[:,0,:],t[:,1,:],t[:,2,:]
    px0=np.floor(t.min(axis=1)).astype(np.int32);px1=np.ceil(t.max(axis=1)).astype(np.int32);sizes=np.maximum(px1-px0,1)
    ns=sizes[:,0]*sizes[:,1];i=np.arange(len(t)).repeat(ns)
    offsets=np.arange(len(i))-np.repeat(np.cumsum(ns)-ns,ns)
    X=px0[i,0]+offsets%sizes[i,0];Y=px0[i,1]+offsets//sizes[i,0]
    d=b-a;e=c-a
    det=d[:,0]*e[:,1]-d[:,1]*e[:,0]
    rx=X+.5-a[i,0];ry=Y+.5-a[i,1]
    inv=1/np.where(np.abs(det)>1e-10,det,1e-10)
    m=(rx*e[i,1]-ry*e[i,0])*inv[i]
    n=(ry*d[i,0]-rx*d[i,1])*inv[i]
    o=1-m-n;keep=(m>=-.0001)&(n>=-.0001)&(o>=-.0001)
    return i[keep].astype(np.int32),np.column_stack((o,m,n))[keep].astype(np.float32),(Y[keep]*SIZE+X[keep]).astype(np.int32)
def make():
    sys.path.insert(0,str(W/'atlas'));import xatlas
    p=profile(1);fresh()
    gs=[g for g in character(p) if g.name in MAJOR];graphs=[graph(g) for g in gs]
    at=xatlas.Atlas()
    for g,(tris,faces,ix) in zip(gs,graphs):
      scale=1.16 if g.name=='Head' else 1
      at.add_mesh(np.ascontiguousarray(np.array(g.v,dtype=np.float32)*scale),tris.astype(np.uint32))
    opts=xatlas.PackOptions();opts.padding=8;opts.resolution=1136;opts.bilinear=True;opts.rotate_charts=True
    co=xatlas.ChartOptions();co.max_iterations=3;co.fix_winding=True
    at.generate(chart_options=co,pack_options=opts)
    print('Atlas',at.width,at.height,at.chart_count,at.utilization,flush=True)
    d={};occ=np.zeros((H,SIZE),bool)
    for ii,(g,(tris,faces,ix)) in enumerate(zip(gs,graphs)):
      vm,idx,uv=at[ii]
      tex=np.array([8,8])+uv*np.array([SIZE-16,H-16])
      tr=vm[idx].astype(np.int32);coords=tex[idx]
      assert np.all(np.sort(tr,axis=1)==np.sort(tris,axis=1))
      uvrows=[];ff=[];cuts=0
      for face,ts in zip(faces,ix):
       a={}
       for k in ts:
        for i,u in zip(tr[k],idx[k]):a.setdefault(i,set()).add(u)
       if len(ts)==1 or all(len(e)==1 for e in a.values()):
        ff.append(face);uvrows.extend(tex[next(iter(a[i]))] for i in face)
       else:
        cuts+=1
        for i in ts:ff.append(tuple(tr[i]));uvrows.extend(coords[i])
      uvs=np.array(uvrows,dtype=np.float32)/SIZE
      put(W/'cache'/(g.name+'.json'),[list(map(int,t)) for t in ff])
      i,m,pix=bary(coords);idxs=tr[i]
      print(g.name,'coverage',len(i),'cuts',cuts,'overlap',np.sum(occ.ravel()[pix]),'min/max',np.min(pix),np.max(pix),flush=True)
      occ.ravel()[pix]=1
      d[g.name+'uv']=uvs;d[g.name+'at']=idxs;d[g.name+'mix']=m;d[g.name+'px']=pix
    # Extend island colours inside the reserved margins for linear filtering and mips.
    orig=np.where(occ,np.arange(H*SIZE).reshape(H,SIZE),-1)
    for _ in range(12):
     check=orig.copy()
     for j,k in [(1,0),(-1,0),(0,-1),(0,1),(1,-1),(1,1),(-1,1),(-1,-1)]:
      q=np.roll(check,(j,k),(0,1));use=(q!=-1)&(orig==-1)
      orig[use]=q[use]
    to=np.where(~occ.ravel()&(orig.ravel()!=-1))[0];d['to']=to.astype(np.int32);d['from']=orig.ravel()[to].astype(np.int32)
    np.savez(W/'cache'/'layout.npz',**d)
if __name__=='__main__':make()

