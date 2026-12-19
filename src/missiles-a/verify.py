"""Supplement Blender's checks with checks on the actual Sculta scene export."""
import json, math, re, struct, sys
from pathlib import Path
sys.dont_write_bytecode = True
from build import families, work

def inspect(name):
    data = (work/f'{name}.glb').read_bytes()
    size = struct.unpack_from('<I',data,12)[0]
    scene = json.loads(data[20:20+size])
    binary = data[28+size:]

    def floats(index):
        a = scene['accessors'][index]
        b = scene['bufferViews'][a['bufferView']]
        assert a['componentType']==5126 and 'byteStride' not in b
        count = a['count']*int(a['type'][-1])
        coords = struct.unpack_from(f'<{count}f',binary,b.get('byteOffset',0)+a.get('byteOffset',0))
        assert all(map(math.isfinite, coords))
        return coords

    radius = json.loads(Path(f'ref/{name}.glbside.json').read_text())['collision']['radius']
    roles = set()
    for m in scene['materials']:
        roles.add(m['name'])
        if m['name']=='exhaust':
            assert m['pbrMetallicRoughness']['baseColorFactor']==[1]*4
            assert not any(m.get('emissiveFactor',[]))
    assert roles <= {'hull','trim','metal','glass','marking','exhaust'}
    assert ('exhaust' in roles)==(name!='artifact')
    nodes = set()
    for node in scene['nodes']:
        nodes.add(node['name'])
        meta = node['extras']['sculta']
        assert meta['watertight'] and meta['components']==1 and meta['pivot']=='(0, 0, 0)'
        assert not {'matrix','rotation','scale','translation'}.intersection(node)
        for p in scene['meshes'][node['mesh']]['primitives']:
            attrs = p['attributes']
            for key in ['NORMAL','TANGENT','TEXCOORD_0']:
                floats(attrs[key])
            pos = floats(attrs['POSITION'])
            assert max(math.hypot(*v) for v in zip(*[iter(pos)]*3))<=radius
    lint = (work/f'lint_{name}.txt').read_text()
    assert not [l for l in lint.splitlines() if ('WARN' in l or 'ERR' in l) and 'PART_INTERSECTION' not in l]
    edges = re.findall(r'\] (\w+)<->(\w+):',lint)
    linked = {next(iter(nodes))}
    for _ in nodes:
        for x,y in edges:
            if x in linked or y in linked:
                linked.update([x,y])
    assert nodes==linked, nodes-linked
    check = json.loads((work/f'check_{name}.json').read_text())
    assert check['fail']==check['warn']==0
    print(name, len(nodes),'attached parts, valid attributes and radius, checker clear')
    return binary

if __name__=='__main__':
    for rep,group in families.items():
        base = inspect(rep)
        for variant in group[1:]:
            assert inspect(variant)==base, f'{variant} geometry differs from {rep}'
