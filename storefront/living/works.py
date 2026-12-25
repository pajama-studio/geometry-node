"""Clockwork. A mechanical toy tin line with a 2.4 m socket pitch and 0.86 m work surface."""
from factory import *
DESCRIPTOR=dict(id='LW08',name='Clockwork',price=5,tagline='Link the machines. Follow the tin.',subtitle='25 animated factory modules',levels=2,step=2.4,first=1,groups=['Power and motion','Moving the tins','The finishing room','Sorting and inspection','The last shift'])
BOOK="""The reduction train|An ivory driver turns a larger red wheel at half the speed.
The sliding yoke|An eccentric peg carries a slotted bar up and down between guides.
Leather and brass|A leather drive runs around two pulleys of unequal size.
The Maltese cross|A pin enters a slot, advances the wheel one step and disengages.
The flying weights|Two brass weights fly outward and draw the collar up its spindle.
The beltway|Individual treads travel over a pair of return drums.
Square it up|Opposing guides slide in to centre the work.
The turning table|A flush circular table spins each tin for inspection.
The high shelf|A scissor lift raises and lowers the casting.
The long brush|A horizontal polishing brush lowers to skim a lid.
The seal|A broad ram descends to press a maker’s mark.
Wax and polish|A soft rotary pad descends on a narrow spindle.
The air cabinet|A pair of shutters closes inside a painted drying cabinet.
The ribbon test|A small bobbin pays out tape while a measuring shoe crosses the lid.
The little hammer|A pivoted hammer taps the edge of the lid.
The colour switch|A sorting slide takes a tin to the matching side and brings it back.
The travelling scales|The pan dips while a needle swings across the scale.
The fork carriage|A rack and fork raise the work past a row of measuring marks.
The callipers|A brass measuring arm traces the diameter of a tin.
The inspection lamp|A lamp on a hinged arm swings across the line.
The counting wheel|An enamel finger turns beneath an array of brass tally marks.
The signal booth|An attendant swings a paddle to clear the next delivery.
The tea bell|A hinged striker taps the lip of a brass bell.
The pressure tank|A piston pumps air and a dial shows a pressure change.
The brass finch|A wind-up bird dips its beak to the tin and ruffles its tail."""
INDEX=[(j+1,j//5,tuple(line.split('|')))for j,line in enumerate(BOOK.splitlines())]
def build(i,story,level):
 from importlib import import_module
 b=Engine('Works'+str(i).zfill(3),level,clip=slug(story[0]));b.steps=96
 b.id=i
 module=import_module(['clockdrive','carriage','finishers','grading','shift'][(i-1)//5])
 module.assemble(b,(i-1)%5)
 return b
