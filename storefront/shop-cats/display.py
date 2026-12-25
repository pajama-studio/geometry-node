"""Neutral plinth, plus a low produce carton sized for a cat."""
from shopmodel import *
@item('Studio-floor','Edged timber platform')
def plinth(g):
 g.cube('Oak base',bark,(0,0,2.02),(139.06,119.06,4.04),1.18,corner=8.38,q=8)
 g.cube('Rebate',brass,(0,0,3.29),(139.496,119.496,.8),.216,corner=8.5,q=8)
 g.cube('Top',cream,(0,0,4.912),(140,120,2.176),.61,corner=8.5,q=8)
 for i in [-1,1]:
  for j in [-1,1]:
   g.pod('Inlay',oak,(63.38*i,53.38*j,5.987),(1.02,1.02,.055),seg=20,bands=8)
   g.pod('Pip',cream,(63.38*i,53.38*j,6.024),(.56,.56,.031),seg=18,bands=8)
@item('Produce-carton','Low fruit carton')
def fruitbox(g):
 base='d19353';card='e3b073'
 g.cube('Sheet',base,(0,0,.248),(30.98,46.97,.496),.123)
 for s in [-1,1]:
  g.cube('End flap',card,(0,23.3*s,2.642),(30.97,.524,5.284),.081)
  g.cube('Side',base,(15.25*s,0,2.642),(.552,46.849,5.284),.094)
  for r in [-1,1]:
   g.cube('Corner',card,(14.802*s,20.67*r,2.604),(.443,4.91,5.056),.112)
  g.cube('Band',pine,(0,23.572*s,2.653),(18.56,.081,3.71),.028)
  for i in range(-1,2):
   g.pod('Orange',honey,(i*4.19,23.607*s,2.385),(1.21,.129,1.2),seg=18,bands=10)
   g.pod('Leaf',lagoon,(i*4.19+.446,23.61*s,3.819),(.722,.13,.313),aim(y=-28),seg=14,bands=8)
  for j in range(5):g.pod('Mark',bark,(s*15.532,-17.16+j*.737,2.477),(.05,.076+.055*(j%2),1.41),power=.4,seg=12,bands=8)
