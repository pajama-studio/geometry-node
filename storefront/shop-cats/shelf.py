"""Re-open every exported object, render its actual preview and build a native asset shelf."""
from portraits import *
categories={
 'Bakehouse':'Tea-mug Serving-board Country-loaf Counter-bell Flour-tin Croissant Cake-stand Pastry-bag',
 'Cat corner':'Shipping-box Felt-mouse Ball-of-yarn Kibble-bowl Round-bed Catnip-trout Scratching-post Produce-carton',
 'Record shop':'Turntable Long-play Monitor Stereo-amp Album-jacket Record-bin Studio-stool',
 'Bookshop':'Sprig Library-book Reading-lamp Book-crate Open-book',
 'Set pieces':'Reading-mat Cafe-window Bread-counter Studio-floor'}
ordered=[v for q in categories.values() for v in q.split(' ')]
assert sorted(ordered)==sorted(ASSETS) and len(ordered)==32
SHELF=K/'Props'
def path(key):return SHELF/'GLB'/(key+'.glb')
def renderpath(key):return W/'art'/('lib-'+key+'.png')
def single(key):
    fresh();model=asset(key)
    o=model.item(col('Object'),rough=ASSETS[key][1])
    row=inspect(o,model);assert not row['zero'] and not row['intersections'] and not row['free'],(key,row)
    assert abs(row['minMM'][2])<.012,(key,row)
    export_glb(path(key),[o],None)
    d=glb_header(path(key));assert 'COLOR_0' in d['meshes'][0]['primitives'][0]['attributes'],key
    fresh();bpy.ops.import_scene.gltf(filepath=str(path(key)),merge_vertices=False)
    objs=[q for q in ctx.scene.objects if q.type=='MESH'];assert len(objs)==1
    ob=objs[0]
    assert ob.location.length<1e-5 and len(ob.data.color_attributes)
    xyz=deformed(ob)*1000
    assert np.allclose(xyz.min(0),row['minMM'],atol=.01) and np.allclose(xyz.max(0),row['maxMM'],atol=.01),key
    assert len(ob.data.loop_triangles)==row['triangles']
    row.update(file=path(key).relative_to(K).as_posix(),name=key,title=ASSETS[key][0],verticesLoaded=len(xyz),verified=True)
    put(W/'props'/(key+'.json'),row)
    lights(False,target=(0,0,.17))
    paper('e9dcc6')
    if max(row['maxMM'])>570:
     for q in ctx.scene.objects:
      if q.type=='LIGHT':q.location*=1.98;q.data.energy*=3.75;q.data.size*=1.9
    fit(objs,(.623,-1,1.06 if key in ('Studio-floor','Reading-mat','Album-jacket','Long-play','Open-book','Turntable') else .495),.114,480,448)
    photo(renderpath(key),12)
def shelf():
    s=fresh();s.name='Shop Cats | 32 props';table=[];y=0;allobs=[]
    for category,names in categories.items():
      c=col(category);pieces=[];x=0;thickness=0
      for key in names.split(' '):
       model=asset(key);a,b=model.bounds();thickness=max(thickness,b[1]-a[1]);pieces.append([key,model,a,b]);x+=b[0]-a[0]+10
      cur=-(x-10)/2
      for key,g,a,b in pieces:
       loc=(cur-a[0],y-a[1],0);cur+=b[0]-a[0]+10
       ob=g.item(c,loc,rough=ASSETS[key][1]);allobs.append(ob)
       ob.asset_mark();ob.asset_data.description=ASSETS[key][0]+' | Floor-level origin'
       ob.asset_data.author='Pajama Miniatures'
       for tag in ['Shop Cats',category]:ob.asset_data.tags.new(tag)
       with ctx.temp_override(id=ob):
        assert bpy.ops.ed.lib_id_load_custom_preview(filepath=str(renderpath(key)))=={'FINISHED'}
       row=json.loads((W/'props'/(key+'.json')).read_text());row['group']=category
       table.append(row)
      y+=thickness+18.34
    lights(False,target=(0,y*.00422,.25))
    for ob in ctx.scene.objects:
      if ob.type=='LIGHT':ob.location*=4.28;ob.data.energy*=22;ob.data.size*=4
    span=fit(allobs,(.36,-1,1.52),.07,1836,1214)
    c=s.camera;v=c.rotation_euler.to_matrix()@V3((0,0,1))
    s.render.film_transparent=False;tint('ebdccc',.6)
    save(SHELF/'Shop-Fittings.blend',center=(0,y*.00453,.06),view=(.136,-1,1.83),distance=span*1.23)
    put(W/'props.json',table)
    fresh();bpy.ops.wm.open_mainfile(filepath=str(SHELF/'Shop-Fittings.blend'),load_ui=False,use_scripts=False)
    obs=[q for q in ctx.scene.objects if q.type=='MESH']
    assert len(obs)==32 and all(q.asset_data and q.preview and q.preview.image_size[0]>0 for q in obs)
    print('ASSET SHELF',len(obs),'with saved preview images.',flush=True)
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 if 'one' in args:
   for key in args[1:] or ordered:single(key)
 if 'all' in args:
   for key in ordered:single(key)
 if 'library' in args or 'all' in args:shelf()

