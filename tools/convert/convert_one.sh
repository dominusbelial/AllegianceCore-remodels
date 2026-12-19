#!/usr/bin/env bash
# convert_one.sh <model> : one remodel -> game files (.mdl + texture .mdl), with LOD chain, 16-bit chunking and an
# own texture stem when the native texture is shared with a model outside the remodel set.
#   WORK=<batch workspaces (each with ref/ and work/)>  OUT=<output dir (glb/ mdl/ art/)>  ARTWORK=<native Artwork>
#   MDL2GLB=<mdl-to-glb binary>  BLENDER=<blender>  BAKED=<dir of baked GLBs from bake_maps.py (optional)>
set -u; HERE=$(cd "$(dirname "$0")" && pwd); m=$1
WORK=${WORK:?}; OUT=${OUT:?}; ARTWORK=${ARTWORK:?}; B=${MDL2GLB:?}; BL=${BLENDER:-blender}; BAKED=${BAKED:-}
mkdir -p "$OUT/glb" "$OUT/mdl" "$OUT/art"; cd "$OUT"
ref=$(ls "$WORK"/*/ref/$m.glb | head -1); ws=$(dirname "$(dirname "$ref")")
src=$ws/work/$m.glb; [ -n "$BAKED" ] && [ -f "$BAKED/$m.glb" ] && src=$BAKED/$m.glb
t=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['textureStems'][0])" "$ws/ref/$m.glbside.json")
remodels=" $(ls glb 2>/dev/null | tr '\n' ' ') $m "
for u in $(cd "$ARTWORK" && grep -l -a "$t" *.mdl 2>/dev/null | sed 's/\.mdl$//'); do
  case $u in *bmp) continue;; esac; case "$remodels" in *" $u "*) continue;; esac
  echo "$m: texture $t shared with $u -> ${m}rx"; t=${m}rx; break
done
rm -rf "glb/$m"; mkdir -p "glb/$m"
"$BL" -b -noaudio --factory-startup -P "$HERE/build_generic.py" -- "$src" "$ref" "glb/$m/$m.glb" "$PWD/glb/$m/$t.png" "$m" "$t" > "glb/$m/build.log" 2>&1
grep -q WROTE "glb/$m/build.log" || { echo "BUILD FAIL $m"; exit 1; }
cp "$ws/ref/$m.glbside.json" "glb/$m/"
python3 -c "import json,sys;p,q,t=sys.argv[1:];l=json.load(open(q)).get('lodPixelRadii',[]);d=json.load(open(p));d['lodPixelRadii']=l;d['textureStems']=[t];json.dump(d,open(p,'w'))" "glb/$m/$m.glbside.json" "glb/$m/$t.patches.json" "$t"
python3 "$HERE/reverse.py" "glb/$m/$m.glb" >/dev/null; python3 "$HERE/fix_hp_translation.py" "glb/$m/$m.glb" >/dev/null
"$B" import "glb/$m" "$m" --out mdl --texture-stem "$t" > "glb/$m/import.log" 2>&1 || { echo "IMPORT FAIL $m"; exit 1; }
[ -n "$BAKED" ] && for c in metal rough emis normal; do [ -f "$BAKED/${m}_$c.png" ] && cp "$BAKED/${m}_$c.png" "glb/$m/"; done
# art overlay: never write through a symlink into the native Artwork
for f in $m.mdl $t.mdl; do [ -L "art/$f" ] && unlink "art/$f"; cp "mdl/$f" "art/$f"; done
echo "$m -> $t"
