#!/usr/bin/env bash
# Convert verified remodels (src/<batch>/ built GLBs + native refs) into game .mdl + atlas + patches json.
#   WORK=<dir holding the batch workspaces (each with ref/ and work/)>  OUT=<output dir>  MDL2GLB=<mdl-to-glb binary>
#   BLENDER=<blender binary> tools/convert/convert_all.sh
set -u
HERE=$(cd "$(dirname "$0")" && pwd); WORK=${WORK:?set WORK}; OUT=${OUT:-./build}; B=${MDL2GLB:?set MDL2GLB}; BL=${BLENDER:-blender}
mkdir -p "$OUT/glb" "$OUT/mdl"; cd "$OUT"
for g in "$WORK"/*/work/*.glb; do
  m=$(basename "$g" .glb); ws=$(dirname "$(dirname "$g")")
  t=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['textureStems'][0])" "$ws/ref/$m.glbside.json")
  mkdir -p "glb/$m"
  "$BL" -b -noaudio --factory-startup -P "$HERE/build_generic.py" -- "$g" "$ws/ref/$m.glb" "glb/$m/$m.glb" "$PWD/glb/$m/$t.png" "$m" "$t" > "glb/$m/build.log" 2>&1
  grep -q WROTE "glb/$m/build.log" || { echo "BUILD FAIL $m"; continue; }
  cp "$ws/ref/$m.glbside.json" "glb/$m/"
  python3 -c "import json,sys;p,q=sys.argv[1:];d=json.load(open(p));t=json.load(open(q))['textured'];d['lodPixelRadii']=[] if t else d.get('lodPixelRadii',[]);json.dump(d,open(p,'w'))" "glb/$m/$m.glbside.json" "glb/$m/$t.patches.json"
  python3 "$HERE/reverse.py" "glb/$m/$m.glb" >/dev/null; python3 "$HERE/fix_hp_translation.py" "glb/$m/$m.glb" >/dev/null
  "$B" import "glb/$m" "$m" --out mdl > "glb/$m/import.log" 2>&1 || echo "IMPORT FAIL $m"
done
ls mdl/*.mdl | wc -l
