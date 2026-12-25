"""Four viewpoints, two lighting setups and removable roof for a standalone demo."""
import sys,os,json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(root/'ferry'),str(root/'iso')]
import kiosk as k
import shoot as iso
iso.masters=k.D/'Sprites'
records=[]
for look in ['day','dusk']:
    obj=k.load()
    s=k.ctx.scene
    iso.gpu(s)
    s.render.use_persistent_data=True
    s.render.image_settings.file_format='PNG'
    s.render.image_settings.color_mode='RGBA'
    s.render.image_settings.color_depth='8'
    s.render.film_transparent=True
    s.render.resolution_percentage=100
    s.cycles.samples=40
    s.cycles.transparent_max_bounces=12
    for b in s.objects:
        if b.type=='MESH' and b.parent!=obj:b.hide_render=True
    if look=='dusk':iso.light(s,look)
    records+=iso.shoot(k.code,s,obj,look)
assert len(records)==16
(iso.masters/'index.json').write_text(json.dumps(records,indent=2))
