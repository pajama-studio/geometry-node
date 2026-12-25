"""Check the delivered GLB, with Blender-independent geometry in metres, Y up."""
from deliver import *
from bonds import FMT, run
from fit import gaps,send
from survey import local,pieces
from collections import Counter
def signed(v):
 p=np.asarray(v);q=np.roll(p,-1,axis=0)
 return float(np.sum((p[:,2]*q[:,0]-p[:,0]*q[:,2])*.5))
def clip(poly,i,val,sign):
 keep=[]
 for a,b in zip(poly,poly[1:]+poly[:1]):
  start=(a[i]-val)*sign>=0
  stop=(b[i]-val)*sign>=0
  if start:keep.append(a)
  if start!=stop:
   r=(val-a[i])/(b[i]-a[i])
   keep.append(a+(b-a)*r)
 return keep
def crop(v,axis):
 p=[a.astype(float)for a in v]
 for i,lo,hi in axis:
  if not p:return []
  p=clip(p,i,lo,1)
  p=clip(p,i,hi,-1)
 return p
def patches(v,axis):
 rows=np.full(len(v),True)
 for i,lo,hi in axis:
  rows&=(v[:,:,i].max(axis=1)>=lo-1e-7)&(v[:,:,i].min(axis=1)<=hi+1e-7)
 return [p for tri in v[rows] if len(p:=crop(tri,axis))>=3]
def patch_height(v,axis):
 faces=patches(v,axis)
 return max(p[1]for tri in faces for p in tri)
def footprint(geo,axis,value,sign):
 surfaces=geo[np.abs(geo[:,:,1]-value).max(axis=1)<1e-6]
 polys=patches(surfaces,axis)
 return sum(max(0,signed(row)*sign)for row in polys)
def flat_data(parts):
 batch=[]
 for idx,tri in enumerate(parts):
  g=np.empty(len(tri),dtype=FMT);g['object']=idx;g['v']=tri
  batch.append(g)
 return np.concatenate(batch)
def probe(geo,labels,k):
 r=local(k)
 groups=[];names=[]
 for name,part in r['parts'].items():
  v=np.asarray(part['v']).reshape(-1,3);v[:,1]+=TOP-r['lo'][1]
  groups.append(v[np.asarray(part['ix']).reshape(-1,3)])
  names.append(name)
 mesh=flat_data(groups);send(k,mesh)
 send(k+'Tail',mesh[mesh['object']==names.index('Tail')])
 body,tail=gaps([('withoutFlat',k,Z),('whole',k+'Tail',Z)])
 assert body[1]==tail[1]==0 and tail[0]>.045,(k,body,tail)
 paws={}
 v=np.asarray(r['parts']['Torso']['v']).reshape(-1,3)
 for bone,where in r['pivots'].items():
  if 'Paw'not in bone:continue
  chosen=v[np.linalg.norm(v[:,[0,2]]-np.asarray(where)[[0,2]],axis=1)<.062]
  low=chosen[np.argmin(chosen[:,1])]
  assert abs(low[0])<.14 and -.23<low[2]<.29 and abs(low[1]-r['lo'][1])<.001
  paws[bone]=dict(x=low[0],z=low[2],abovePlane=float(low[1]-r['lo'][1]))
 assert len(paws)==4
 return dict(clip=r['clip'],time=r['t'],support=paws,tailToModel=tail[0],bodyToNonFlat=body[0],nearest=labels[int(body[8])],part=names[int(body[9])])
