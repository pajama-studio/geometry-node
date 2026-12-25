"""Deformation hierarchy, fitted influence envelopes and a two-link paw solver."""
from atelier import *
from collections import defaultdict
def rest(p):
    data={}
    def b(n,a,q,pa=None,grp='Trunk',z=(1,0,0)):
     data[n]=(V3(a),V3(q),pa,grp,V3(z))
    L=p.L;H=p.h
    b('Root',(0,0,0),(0,-12,0))
    b('Rump',(0,13.93*L,22.53*H),(0,.01,22.91*H),'Root')
    b('Spine',(0,.01,22.91*H),(0,-13.6*L,23.49*H),'Rump')
    b('Chest',(0,-13.6*L,23.49*H),(0,-16.58*L,23.48*H),'Spine')
    b('Neck',(0,-16.58*L,23.48*H),p.mid,'Chest')
    b('Head',p.mid,(0,p.mid[1]-8.3,p.mid[2]),'Neck','Expression')
    b('Tag',tag_base(p),tag_base(p)+V3((0,0,-2.6)),'Neck','Expression')
    for s in (-1,1):
     b('Ear'+lr(s),ear_base(p,s),ear_tips(p,s),'Head','Expression')
     v=eye_base(p,s)
     b('Blink'+lr(s),v,v+V3((0,0,1.89)),'Head','Expression')
     for rear in [False,True]:
      keys=joint_names(rear,s);chain=leg(p,s,rear)
      parent='Rump' if rear else 'Chest'
      for n,start,end in zip(keys,chain,chain[1:]):
       b(n,start,end,parent,('Rear' if rear else 'Front')+lr(s))
       parent=n
    for i in range(8):
     b('Tail.%02d'%(i+1),tail_path(p,i/8),tail_path(p,(i+1)/8),'Tail.%02d'%i if i else 'Rump','Tail')
    return data
def active(o):
    bpy.ops.object.select_all(action='DESELECT')
    ctx.view_layer.objects.active=o;o.select_set(True)
def make_arm(p,col):
    info=rest(p);arm=bpy.data.armatures.new(p.name+' | pose rig')
    root=new(col,p.name,arm);active(root)
    bpy.ops.object.mode_set(mode='EDIT')
    for n,(a,b,pa,grp,z) in info.items():
     j=arm.edit_bones.new(n);j.head=a*.01;j.tail=b*.01
     if pa:j.parent=arm.edit_bones[pa]
     j.align_roll(z);j.use_deform=True
    bpy.ops.object.mode_set(mode='OBJECT')
    for grp in dict.fromkeys(e[3] for e in info.values()):arm.collections.new(grp)
    for j in arm.bones:
     grp=info[j.name][3];arm.collections[grp].assign(j)
     j.color.palette='THEME04' if grp.endswith('.L') else 'THEME01' if grp.endswith('.R') else 'THEME09' if grp=='Tail' else 'THEME03'
    root.show_in_front=False;arm.display_type='STICK';arm.show_names=False
    root['Cat']=p.label;root['Kit']='Shop Cats';root['Family']=p.family;root['Body']=p.build
    root['Walk stride (m)']=round(0.18*p.L,8)
    return root
def linear(A,B,t):
    if t<=.00001:return {A:1}
    if t>=.99999:return {B:1}
    return {A:1.-t,B:t}
def combine(a,b,t):
    if t<=.00001:return a
    if t>=.99999:return b
    return {**{k:z*(1-t) for k,z in a.items()},**{k:z*t for k,z in b.items()}}
def torso_weights(p,point):
    x,y,z=point;x=100*x/p.w;y=100*y/p.L;z=100*z/p.h
    rear=y>0;s=1 if x>0 else -1;ax=abs(x)
    if y<-1:base=linear('Spine','Chest',S(-1,-13,y))
    else:base=linear('Spine','Rump',S(-1,13,y))
    on_leg=S(22.9,11.0,z)*S(.7,7.3,abs(y))*S(.45,3.92,ax)
    on_leg=max(on_leg,S(14.5,10.2,z))
    if on_leg<.0001:return base
    if rear:
      a,b,c,d=joint_names(True,s)
      if z>=10.4:limb=linear(a,b,S(15.93,11.09,z-.135*(y-10)))
      elif z>=5.12:limb=linear(b,c,S(9.55,5.63,z))
      else:limb=linear(c,d,S(4.41,2.43,z))
    else:
      a,b,c=joint_names(False,s)
      if z>=7.93:limb=linear(a,b,S(16.95,11.19,z))
      else:limb=linear(b,c,S(4.93,2.67,z))
    return combine(base,limb,on_leg)
