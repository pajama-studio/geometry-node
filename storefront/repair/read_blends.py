import bpy,sys,os,zipfile,numpy as np,hashlib,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from archive import files,R,W
stage='before'
if '--' in sys.argv:
    stage='after'
    files={s.split('=',1)[0]:Path(s.split('=',1)[1]) for s in sys.argv[sys.argv.index('--')+1:]}
for key,src in files.items():
    report={}
    with zipfile.ZipFile(src) as pack:
        path=W/f'{stage}-{key}-verify-tmp.blend'
        for n in sorted(pack.namelist()):
            if not n.endswith('.blend'):continue
            try:
                data=pack.read(n)
                path.write_bytes(data)
                r=bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
                assert 'FINISHED' in r
                warnings=[]
                for mat in bpy.data.materials:
                    if mat.use_nodes and not mat.node_tree:warnings.append(f'{mat.name}: missing node tree')
                for lib in bpy.data.libraries:
                    if not Path(bpy.path.abspath(lib.filepath)).is_file():warnings.append(f'{lib.name}: missing external library')
                for image in bpy.data.images:
                    if image.source=='FILE' and not image.packed_file and image.filepath and not Path(bpy.path.abspath(image.filepath)).is_file():warnings.append(f'{image.name}: missing external image')
                for me in bpy.data.meshes:
                    vs=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',vs)
                    if not np.isfinite(vs).all():warnings.append(f'{me.name}: invalid coordinate')
                report[n]=dict(sha256=hashlib.sha256(data).hexdigest(),objects=len(bpy.data.objects),meshes=len(bpy.data.meshes),scenes=[s.name for s in bpy.data.scenes],warnings=warnings,links=len(bpy.data.libraries),materials=len(bpy.data.materials),opened=True)
                print('READ',key,n,len(bpy.data.objects),len(warnings),flush=True)
            except Exception as ex:
                report[n]=dict(opened=False,error=str(ex))
                print('FAIL',key,n,ex,flush=True)
            finally:
                if path.exists():path.unlink()
    (R/'Reports'/f'{stage}-{key}-reopen.json').write_text(json.dumps(report,indent=1))
    print('DONE',key,len(report),flush=True)
