# Conversion, bake and pack

1. `bake_maps.py <remodel.glb> <baked.glb> <size> [detail]` (Blender): new UV layout; bakes colour x AO, per-role
   metallic/roughness, glow emission and (with `detail`) panel-seam normals + edge wear. 1024 for props/fighters,
   2048 for capitals/stations.
2. `convert_one.sh <model>` (env WORK, OUT, ARTWORK, MDL2GLB, BLENDER, BAKED): game `.mdl` + texture `.mdl`, LOD chain
   (25 / 8 / 3 %, native switch radii where native had LODs), 16-bit index chunking, own texture stem `<model>rx`
   when the native texture is shared with a model outside the remodel set. Native collision is never replaced.
3. `build_pbr_pack.py <OUT> <OUT>/art <real HD pack> <pack out>` (Blender): schema-3 pack over the real HD pack;
   maps row-flipped with normal green inverted (MDL-sourced atlases); `native.TextureSha256` = the remodel texture.
Asteroids skip step 1 (their generator bakes the rock colour itself).
