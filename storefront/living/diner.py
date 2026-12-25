"""Midnight Diner · after the last train, the tiny kitchen still works."""
from enamel import *
DESCRIPTOR=dict(id='LW04',name='Midnight Diner',price=3,tagline='The last train has gone. Supper is on.',subtitle='25 animated kitchen miniatures',levels=2,step=1.78,groups=['The noodle counter','Behind the grill','Under the lid','Something sweet','At your service'])
BOOK="""Extra noodles|Lacquered chopsticks pull a wavy tangle out of a bowl of pork and egg ramen.
Flour dust|A crank turns the paired steel rollers while a sheet of dough feeds forward and back.
Three dips|A counterweighted wire strainer dips noodles in the stock pot three times.
Clear broth|A ceramic broth urn opens its tap. A thin stream fills the waiting cup.
Half moons|A hinged dumpling press folds down over an uncrimped crescent.
Last skewers|Three differently loaded bamboo skewers turn over the charcoal trough.
Paper bellows|A woven fan pivots behind a charcoal stove as the embers brighten.
Red bean fish|A book of iron moulds opens on a warm fish-shaped cake.
Rolled omelette|A pair of rails rolls a golden omelette down the square pan and back.
Six at a time|Six octopus fritters turn in sequence over a blue griddle.
Steam tower|A wicker lid lifts off a two-tier basket of pleated buns.
Golden shrimp|A lift basket brings a pair of battered prawns out of the fryer.
Winter pot|A divided hotpot turns seaweed, mushrooms and lotus root past a resting ladle.
The rice keeper|A spring latch tips the lid back on a round pot of rice.
Water for tea|An iron kettle tips in a cradle over a waiting cup.
First green|A whisk sweeps a figure eight through the tea.
Night shift|A siphon coffee maker moves its dark brew between two glass chambers.
Strawberry snow|A handwheel feeds ice into a shaver over a hill of strawberry ice.
Last slice|A turntable brings cream cakes past a serving hatch with one space empty.
Melon float|A soda machine opens the green nozzle and lifts a scoop on the rising drink.
Order up|A shutter changes the order token as a spring-loaded bell rings.
Platform two|A tiny wooden tram glides two plates along the counter.
Noren|Split entrance curtains lift aside. A ceramic bell tilts overhead.
Table upstairs|A chain wheel raises a tray through two levels of a narrow service lift.
Good night|Sliding shutters part to reveal a packed supper with a tied paper sleeve."""
STORIES=[tuple(s.split('|'))for s in BOOK.splitlines()]
INDEX=[(i+1,i//5,entry)for i,entry in enumerate(STORIES)]
def build(i,story,level):
 from importlib import import_module
 group,code=[('bowls','noodle'),('grill','char'),('steam','basket'),('sweets','dessert'),('supper','hatch')][(i-1)//5]
 b=Enamel('Diner'+str(i).zfill(3),level,clip=slug(story[0]))
 getattr(import_module(group),code)(b,(i-1)%5)
 return b

