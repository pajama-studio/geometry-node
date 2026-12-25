from report import *
for e in data('assets'):
 if not e['tot'][0,0] or 'Lighthouses/'in e['source']:continue
 print(Path(e['source']).name,int(e['tot'][0,0]))
