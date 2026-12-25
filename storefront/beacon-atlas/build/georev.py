from pathlib import Path
def patch(n,changes):
 p=Path(n+'.py');s=p.read_text()
 for a,b in changes:
  assert a in s
  s=s.replace(a,b)
 p.write_text(s)
patch('shore',[('(0,0,-2.96),(451,348,5.73)','(0,19,-2.96),(451,386,5.73)'),('(0,0,-1.075),(450.84,347.85,2.15)','(0,19,-1.075),(450.84,385.85,2.15)')])
patch('terrain',[
 ('(170,91),(145,104),(130,130),(105,128),(92,139),(64,132),(29,149),(4,146),(-7,155),(-27,132),(-65,145),(-88,141),(-126,130),(-150,107),(-144,94),(-169,89)','(170,91),(155,109),(159,134),(136,150),(127,174),(115,175),(97,168),(81,181),(65,174),(40,179),(17,163),(4,150),(-13,153),(-39,172),(-65,185),(-81,194),(-104,186),(-113,174),(-128,169),(-148,157),(-151,145),(-160,127),(-173,116),(-169,89)'),
 ('range(102)','range(119)'),
 ('[210,162,-2.8],[-210,162,-2.8]','[210,202,-2.8],[-210,202,-2.8]'),
 ('h=np.where(land,aim*gr,-.78-np.minimum(1.485,sd*.323))', '''# Broader northern headlands break into grass terraces and short ledges.
 deep=sd/(sd+rd*.783)
 crest=np.clip((y-103)/26,0,1)
 terraces=.82*deep+.18*(np.sin(deep*pi/2)**3)+.054*np.sin(deep*6*pi+.012*x)*np.sin(deep*pi)
 gr=(1-crest)*gr+crest*terraces
 h=np.where(land,aim*gr,-.78-np.minimum(1.485,sd*.323))''')])
patch('ecology',[('range(329)','range(379)'),('uniform(-106,145)','uniform(-106,181)'),('range(1611)','range(1811)'),('uniform(-101,139)','uniform(-101,173)'),('uniform(-111,146)','uniform(-111,185)'),('uniform(-75,145)','uniform(-75,175)'),('if 1.02<slope<2.991:','if 1.136<slope<2.796 and (y<113 or rng.random()<.22):')])
patch('life',[('rng.uniform(-157,159)','rng.uniform(-157,199)')])

