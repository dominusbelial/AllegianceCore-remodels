"""Bake a role-material remodel into textured PBR maps. Blender-python:
  blender -b -noaudio --factory-startup -P bake_maps.py -- <remodel.glb> <out.glb> <size>
Writes out.glb (one mesh, UVs = new smart-projected layout, material image = colour x AO) plus
<out>_metal.png, _rough.png, _emis.png, _ao.png next to it (for the PBR pack builder)."""
import bpy, sys, os, math
import numpy as np
src, out, size = sys.argv[sys.argv.index("--") + 1:]; size = int(size)
ROLE = {  # role: (metallic, roughness, emissive)  -- contrast pass: paint is not metal
    "hull": (0.15, 0.55, 0), "trim": (0.25, 0.50, 0), "metal": (1.00, 0.22, 0), "glass": (0.0, 0.05, 0),
    "glow": (0.0, 0.50, 1), "exhaust": (0.0, 0.70, 0), "navlens": (0.0, 0.15, 0), "cockpit": (0.10, 0.70, 0),
    "marking": (0.10, 0.60, 0)}
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=src)
objs = [o for o in bpy.data.objects if o.type == "MESH"]
bpy.ops.object.select_all(action="DESELECT")
for o in objs: o.select_set(True)
bpy.context.view_layer.objects.active = objs[0]
bpy.ops.object.parent_clear(type="CLEAR_KEEP_TRANSFORM"); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
if len(objs) > 1: bpy.ops.object.join()
ob = bpy.context.view_layer.objects.active
for o in list(bpy.data.objects):
    if o != ob: bpy.data.objects.remove(o)
me = ob.data
while me.uv_layers: me.uv_layers.remove(me.uv_layers[0])
me.uv_layers.new(name="bake")
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=0.003); bpy.ops.object.mode_set(mode="OBJECT")
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.render.bake.margin = 4
imgs = {}
def target(name):
    im = bpy.data.images.new(name, size, size); imgs[name] = im
    for m in me.materials:
        nt = m.node_tree; n = nt.nodes.get("BAKE_TGT") or nt.nodes.new("ShaderNodeTexImage"); n.name = "BAKE_TGT"
        n.image = im; nt.nodes.active = n
    return im
def px(im):
    a = np.empty(size * size * 4, np.float32); im.pixels.foreach_get(a); return a.reshape(size, size, 4)
def bsdf(m): return next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
# colour
target("color"); sc.cycles.samples = 1; bpy.ops.object.bake(type="DIFFUSE", pass_filter={"COLOR"})
# ambient occlusion
target("ao"); sc.cycles.samples = 48; sc.world = sc.world or bpy.data.worlds.new("w")
bpy.ops.object.bake(type="AO")
# metallic / roughness / emission via emit passes
sc.cycles.samples = 1
orig = {}
for m in me.materials:
    b = bsdf(m); orig[m.name] = (tuple(b.inputs["Emission Color"].default_value), b.inputs["Emission Strength"].default_value)
for chan in ("metal", "rough", "emis"):
    for m in me.materials:
        b = bsdf(m); mm, rr, ee = ROLE.get(m.name.split(".")[0].lower(), (0.3, 0.5, 0))
        if chan == "emis": c = tuple(b.inputs["Base Color"].default_value[:3]) if ee else (0, 0, 0)
        else: v = mm if chan == "metal" else rr; c = (v, v, v)
        b.inputs["Emission Color"].default_value = (*c, 1); b.inputs["Emission Strength"].default_value = 1.0
    target(chan); bpy.ops.object.bake(type="EMIT")
# combine colour x AO (AO softened) into the model texture; save the PBR side maps
col, ao = px(imgs["color"]), px(imgs["ao"])
aoc = 0.35 + 0.65 * ao[..., :1]
comb = col.copy(); comb[..., :3] = col[..., :3] * aoc; comb[..., 3] = 1
final = bpy.data.images.new(os.path.splitext(os.path.basename(out))[0] + "_bake", size, size); final.pixels.foreach_set(comb.ravel())
base = os.path.splitext(out)[0]
for chan in ("metal", "rough", "emis", "ao"):
    im = imgs[chan]; im.filepath_raw = f"{base}_{chan}.png"; im.file_format = "PNG"; im.save()
# one material using the combined image (the game converter takes its UVs + image)
for m in me.materials:
    b = bsdf(m); b.inputs["Emission Strength"].default_value = 0.0
mat = bpy.data.materials.new("hull"); mat.use_nodes = True
tx = mat.node_tree.nodes.new("ShaderNodeTexImage"); tx.image = final; final.pack()
mat.node_tree.links.new(tx.outputs["Color"], mat.node_tree.nodes["Principled BSDF"].inputs["Base Color"])
me.materials.clear(); me.materials.append(mat)
for p in me.polygons: p.material_index = 0
bpy.ops.export_scene.gltf(filepath=out, export_format="GLB", export_yup=True, export_apply=True)
me.calc_loop_triangles(); print("BAKED", os.path.basename(out), "tris", len(me.loop_triangles), "size", size)
sys.stdout.flush(); os._exit(0)
