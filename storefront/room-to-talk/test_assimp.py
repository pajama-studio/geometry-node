"""Cross-check all supplied and locally exported GLBs using a second importer."""
from pathlib import Path
from atlas import read,save,WORK,KIT,hashfile
import os,sys,re,subprocess,struct,shutil,json
def test(executable):
    def command(*args):
        env=dict(os.environ,LC_ALL='C')
        run=subprocess.run([executable,*args],env=env,capture_output=True,text=True,timeout=45)
        if run.returncode:raise ValueError((args[:1],run.stderr[-180:],run.stdout[-180:]))
        return run.stdout
    ver=re.search(r'Version\s+([\d.]+)',command('version'))[1]
    def inspect(path,stored,bounds=None):
        with path.open('rb') as stream:
            magic,version,length,size,chunk=struct.unpack('<4sIII4s',stream.read(20))
            doc=json.loads(stream.read(size))
        assert magic==b'glTF' and version==2 and path.stat().st_size==length and chunk==b'JSON'
        nodes=len(doc['nodes'])+int(len(doc['scenes'][0]['nodes'])>1)
        primitives=sum(len(m['primitives']) for m in doc['meshes'])
        text=command('info',str(path),'-r','-s')
        def field(k):
            return re.search('^'+re.escape(k)+r'\s+([^\n]+)',text,re.MULTILINE)[1].strip()
        assert 'Importing file' in text and field('Primitive Types:')=='triangles'
        assert int(field('Faces:'))==stored and int(field('Meshes:'))==primitives,path.name
        assert int(field('Nodes:'))==nodes,(path.name,nodes,field('Nodes:'))
        assert all(int(field(k+':'))==0 for k in ('Animations','Bones','Lights','Cameras','Textures (embed.)'))
        data=dict(faces=stored,nodes=nodes,primitives=primitives,sha256=hashfile(path))
        if bounds:
            lo,hi=bounds
            expected=[lo[0],lo[2],-hi[1],hi[0],hi[2],-lo[1]]
            actual=[float(x) for name in ('Minimum point','Maximum point') for x in field(name).strip('()').split()]
            delta=max(abs(v-a) for v,a in zip(expected,actual))
            assert len(actual)==6 and delta<=.00003,(path.name,delta,expected,actual)
            data['bounds_error_m']=round(delta,8)
        return data
    results={}
    source=read('Reopen-and-import')['glb']
    for n,(filename,d) in enumerate(source.items(),1):
        results[filename]=inspect(KIT/filename,d['stored_triangles'],d['bounds_m'])
        if n%100==0:print('Second import',n,flush=True)
    demos={}
    samples=json.loads((WORK/'Exports/Samples.json').read_text())['samples']
    for name,p in samples.items():
        demos[name]=inspect(WORK/'Exports'/(name+'.glb'),p['stats']['unique'])
    assert len(results)==413 and len(demos)>=50
    error=max(record['bounds_error_m'] for record in results.values())
    save('Independent-import',dict(assimp=ver,mode='raw',shipped=results,trials=demos,maximum_bounds_error_m=error))
    print('Assimp',ver,'supplied',len(results),'additional',len(demos),'bounds error in metres',error,flush=True)
if __name__=='__main__':test(sys.argv[1] if len(sys.argv)>1 else shutil.which('assimp'))

