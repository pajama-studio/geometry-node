// Re-run the decoder. Attach known pigments, normals and finish to each triangle.
const fs=require('fs'),path=require('path'),zlib=require('zlib'),{pathToFileURL}=require('url'),T=require('three'),crypto=require('crypto')
const {MW,W}=process.env,root=MW+'/web/',reg=JSON.parse(fs.readFileSync(root+'library.json')).registry
const req=require('module').createRequire(MW+'/package.json'),{unpack}=require(W+'/snapshot-read.cjs')
const mode=process.argv[2]||'game'
const dir=mode==='game'?root+'public/':W+(mode==='planar'?'/planar/':mode==='restore'?'/reinstate/':'/depth-pass/')+''
if(mode!=='game')Object.assign(reg,JSON.parse(fs.readFileSync(dir+'registry-changes.json')))
const rows=fs.readFileSync(W+'/'+mode+'.jsonl','utf8').trim().split('\n').map(s=>JSON.parse(s))
const clamp=f=>Math.max(0,Math.min(255,Math.round(f*255)))
const rgb=x=>clamp(Math.sqrt(Math.max(0,x)))
const signs=x=>Math.min(255,Math.max(1,128+Math.round(x*127)))
function save(r,b,pos){
 const actual=fs.readFileSync(W+'/meshes/'+r.id+'.flat')
 const pts=new Float32Array(actual.buffer,actual.byteOffset,actual.byteLength/4)
 if(b.length!==r.faces*30 || pos.length!==r.faces*9)throw Error('invalid length')
 let error=0
 for(let i=0;i<pos.length;i++)error=Math.max(error,Math.abs(pts[i+(i/9|0)]-pos[i]))
 if(error>2e-5)throw Error(r.source+' coordinate mismatch '+error)
 fs.writeFileSync(W+'/colors/'+r.id+'.paint',b)
}
async function run(){
 fs.mkdirSync(W+'/colors',{recursive:true})
 global.self=global
 const GLTFLoader=(await import(pathToFileURL(require.resolve('three/examples/jsm/loaders/GLTFLoader.js')))).GLTFLoader
 const decoder=(await import(pathToFileURL(req.resolve('meshoptimizer/decoder')))).MeshoptDecoder
 await decoder.ready
 const loader=new GLTFLoader().setMeshoptDecoder(decoder)
 loader.register(()=>({name:'Audit',loadTexture(){return Promise.resolve(new T.Texture())}}))
 let last,geo
 for(let r of rows){
  if(r.level.startsWith('Motion'))continue
  const points=new Float32Array(r.faces*9),b=Buffer.alloc(r.faces*30)
  const bytes=fs.readFileSync(fs.existsSync(dir+r.source)?dir+r.source:root+'public/'+r.source)
  if(crypto.createHash('sha256').update(bytes).digest('hex')!==r.sha256)throw Error('packet changed '+r.source)
  const raw=zlib.gunzipSync(bytes),arr=raw.buffer.slice(raw.byteOffset,raw.byteOffset+raw.byteLength)
  if(r.level!=='Native'){
   if(!geo||last!==r.source)geo=await unpack(reg[r.aliases[0]],arr)
   last=r.source
   const ix=r.level==='Far'?geo.far:geo.near
   for(let i=0;i<ix.length;i++){
    const v=ix[i]
    for(let j=0;j<3;j++){
     points[i*3+j]=geo.pos[v*3+j]
     b[i*10+j]=rgb(geo.color[v*3+j])
     b[i*10+j+7]=128+geo.normal[v*3+j]
    }
    for(let j=0;j<4;j++)b[i*10+j+3]=geo.finish[v*4+j]
   }
  }else{
   const gltf=await loader.parseAsync(arr,''),scene=gltf.scene
   scene.updateMatrixWorld(true)
   const v=new T.Vector3(),n=new T.Vector3()
   let cursor=0
   scene.traverse(node=>{
    if(!node.isMesh||!node.visible)return
    if(node.isSkinnedMesh)node.skeleton.update()
    const g=node.geometry,ix=g.index?.array,L=(ix?.length??g.attributes.position.count),m=node.material
    for(let i=0;i<(node.isInstancedMesh?node.count:1);i++){
     const mat=node.matrixWorld.clone()
     if(node.isInstancedMesh){let tr=new T.Matrix4();node.getMatrixAt(i,tr);mat.multiply(tr)}
     const norm=new T.Matrix3().getNormalMatrix(mat)
     const order=mat.determinant()<0?[0,2,1]:[0,1,2]
     const col=m.color.clone(),tint=g.attributes.color,C=new T.Color()
     for(let q=0;q<L;q++){
      const slot=(q/3|0)*3+order[q%3],id=ix?ix[slot]:slot
      node.getVertexPosition(id,v);v.applyMatrix4(mat);v.toArray(points,cursor*3)
      C.copy(col)
      if(tint)C.multiply(new T.Color().fromBufferAttribute(tint,id))
      if(g.attributes.normal)n.fromBufferAttribute(g.attributes.normal,id).applyNormalMatrix(norm)
      const p=cursor*10
      b[p]=rgb(C.r);b[p+1]=rgb(C.g);b[p+2]=rgb(C.b);b[p+3]=255;b[p+4]=clamp(m.roughness??.8)
      b[p+5]=clamp((m.emissiveIntensity||0)*Math.max(m.emissive?.r||0,m.emissive?.b||0,m.emissive?.g||0)/3)
      b[p+6]=clamp(m.metalness||0)
      b[p+7]=signs(n.x);b[p+8]=signs(n.y);b[p+9]=signs(n.z);cursor++
     }
    }
   })
   if(cursor!==r.faces*3)throw Error('mesh count '+r.source)
  }
  save(r,b,points)
 }
 console.log('matched',rows.filter(r=>!r.level.startsWith('Motion')).length,'static records')
}
run().catch(e=>{console.error(e);process.exitCode=1})
