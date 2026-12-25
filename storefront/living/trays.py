"""Photograph the broken and exploded positions of each model."""
import runpy,sys,os,json
import camera9 as style
from prep import paths
d=runpy.run_path('studio-photo.py')
ids=os.environ.get('PIECES','')
m=json.loads((paths(9)[0]/'Verification'/'Index.json').read_text())
wanted=[r['id']for r in m['items']if not ids or str(r['id'])in ids.split(',')]
style.plates=lambda one:style.trays(one,wanted)
d['build'](9,['plates'])

