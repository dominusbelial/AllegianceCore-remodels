import json,struct,sys
p=sys.argv[1]; b=bytearray(open(p,'rb').read()); jl=struct.unpack_from('<I',b,12)[0]; j=json.loads(b[20:20+jl]); base=20+jl+8
done=set()
for m in j['meshes']:
  for pr in m['primitives']:
    ai=pr['indices']
    if ai in done: continue
    done.add(ai); a=j['accessors'][ai]; bv=j['bufferViews'][a['bufferView']]
    f={5121:'B',5123:'H',5125:'I'}[a['componentType']]; sz=struct.calcsize(f); off=base+bv.get('byteOffset',0)+a.get('byteOffset',0)
    for t in range(0,a['count'],3):
      o1=off+(t+1)*sz; o2=off+(t+2)*sz
      v1=struct.unpack_from(f,b,o1)[0]; v2=struct.unpack_from(f,b,o2)[0]
      struct.pack_into(f,b,o1,v2); struct.pack_into(f,b,o2,v1)
open(p,'wb').write(b); print('reversed',len(done),'index buffers')
