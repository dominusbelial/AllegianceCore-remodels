"""Generic remodel -> game GLB (palette atlas). argv: remodel_glb native_glb out_glb atlas_png stem texstem"""
import bpy, sys, os, numpy as np
astra_glb, native_glb, out_glb, atlas_png, stem, texstem = sys.argv[sys.argv.index("--")+1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
bpy.ops.import_scene.gltf(filepath=native_glb)
root = bpy.data.objects[stem]
for o in [o for o in bpy.data.objects if o.type == 'MESH' and o.parent == root]:
    bpy.data.objects.remove(o, do_unlink=True)
lods = [o for o in bpy.data.objects if o.type == 'MESH']
before = set(sc.objects)
bpy.ops.import_scene.gltf(filepath=astra_glb)
new = [o for o in sc.objects if o not in before and o.type == 'MESH']
def tex_image(m):
    if m and m.use_nodes:
        for nd in m.node_tree.nodes:
            if nd.type == 'TEX_IMAGE' and nd.image: return nd.image
    return None
textured = any(tex_image(m) for o in new for m in o.data.materials)
if textured:
    for lod in lods: bpy.data.objects.remove(lod, do_unlink=True)
    lods = []
    for x in [x for x in bpy.data.objects if x.type == 'EMPTY' and x.name.startswith('LOD_')]:
        bpy.data.objects.remove(x, do_unlink=True)
def lin2srgb(c): return np.where(c <= 0.0031308, 12.92*c, 1.055*np.power(c, 1/2.4)-0.055)
mats = [] if textured else sorted({m for o in new for m in o.data.materials if m}, key=lambda m: m.name)
assert len(mats) <= 32, len(mats)
pal = {}; img = np.zeros((256, 256, 4), np.float32); img[..., 3] = 1
for i, m in enumerate(mats):
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    col = np.array(bsdf.inputs["Base Color"].default_value[:3]) if bsdf else np.array([.5, .5, .5])
    srgb = np.clip(lin2srgb(col), 8/255, 1)
    gx, gy = i % 8, i // 8
    img[gy*32:(gy+1)*32, gx*32:(gx+1)*32, :3] = srgb
    img[(7-gy)*32:(8-gy)*32, gx*32:(gx+1)*32, :3] = srgb
    pal[m.name] = ((gx*32+16)/256, (gy*32+16)/256)
old = bpy.data.images.get(texstem)
if old: old.name = texstem + "_native"
if textured:
    src = next(tex_image(m) for o in new for m in o.data.materials if tex_image(m))
    w, h = src.size; px = np.empty(w * h * 4, np.float32); src.pixels.foreach_get(px)
    bimg = bpy.data.images.new(texstem, w, h); bimg.pixels.foreach_set(px)
else:
    bimg = bpy.data.images.new(texstem, 256, 256); bimg.pixels.foreach_set(img.ravel())
bimg.filepath_raw = atlas_png; bimg.file_format = 'PNG'; bimg.save(); bimg.pack()
tmat = bpy.data.materials.get(texstem)
if tmat is None:
    tmat = bpy.data.materials.new(texstem); tmat.use_nodes = True
    bs = tmat.node_tree.nodes["Principled BSDF"]; tx = tmat.node_tree.nodes.new("ShaderNodeTexImage")
    tmat.node_tree.links.new(tx.outputs["Color"], bs.inputs["Base Color"])
if not tmat.use_nodes: tmat.use_nodes = True
if not any(nd.type == 'TEX_IMAGE' for nd in tmat.node_tree.nodes):   # native export without its image (I6)
    bs = next(nd for nd in tmat.node_tree.nodes if nd.type == 'BSDF_PRINCIPLED')
    tx = tmat.node_tree.nodes.new("ShaderNodeTexImage"); tmat.node_tree.links.new(tx.outputs["Color"], bs.inputs["Base Color"])
for nd in tmat.node_tree.nodes:
    if nd.type == 'TEX_IMAGE': nd.image = bimg
hullkey = next((k for k in pal if k.split(".")[0] == "hull"), next(iter(pal), None))
for lod in lods:
    me = lod.data
    if not me.uv_layers: me.uv_layers.new()
    for l in me.uv_layers.active.data: l.uv = pal[hullkey]
    me.materials.clear(); me.materials.append(tmat)
    for p in me.polygons: p.material_index = 0
import json as _json
_json.dump({"textured": textured, "patches": {m: list(pal[m]) for m in pal}}, open(os.path.splitext(atlas_png)[0] + ".patches.json", "w"))
for o in new:
    me = o.data
    if textured:
        me.materials.clear(); me.materials.append(tmat); continue
    if not me.uv_layers: me.uv_layers.new()
    uv = me.uv_layers.active.data
    for p in me.polygons:
        u, v = pal[me.materials[p.material_index].name]
        for li in p.loop_indices: uv[li].uv = (u, v)
    me.materials.clear(); me.materials.append(tmat)
    for p in me.polygons: p.material_index = 0
bpy.ops.object.select_all(action='DESELECT')
for o in new: o.select_set(True)
bpy.context.view_layer.objects.active = new[0]
bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM')
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
if len(new) > 1: bpy.ops.object.join()
o = bpy.context.view_layer.objects.active
o.name = o.data.name = f"{stem}_{texstem}_0"
o.parent = root; o.matrix_parent_inverse = root.matrix_world.inverted()
o.data.calc_loop_triangles(); print("CHUNK", o.name, len(o.data.loop_triangles), len(o.data.vertices))
for x in list(sc.objects):
    if x.type != 'MESH' and x not in before: bpy.data.objects.remove(x, do_unlink=True)
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath=out_glb, export_format='GLB', export_extras=True, export_yup=True, export_apply=True)
print("WROTE", out_glb); sys.stdout.flush(); os._exit(0)
