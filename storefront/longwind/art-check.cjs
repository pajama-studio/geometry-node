/* Decode every seller image. Check slot sizes, metadata, visual variety and final pixels. */
const fs = require('node:fs'), path = require('node:path'), assert = require('node:assert/strict')
const {createHash} = require('node:crypto'), sharp = require('sharp')
const {W, M} = process.env
const sha = bytes => createHash('sha256').update(bytes).digest('hex')
const sizes = [[1260,1000],[1280,1280],[1920,1080],[2994,3620]]
sharp.cache(false)
sharp.concurrency(2)
async function review() {
  const files = fs.readdirSync(M).filter(v=>/\.jpg$/i.test(v)).sort()
  const rows = [], fingerprints = new Set(), profiles = new Set()
  assert.equal(files.length, 29)
  for (const [index,name] of files.entries()) {
    assert.match(name,/^\d\d-[A-Za-z0-9-]+\.jpg$/)
    assert.equal(+name.slice(0,2),index+1)
    const p = path.join(M,name)
    assert.ok(fs.lstatSync(p).isFile(), name)
    const data = fs.readFileSync(p)
    const meta = await sharp(data,{failOn:'warning'}).metadata()
    const {format,width,height,space,channels,hasAlpha} = meta
    assert.equal(format,'jpeg')
    assert.ok(!meta.exif && !meta.iptc && !meta.xmp && !meta.comments?.length && !meta.tifftagPhotoshop, name)
    assert.ok(!hasAlpha && space==='srgb' && channels===3, name)
    assert.ok(width>=1260 && height>=960, name)
    assert.ok(!/\/Users\/|\/private\/tmp\/|@gmail[.]com|drive[.]google[.]com/.test(data.toString('latin1')),name)
    if (meta.icc) profiles.add(sha(meta.icc))
    if(index<sizes.length) assert.deepEqual([width,height],sizes[index])
    const rgb = await sharp(data,{failOn:'warning'}).raw().toBuffer()
    assert.equal(rgb.length,3*width*height)
    const signature=sha(rgb)
    assert.ok(!fingerprints.has(signature),name)
    fingerprints.add(signature)
    const small = await sharp(rgb,{raw:{width,height,channels}}).resize(96,96,{fit:'fill'}).greyscale().raw().toBuffer()
    let total = 0, square = 0
    for(const value of small){total+=value; square+=value*value}
    const mean = total/small.length, sigma=Math.sqrt(square/small.length-mean*mean)
    assert.ok(mean>10 && mean<252 && sigma>8,name)
    rows.push({name,width,height,bytes:data.length,sha256:sha(data),decodedRgbSHA256:signature,iccSHA256:meta.icc?sha(meta.icc):null,smallGreyMean:+mean.toFixed(2),smallGreyDeviation:+sigma.toFixed(2)})
  }
  fs.writeFileSync(path.join(W,'art-list.json'),JSON.stringify(rows,null,1)+'\n')
  console.log(rows.length,'unique RGB images',rows.reduce((n,r)=>n+r.width*r.height,0),'pixels',rows.reduce((n,r)=>n+r.bytes,0),'bytes',profiles.size,'distinct embedded colour profile(s)')
}
review().catch(e=>{console.error(e);process.exitCode=1})
