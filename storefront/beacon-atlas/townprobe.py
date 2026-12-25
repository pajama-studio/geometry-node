from town import *
a=json.loads((W/'map.json').read_text());city(a,True);citylight()
for n,ta,dl,span,w in [('east-jetty',(67,-97,7),(51,-86,47),98,909),('roof',(-67,87,62),(18,-106,47),98,909),('arrival',(0,-27,5),(16,-154,85),87,901),('West-street',(-70,-42,17),(123,149,59),99,901),('isle',(10,3,19),(271,-496,309),445,1300),('horizon',(8,5,19),(-92,-497,249),431,1300),('rear',(-2,7,25),(169,430,352),456,1050)]:
 camera(ta,dl,span,w,round(w*.69));render(n,7)
