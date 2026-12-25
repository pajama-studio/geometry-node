"""Metre-based model export. Keep the support origin and the footprint clear."""
from saddle import *
from cloth import material,bitmap,uv
from survey import local,pieces
GROUPS={
 'TeakPan':'Teak','PortCheek':'Teak','StarboardCheek':'Teak',
 'Piping':'Piping','Cushion':'Cloth','Tie':'Tape','CopperPins':'Copper'}
PBR={'Teak':('Oiled teak',.536,0.),'Piping':('Ivory cord',.78,0.),'Cloth':('Lake canvas',.858,0.),
 'Tape':('Vermilion webbing',.775,0.),'Copper':('Peened copper',.345,.54)}
class DinghyExport(shop.Export):
 def texture(self,tag):
  if not hasattr(self,'maps'):self.maps={}
  if tag in self.maps:return self.maps[tag]
  raw=bitmap(tag)
  view=dict(buffer=0,byteOffset=len(self.bin),byteLength=len(raw))
  self.bin.extend(raw);self.bin.extend(bytes((-len(self.bin))%4))
  self.doc['bufferViews'].append(view)
  idx=len(self.maps)
  self.doc.setdefault('samplers',[dict(wrapS=10497,wrapT=10497,magFilter=9729,minFilter=9987)])
  self.doc.setdefault('images',[]).append(dict(name=tag,mimeType='image/png',bufferView=len(self.doc['bufferViews'])-1))
  self.doc.setdefault('textures',[]).append(dict(name=tag,sampler=0,source=idx))
  self.maps[tag]=idx
  return idx
 def material(self,tag):
  if tag not in self.mat_index:
   name,r,m=PBR[tag];self.mat_index[tag]=len(self.doc['materials'])
   pbr=dict(metallicFactor=m,roughnessFactor=r)
   if material(tag):pbr['baseColorTexture']=dict(index=self.texture(material(tag)))
   self.doc['materials'].append(dict(name=name,pbrMetallicRoughness=pbr))
  return self.mat_index[tag]
 def mesh(self,key):
  groups=shop.chunk(self.b.layers[key]);assert len(groups)==1
  points,normals,colors,ix,_=next(iter(groups.values()))
  attrs=dict(POSITION=self.field(points,3,bounds=True,target=34962),NORMAL=self.field(normals,3,target=34962),COLOR_0=self.field(colors,4,5123,norm=True,target=34962))
  if material(GROUPS[key]):
   uvs=[uv(key,plus(self.b.origins[key],(x,-z,y)))for x,y,z in points]
   attrs['TEXCOORD_0']=self.field(uvs,2,target=34962)
  rec=dict(attributes=attrs,indices=self.field(ix,1,5123,target=34963),material=self.material(GROUPS[key]))
  self.doc['meshes'].append(dict(name=key+'Geometry',primitives=[rec]))
  return len(self.doc['meshes'])-1
def bench():
 return next(p for p in pieces(local('skiff')) if p['mesh']==6 and p['sub']==1)
def plain(seq):return [round(float(x),8)or 0. for x in seq]
def write():
 obj=build_model()
 gltf=DinghyExport(obj).export(M/(NAME+'.glb'))
 seating=bench()
 info=dict(asset=NAME,revision=1,units='m',coordinates='GLB +Y up, +Z bow, +X port. Blender +Z up, -Y bow, +X port.',
           origin='Underside centre. Install directly on the middle thwart, replacing the temporary footboard.',
           bounds=dict(min=[-.315,0.,-.355],max=plain(gl([.315,-.355,max(z+obj.origins[n][2]for n,e in obj.layers.items()for x,y,z in e.v)]))),
           mounting=dict(boatReferenceHash=local('skiff')['sha256'],skiffScaleApplied=1.13,skiffRotationYApplied=-math.pi/2,
             translation=[0.,round(float(seating['hi'][1]),8),0.],rotationXYZ=[0.,0.,0.],scale=[1.,1.,1.],
             pawHeightOnBoat=round(float(seating['hi'][1])+TOP,8),
             nominalTranslation=[0.,.416,0.],nominalPawHeight=.538,
             note='Boat root coordinates after aligning the hull. Parent the seat alongside the aligned hull. Do not apply the hull transform twice. Use the nominal height for the runtime datum and the measured one for exact contact.'),
           paws=dict(y=TOP,x=[-.14,.14],z=[-.23,.29]),tail=dict(zoneZ=[-.44,-.20],maxHeight=.137,openDirection=[0,0,-1]),
           nodes={k:dict(parent=v['par'],local=plain(gl(v['p'])),rootSpace=plain(gl(obj.origins[k])),use=v['note'])for k,v in obj.nodes.items()},
           model=gltf)
 (M/'anchors.json').write_text(json.dumps(info,indent=2,ensure_ascii=True)+'\n')
 print('Export',gltf)
if __name__=='__main__':write()

