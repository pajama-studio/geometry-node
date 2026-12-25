from platforms import *
from factory import *
def tin(level,red):
 b=Engine('Carrier',level)
 c='EnamelRed' if red else 'BlueTin'
 b.lathe(Z,[(0,.169),(.0023,.179),(.006,.188),(.012,.195),(.024,.202),(.091,.202),(.095,.206),(.101,.209),(.132,.209),(.139,.203),(.149,.208),(.154,.207),(.161,.199),(.164,.192),(.164,.174),(.156,.169)],['Bronze','Brass','Bronze',c,c,'Wine'if red else'IronDark','Gold',c,c,'Gold','Gold','Brass','Brass','Gold','Gold'],seal=True)
 b.disc((0,0,.155),.171,.009,c,UP,bev=.003)
 # Miniature compass badge. The asymmetry makes the table rotation easy to read.
 b.sleeve((0,0,.158),.133,.139,.006,'PearlPaint',UP,.001)
 for i in range(4):
  with b.local(Z,yaw=90*i):
   b.rod2((.011,0,.16),(.112,0,.16),.0033,'HoneyGold'if i==0 else 'ShellPaint',.001)
   a=.044 if i==0 else .029
   b.chamfer((a,0,.159),(.068 if i==0 else .043,.022,.006),'Gold'if i==0 else'ShellPaint',.01,.0015)
 b.disc((0,0,.1595),.027,.008,'CopperTrim',UP,bev=.002)
 # A small enamel point sits just under the lid.
 b.chamfer((0,-.198,.061),(.068,.011,.019),'Brass',.005,.003)
 return b
def build():
 for level in(0,1):
  for red in (True,False):
   b=tin(level,red)
   name='RedTin' if red else 'BlueTin'
   emit(8,name+str(level),b)

