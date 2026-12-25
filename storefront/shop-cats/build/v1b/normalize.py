"""Store skinned glTF primitives at scene level, keeping transforms on their joint hierarchy."""
import struct,json
def normalize(path):
    data=path.read_bytes();n=struct.unpack_from('<I',data,12)[0];d=json.loads(data[20:20+n])
    scenes=d['scenes'];nodes=d['nodes']
    if not d.get('skins'):return
    for scene in scenes:
     for rid in list(scene['nodes']):
      r=nodes[rid]
      children=r.get('children',[])
      skins=[i for i in children if 'skin' in nodes[i]]
      if not skins:continue
      assert not any(k in r for k in ('matrix','rotation','scale','translation'))
      for i in skins:
       assert not any(k in nodes[i] for k in ('matrix','rotation','scale','translation'))
       children.remove(i);scene['nodes'].append(i)
      if not children:r.pop('children')
    b=json.dumps(d,ensure_ascii=False,separators=(',',':')).encode()
    b+=b' '*(-len(b)%4)
    path.write_bytes(data[:8]+struct.pack('<II',len(data)+len(b)-n,len(b))+b'JSON'+b+data[20+n:])
if __name__=='__main__':
    import sys
    from pathlib import Path
    for f in sys.argv[1:]:normalize(Path(f))

