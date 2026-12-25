from form import *
src='Poppy Tile Clayred Roof Brick Cherry Vermilion Sea Bottle Peacock Hull Verdigris Aqua Ocean'.split()
def linear(hexcode):return [round(c*65535) for c in tint(hexcode)]
def paint(name,colors):
 entries=colors.split()
 assert len(src)==len(entries)
 return dict(name=name,chip=[entries[1],entries[7]],map=[] if name=='Bellwater' else [[linear(P[k]),linear(v)] for k,v in zip(src,entries)])
paints=[
 paint('Bellwater',' '.join(P[c] for c in src)),
 paint('North Sea','397E98 2C7295 1F5074 193D59 275875 254560 49A7B9 C5673B 8C3928 91432B 324C61 985538 CE7445 9B452D'),
 paint('Marigold','F1AE23 E2A036 C78217 9B4B1C B77527 99532C F19523 2D5054 1C3545 284056 234150 4B7875 699677 34595F'),
 paint('Sloe','B45C71 994862 7D384F 622F45 994465 773A5E B75B6F 5F705A 344B44 475B49 364C49 779073 8FB186 57776A'),
 paint('Sea glass','46968C 4E9587 316F70 23525B 3A747A 244B51 69ABA0 2C5067 213649 2A4057 314A62 527583 779AA7 366175')]
(W/'paint.json').write_text(json.dumps(paints))
