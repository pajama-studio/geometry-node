from photo import *
for i,(key,angle,left) in enumerate([('Boots',-82,-6.1),('Boots',-67,-6.1),('Boots',-52,-5.2),('Boots',-42,-4.2),('Boots',-32,-5.),('Boots',-32,3.71),('Boots',-42,-.38),('Boots',-52,2.7)]):
 pose=next(x for x in json.loads((W/(key+'-f8.json')).read_text())if x['deg']==angle)
 height=load_native(9)
 lights()
 place_cat('Pip',(0.,.008,height+FLOOR),.091)
 place_cat(key,pose['pos'],radians(angle))
 shot('pose'+str(i),(1.062,-.549,.295),(left,-7.82,2.342),1.15,1120,900,quick=True)

