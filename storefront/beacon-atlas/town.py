from shore import *
from studio import *
def city(a,detail=True):
 clean();assetgroups={}
 def group(k):
  if k not in assetgroups:assetgroups[k]=col(k)
  return assetgroups[k]
 sites=sorted(a['lots'],key=lambda p:p['id'])
 models=catalog()
 for site,d in zip(sites,models):
  assert site['id']==d.id
  b=make(d)
  g=group('01 | '+site['district'])
  obj=install(b,g,site['anchor'],site['rot'])
  reflect(obj,{'District':site['street'],'Site':d.code})
 for k,m,p,o in scenery(a):install(m,group('02 | '+k),p,o)
 if detail:
  from life import life
  cache={}
  for tag,(k,m,p,o) in enumerate(life(a)):
   install(m,group('03 | '+k),p,o,tag=m.name+' %04d'%tag,cache=cache)
def citylight():
 g=studio((0,0,19),(131,-491,359),480,base=-6.017,paper='Paper',w=1620,h=1080,lightsize=297)
 s=ctx.scene
 s.cycles.max_bounces=4;s.cycles.diffuse_bounces=2
 return g
def town_test(plus=False):
 a=json.loads((W/'map.json').read_text());city(a,plus);citylight()
 for n,ta,dl,span,ww,hh in [('whole',(0,0,19),(95,-488,392),539,1560,1060),('north',(0,0,19),(0,0,570),482,1450,1000),('prow',(-80,-40,10),(38,-141,89),112,1050,700)]:
  camera(ta,dl,span,ww,hh);render(('city-' if plus else 'rough-')+n,4)
if __name__=='__main__':town_test('detail' in sys.argv)