def weights(p,o):
    key=o['Part']
    if key=='Torso':
     names=list(rest(p));m=np.zeros((len(o.data.vertices),len(names)),np.float32)
     for v in o.data.vertices:
      for b,w in torso_weights(p,v.co).items():m[v.index,names.index(b)]=w
     # Diffuse the envelopes in surface space. Never blend through the gap between the legs.
     ab=np.array([e.vertices[:] for e in o.data.edges],dtype=np.int32)
     a=ab.ravel();b=ab[:,::-1].ravel()
     counts=np.bincount(a)[:,None];w=np.array([.47*S(.021,.07,v.co.z) for v in o.data.vertices])[:,None]
     for _ in range(7):
      newm=np.zeros_like(m);np.add.at(newm,a,m[b])
      m+=(newm/counts-m)*w
     ids=np.argsort(-m,axis=1)[:,:4]
     return [{names[i]:m[j,i] for i in idrow if m[j,i]>1e-4} for j,idrow in enumerate(ids)]
    if key=='Tail':
     ts=[k/42 for k in range(43)]+[1.015,1.029,1.038];out=[]
     for v in o.data.vertices:
      u=ts[v.index//16]*8-.5
      j=min(6,max(0,int(u)))
      out.append(linear('Tail.%02d'%(j+1),'Tail.%02d'%(j+2),S(-.17,1.17,u-j)))
     return out
    if key=='Bib':
     return [linear('Chest','Neck',S(18.,23.,v.co.z*100/p.h)) for v in o.data.vertices]
    if key.startswith('Ear.'):
     return [linear('Head',key,S(-1.1,2.55,v.co.z*100-ear_base(p,1).z)) for v in o.data.vertices]
    key={'Eye.L':'Blink.L','Eye.R':'Blink.R','Whiskers':'Head','Muzzle':'Head','Collar':'Neck'}.get(key,key)
    return [{key:1}]*len(o.data.vertices)
def bind(p,objs):
    root=make_arm(p,objs[0].users_collection[0])
    for o in objs:
     sets=defaultdict(lambda:defaultdict(list))
     for i,d in enumerate(weights(p,o)):
      total=sum(d.values())
      counts={k:round(v*65536/total) for k,v in d.items() if v>1e-8}
      counts[max(counts,key=counts.get)]+=65536-sum(counts.values())
      for k,q in counts.items():
       if q:sets[k][q].append(i)
     for k,listings in sets.items():
      assert k in root.data.bones,k
      vg=o.vertex_groups.new(name=k)
      for q,indices in listings.items():vg.add(indices,q/65536.,'REPLACE')
     o.parent=root;mod=o.modifiers.new('Fitted skin','ARMATURE');mod.object=root;mod.use_vertex_groups=True
    ctx.view_layer.update();return root
ZERO=V3((0,0,0))
def move(t):return Matrix.Translation(t)
def rot(x=0,y=0,z=0):return Euler(tuple(radians(q) for q in (x,y,z)),'XYZ').to_matrix().to_4x4()
def affine(start,dest,r=None):
    return move(dest)@(r if r!=None else Matrix.Identity(4))@move(-V3(start))
def aim(u,v):return u.rotation_difference(v).to_matrix().to_4x4()
def two(A,B,C,x,z,pole):
    u=(B-A).length;v=(C-B).length
    ab=z-x;d=ab.length
    if d>u+v-.001:
      # Biologically mobile scapula. Keep the requested pad at its target.
      x=x+ab.normalized()*(d-u-v+.003);ab=z-x;d=ab.length
    e=ab.normalized();t=(u*u-v*v+d*d)/(2*d)
    extra=sqrt(max(.00001,u*u-t*t))
    q=(pole-e*pole.dot(e)).normalized()
    y=x+e*t+q*extra
    return x,y,z
def FKbind(root):
    out={}
    for b in root.data.bones:
     q=b.matrix_local.copy();q.translation*=100
     out[b.name]=(b.parent and b.parent.name,q,q.inverted())
    return out
def local(rests,mats):
    out={};inv={}
    for name,(parent,b,bi) in rests.items():
     q=mats[name]
     inv[name]=q.inverted()
     d=bi@inv[parent]@q@b if parent else bi@q@b
     d.translation*=.01
     out[name]=d
    return out
def pose(root,mats,rests=None):
    for k,m in local(rests or FKbind(root),mats).items():root.pose.bones[k].matrix_basis=m
    ctx.view_layer.update()

