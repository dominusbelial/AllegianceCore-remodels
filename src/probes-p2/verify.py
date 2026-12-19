"""Check strict rebuilds, GLB data, component connectivity and stored checker results."""
from pathlib import Path
import hashlib,json,math,re,struct,subprocess,tempfile

def inspect(data):
    length=struct.unpack_from('<I',data,12)[0]
    scene=json.loads(data[20:20+length])
    def read(index):
        a=scene['accessors'][index]
        view=scene['bufferViews'][a['bufferView']]
        fmt='<'+{5121:'B',5123:'H',5125:'I',5126:'f'}[a['componentType']]*{'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]
        start=28+length+view.get('byteOffset',0)+a.get('byteOffset',0)
        stride=view.get('byteStride',struct.calcsize(fmt))
        return [struct.unpack_from(fmt,data,start+i*stride) for i in range(a['count'])]
    seen=set()
    for mat in scene['materials']:
        assert mat['name'] in 'metal glass hull trim glow marking'.split()
    for mesh in scene['meshes']:
        for part in mesh['primitives']:
            attrs=part['attributes']
            assert {'POSITION','NORMAL','TEXCOORD_0'} <= attrs.keys()
            xyz=read(attrs['POSITION'])
            assert len(xyz)<=65535
            for key,acc in attrs.items():
                values=read(acc)
                assert len(values)==len(xyz) and all(math.isfinite(x) for v in values for x in v)
            idx=read(part['indices'])
            vol=0
            for i in range(0,len(idx),3):
                a,b,c=[xyz[j] for j, in idx[i:i+3]]
                face=tuple(sorted((a,b,c)))
                assert face not in seen,mesh['name']
                seen.add(face)
                vol+=sum(a[k]*(b[k-2]*c[k-1]-b[k-1]*c[k-2]) for k in range(3))
            assert vol>0,mesh['name']
    return len(seen)

root=Path('work')
with tempfile.TemporaryDirectory() as temp:
    for m in 'acs03 acs04 dn_ptlasbls heavyexp proxexpl dn_ptminemp dn_ptminpak dn_ptminprx'.split():
        data=(root/(m+'.glb')).read_bytes()
        src='dn_ptminemp' if m.startswith('dn_ptmin') else m
        rebuilt=Path(temp)/(m+'.glb')
        subprocess.run([Path.home()/'.local/bin/sculta','eval','--strict','--scene','--out',rebuilt,root/(src+'.sculta')],check=True,stdout=subprocess.DEVNULL)
        assert data==rebuilt.read_bytes(),m
        tri=inspect(data)
        lint=(root/f'lint_{m}.txt').read_text()
        assert set(re.findall(r'\[(?:WARN|ERROR)\|([^\]]+)',lint))=={'PART_INTERSECTION'}
        parts=set(re.findall(r'^- (\w+): V=',(root/f'build_{m}.txt').read_text(),re.M))
        connected={next(iter(parts))}
        pairs=re.findall(r'PART_INTERSECTION\] (\w+)<->(\w+)',lint)
        for _ in range(len(parts)):
            for pair in pairs:
                if connected.intersection(pair): connected.update(pair)
        assert connected==parts,parts-connected
        checks=json.loads((root/f'check_{m}.json').read_text())
        assert checks['fail']==checks['warn']==0
        assert any(r['message'].startswith(f'{tri} triangles') for r in checks['results'])
        print(f'{m:<14} {tri} triangles   {len(parts):3} connected parts   {len(pairs):3} overlaps   {len(checks["results"]):2} checks passed   byte-identical   {hashlib.sha256(data).hexdigest()}')
