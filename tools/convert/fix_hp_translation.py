"""Add translation [0,0,0] to HP_ mount nodes that lack it (glTF omits zero; mdl-to-glb GlbReader.cs:279 requires it)."""
import json, struct, sys
p = sys.argv[1]; b = bytearray(open(p, 'rb').read())
jl = struct.unpack_from('<I', b, 12)[0]; j = json.loads(b[20:20 + jl]); rest = b[20 + jl:]
n = 0
for node in j['nodes']:
    if node.get('name', '').startswith('HP_') and 'translation' not in node: node['translation'] = [0.0, 0.0, 0.0]; n += 1
js = json.dumps(j, separators=(',', ':')).encode(); js += b' ' * ((4 - len(js) % 4) % 4)
out = b[:12] + struct.pack('<II', len(js), 0x4E4F534A) + js + rest
struct.pack_into('<I', out, 8, len(out)); open(p, 'wb').write(out); print('fixed', n)