def inspect():
 spec=build_model();receipt=run(spec,None,0,0,False,'solid')
 assert not any([receipt[k]for k in ('closedErrors','collapsed','self')])
 assert len(receipt['components'])==1
 desc=local('surfaces/Report')['rows'][0]
 assert desc['validator']==[0,0,0]
 assert desc['sourceSHA256']==hashlib.sha256((M/(NAME+'.glb')).read_bytes()).hexdigest()
 for k in ['zero','tiny','bitSame','bitOpposite','repeatedCorner','fullSame','fullOpposite','partialSame','partialOpposite','closeSame','closeOpposite']:assert not desc[k],(k,desc[k])
 geom=np.fromfile(W/'surfaces'/(desc['id']+'.flat'),dtype=FMT)
 labels=[x['name'].split(' / ')[-1]for x in json.loads((W/'surfaces'/desc['objectFile']).read_text())]
 by_name={k:geom[geom['object']==idx]['v']for idx,k in enumerate(labels)}
 assert set(by_name)==set(spec.layers)
 assert len(geom)==spec.ntri()
 v=geom['v'];lo=v.min(axis=(0,1));hi=v.max(axis=(0,1))
 assert np.max(np.abs(lo-[-.315,0,-.355]))<1.e-6 and np.max(np.abs(hi[[0,2]]-[.315,.355]))<1.e-6
 padzone=[(0,-.14,.14),(2,-.23,.29)]
 padcover=footprint(by_name['Cushion'],padzone,TOP,1)
 assert abs(padcover-.28*.52)<.0000002,padcover
 highest=patch_height(v,padzone)
 assert abs(highest-TOP)<.000001
 rear=patch_height(v,[(2,-.44,-.2)])
 assert rear<=.137
 send('whole',geom)
 flat=(geom['object']==labels.index('Cushion'))&(np.max(np.abs(v[:,:,1]-TOP),axis=1)<.000001)
 send('withoutFlat',geom[~flat])
 rest=[];thwart=bench()
 for part in pieces(local('skiff')):
  if part['mesh']==thwart['mesh']and part['sub']==thwart['sub']:continue
  rest.append(part)
 send('ship',flat_data([p['tri']for p in rest]))
 mount=float(thwart['hi'][1])
 distance=gaps([('ship','whole',(0.,mount,0.))])[0]
 assert not distance[1]and distance[0]>.004,distance
 bearing=footprint(by_name['TeakPan'],[(2,float(thwart['lo'][2]),float(thwart['hi'][2]))],0,-1)
 assert bearing>.1
 out=dict(units='metres',version=1,triangles=desc['faces'],sha256=desc['sourceSHA256'],bounds={'min':plain(lo),'max':plain(hi)},
  fit=dict(clearEachSide=float(.325-max(-lo[0],hi[0])),flatRectangleArea=padcover,highestInsidePawRectangle=highest,
    highestBetweenAftStations=rear,marginBelowAftLimit=.137-rear,contactAreaOnThwart=bearing,exactThwartHeight=mount,nominalHeight=.416,deckWithPad=mount+TOP,
    minClearanceExcludingSupport=distance[0],nearestBoatPart=rest[int(distance[8])]['mat'],
    thresholds='GLB plane clipped against X ±0.140 by Z -0.230 to +0.290. Rear band clipped at Z -0.44 to -0.20. Side allowance references a 0.65 m corridor.'),
  topology=dict(shells=len(receipt['solids']),connectedAssembly=True,sourceInvalidSolids=0,unintendedSelfContacts=0,collapsedFaces=0,fullOrPartialCoplanarOverlaps=0,
   nearCoplanarPairsWithinPoint2mm=0,validatorErrors=0,validatorWarnings=0,validatorInfos=0,interfaces='Seated collars, cushion, copper shanks, welt and wood rebates intentionally meet. Contact with the middle thwart is intended.'),
  picturedPoses=[probe(geom,labels,x)for x in ('seat','watch')])
 flight=local('courier-check')
 poses=[]
 for shot in flight['output']:
  a=shot['limits']
  assert a['minX'][0]>=-.14 and a['maxX'][1]<=.14 and a['minZ'][0]>=-.23 and a['maxZ'][1]<=.29
  assert a['tailLow'][0]+TOP-hi[1]>.028
  poses.append(dict(clip=shot['name'],samples=shot['count'],xTouch=[a['minX'][0],a['maxX'][1]],zTouch=[a['minZ'][0],a['maxZ'][1]],minTailHeightAbovePad=a['tailLow'][0],worstCaseVerticalTailGap=float(a['tailLow'][0]+TOP-hi[1]),rawLowY=a['h']))
 out['courier']=dict(poses=poses,poseCount=sum(s['samples']for s in poses),scale=flight['scale'],method='Pip. Authored animation samples at 24 fps with the lowest vertex aligned to the pad. Footprint includes lower-body vertices within 5 mm of contact. Tail gap conservatively subtracts the highest point anywhere on the seat. No simulation, game IK or network.',skiffSHA256=local('skiff')['sha256'])
 (W/'geometry.json').write_text(json.dumps(out,indent=2)+'\n')
 print('Actual mount',mount,'Clearance',distance[0],rest[int(distance[8])]['mat'],'bearing',bearing)
 print('Top',padcover,highest,'rear',rear,'poses',out['courier']['poseCount'])
 for view in out['picturedPoses']:print(view['clip'],view['tailToModel'],view['bodyToNonFlat'],view['nearest'])
if __name__=='__main__':inspect()
