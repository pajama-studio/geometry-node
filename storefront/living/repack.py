"""Lossless recompression of a fresh seekable Zstandard stream. Preserve every frame boundary."""
import zstandard as z,io,struct,sys,hashlib,json
from prep import paths,dump
from pathlib import Path
def sha(b):return hashlib.sha256(b).hexdigest()
def down(frames):
 with z.ZstdDecompressor().stream_reader(io.BytesIO(frames),read_across_frames=True)as r:return r.read()
def pack(n,level):
 v,job=paths(n);doc=v/'Verification';ref=doc/'Native.json';meta=json.loads(ref.read_text())
 source=job/meta['file'];prior=source.read_bytes();assert sha(prior)==meta['sha256']
 count,flags,marker=struct.unpack_from('<IBI',prior,len(prior)-9)
 assert flags==0 and 1<=count<100000 and marker==0x8f92eab1
 table=len(prior)-9-count*8
 k,size=struct.unpack_from('<II',prior,table-8)
 assert k==0x184d2a5e and size==count*8+9
 start=0;pages=[];pairs=[];encoded=z.ZstdCompressor(level=level,threads=0);decode=z.ZstdDecompressor()
 for i in range(count):
  length,raw=struct.unpack_from('<II',prior,table+i*8)
  block=prior[start:start+length]
  assert z.get_frame_parameters(block).content_size==raw
  body=decode.decompress(block)
  assert len(body)==raw
  candidate=encoded.compress(body)
  assert decode.decompress(candidate)==body and z.get_frame_parameters(candidate).content_size==raw
  pick=candidate if len(candidate)<length else block
  pages.append(pick);pairs.append(struct.pack('<II',len(pick),raw));start+=length
 assert start==table-8
 result=b''.join(pages)+prior[table-8:table]+b''.join(pairs)+prior[-9:]
 core=down(prior)
 assert core==down(result) and core.startswith(b'BLENDER')
 proof=dict(oldCompressed=len(prior),newCompressed=len(result),coreBytes=len(core),coreSHA256=sha(core),method='Zstandard level '+str(level)+' where smaller. Preserved seek index and frame boundaries.',frames=count)
 print(proof,flush=True)
 if len(result)<len(prior):
  target=source.with_suffix('.part');target.write_bytes(result)
  assert down(target.read_bytes())==core
  target.replace(source)
  meta.update(sha256=sha(result),bytes=len(result))
  dump(ref,meta);dump(doc/'Compression.json',proof)
if __name__=='__main__':pack(int(sys.argv[1]),int(sys.argv[2]))
