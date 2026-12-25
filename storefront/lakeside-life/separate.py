"""Show three results of the actual GLB writer, with their imported materials."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from press import *
def photograph():
    folder=WORK/'Exports'
    trials=json.loads((folder/'Samples.json').read_text())['samples']
    for sample,label,camera_vector in [
        ('Download-Separated','Inn',(.702,-1.683,.817)),
        ('Raised-Palm-House','Glasshouse',(.691,-1.343,.849)),
        ('Raised-Needle-and-Thread','Tailor',(-.711,-1.348,.794)),
        ('Raised-Clockwater-Station','Railway',(.74,-1.534,.83))]:
        name='Levels-'+label
        if not requested('levels',name) or not need(name):continue
        clean()
        scene=trials[sample]
        assert scene['opts']['lift']==4.5
        glb=folder/(sample+'.glb')
        assert glb.stat().st_size==scene['bytes']
        assert bpy.ops.import_scene.gltf(filepath=str(glb),merge_vertices=False,import_shading='NORMALS')=={'FINISHED'}
        real=[o for o in ctx.scene.objects if 'll_code' in o]
        assert len(real)==scene['stats']['placed']
        ctx.view_layer.update()
        # The tested exports use different quarter-turns. Move only the camera.
        direction=Matrix.Rotation(radians(scene['opts'].get('turn',0)*90),3,'Z')@Vector(camera_vector)
        studio_for(real,direction,1850,1850,1.127,'WarmPaper')
        shot(name,s=26,exposure=-.05)
if __name__=='__main__':photograph()
