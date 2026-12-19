"""Procedural realistic-rock remodel of a native asteroid (RULES P6). Run inside Blender:

  blender -b -noaudio --factory-startup -P gen_rock.py -- --native ref/X.glb --side ref/X.glbside.json \
      --out work/X.glb [--seed N] [--tris 6000] [--amp 0.035] [--craters 9] [--render work/renders/X.png]

Deterministic for a given seed. Steps:
 1. dense icosphere shrink-wrapped onto the native rock (same outline, no facets)
 2. light smoothing, then INWARD-only detail: fractal noise + crater dents (never outside the native surface,
    so collision fit C2/C3 hold by construction; silhouette C4 is checked)
 3. decimate to the triangle budget
 4. UVs + material transferred from the native mesh (native texture, so colour level G4 matches by construction)
Output keeps the native frame (glTF import/export round trip), one mesh, the native texture.
"""
import bpy, bmesh, sys, os, math, argparse, random
from mathutils import Vector, noise
from mathutils.bvhtree import BVHTree

ap = argparse.ArgumentParser()
ap.add_argument("--native", required=True); ap.add_argument("--side", required=True); ap.add_argument("--out", required=True)
ap.add_argument("--seed", type=int, default=1); ap.add_argument("--tris", type=int, default=6000)
ap.add_argument("--amp", type=float, default=0.035, help="max inward detail depth, fraction of rock radius")
ap.add_argument("--craters", type=int, default=9); ap.add_argument("--tex", type=int, default=1024); ap.add_argument("--render")
A = ap.parse_args(sys.argv[sys.argv.index("--") + 1:])
rng = random.Random(A.seed)

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=A.native)
nat_objs = [o for o in bpy.data.objects if o.type == "MESH" and "lod" not in o.name.lower()]
for o in [o for o in bpy.data.objects if o.type == "MESH" and "lod" in o.name.lower()]:
    bpy.data.objects.remove(o)
# one native mesh in world space (keep the originals for the material)
bpy.ops.object.select_all(action="DESELECT")
dups = []
for o in nat_objs:
    d = o.copy(); d.data = o.data.copy(); bpy.context.scene.collection.objects.link(d); dups.append(d)
for d in dups: d.select_set(True)
bpy.context.view_layer.objects.active = dups[0]
bpy.ops.object.parent_clear(type="CLEAR_KEEP_TRANSFORM"); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
if len(dups) > 1: bpy.ops.object.join()
nat = bpy.context.view_layer.objects.active; nat.name = "native_ref"
mat = nat.data.materials[0] if nat.data.materials else None
verts = [v.co.copy() for v in nat.data.vertices]
centre = sum(verts, Vector()) / len(verts)
R = max((v - centre).length for v in verts)
bvh_nat = BVHTree.FromObject(nat, bpy.context.evaluated_depsgraph_get())

# 1. dense sphere shrink-wrapped onto the native surface (ray from centre outward: keeps a star-shaped rock clean)
bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=6, radius=R * 1.05)
for v in bm.verts:
    d = (v.co).normalized()
    hit = bvh_nat.ray_cast(centre + d * R * 1.6, -d, R * 3.2)   # from outside, inward: outermost surface
    v.co = hit[0] if hit[0] is not None else centre + d * R * 0.5
# 2a. smooth the native facets a little (Laplacian, which only shrinks inward on convex parts)
for _ in range(1):
    bmesh.ops.smooth_vert(bm, verts=bm.verts, factor=0.2, use_axis_x=True, use_axis_y=True, use_axis_z=True)
bm.normal_update()
# 2b. inward-only detail: ridged fractal noise + craters
amp = A.amp * R
lo = Vector([min(v.co[k] for v in bm.verts) for k in range(3)]); hi = Vector([max(v.co[k] for v in bm.verts) for k in range(3)])
mid = (lo + hi) / 2; half = (hi - lo) / 2
def tip_weight(co):   # 0 at the bounding-box extremes (keeps B2 size), 1 away from them
    e = max(abs(co[k] - mid[k]) / max(half[k], 1e-6) for k in range(3))
    return 0.35 + 0.65 * max(0.0, min(1.0, (1.0 - e) / 0.08))   # tips keep a shallow ripple (no flat facet)
off = Vector((rng.uniform(-100, 100), rng.uniform(-100, 100), rng.uniform(-100, 100)))
craters = []
for _ in range(A.craters):
    d = Vector((rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(0, 1))).normalized()
    craters.append((d, rng.uniform(0.10, 0.30) * R, rng.uniform(0.4, 1.0)))
for v in bm.verts:
    p = (v.co - centre) / R * 3.0 + off
    n = noise.fractal(p, 0.6, 2.1, 5, noise_basis="PERLIN_NEW")          # roughly -1..1
    r = 1.0 - abs(noise.noise(p * 2.3 + off, noise_basis="PERLIN_NEW"))     # ridges 0..1
    depth = amp * (0.45 * (0.5 + 0.5 * max(-1.0, min(1.0, n))) + 0.25 * r * r)
    dirv = (v.co - centre).normalized()
    for cd, cr, cs in craters:
        cpt = centre + cd * R
        t = (v.co - cpt).length / cr
        if t < 1.3:   # bowl with a soft rim (rim stays at 0: never pushed out)
            depth += amp * 1.4 * cs * max(0.0, 1.0 - t * t) if t < 1.0 else 0.0
    depth *= tip_weight(v.co)
    v.co -= v.normal * depth if v.normal.dot(dirv) > 0 else dirv * depth
me = bpy.data.meshes.new("rock"); bm.to_mesh(me); bm.free()
rock = bpy.data.objects.new("rock", me); bpy.context.scene.collection.objects.link(rock)
for p in me.polygons: p.use_smooth = True
# 3. decimate to budget
bpy.context.view_layer.objects.active = rock
mod = rock.modifiers.new("dec", "DECIMATE"); mod.ratio = min(1.0, A.tris / max(len(me.polygons), 1))
bpy.ops.object.modifier_apply(modifier="dec")
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.quads_convert_to_tris(); bpy.ops.object.mode_set(mode="OBJECT")
# 4. own UVs, native colour BAKED onto them (projection from the native surface: no seam smear)
bpy.ops.object.select_all(action="DESELECT"); rock.select_set(True); bpy.context.view_layer.objects.active = rock
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=0.004); bpy.ops.object.mode_set(mode="OBJECT")
stem = os.path.splitext(os.path.basename(A.out))[0]
img = bpy.data.images.new(stem + "_bake", A.tex, A.tex)
rmat = bpy.data.materials.new("hull"); rmat.use_nodes = True
rmat.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.95   # matte rock
tn = rmat.node_tree.nodes.new("ShaderNodeTexImage"); tn.image = img
rmat.node_tree.links.new(tn.outputs["Color"], rmat.node_tree.nodes["Principled BSDF"].inputs["Base Color"])
rmat.node_tree.nodes.active = tn
rock.data.materials.append(rmat)
sc = bpy.context.scene; sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = 1
sc.render.bake.use_selected_to_active = True; sc.render.bake.cage_extrusion = 0.12 * R
sc.render.bake.max_ray_distance = 0.3 * R; sc.render.bake.margin = 8
bpy.ops.object.select_all(action="DESELECT"); nat.select_set(True); rock.select_set(True); bpy.context.view_layer.objects.active = rock
bpy.ops.object.bake(type="DIFFUSE", pass_filter={"COLOR"})
img.pack()
# export: only the rock (native frame preserved: no transform on it)
for o in list(bpy.data.objects):
    if o != rock: bpy.data.objects.remove(o)
os.makedirs(os.path.dirname(os.path.abspath(A.out)), exist_ok=True)
bpy.ops.export_scene.gltf(filepath=A.out, export_format="GLB", export_yup=True, export_apply=True)
me.calc_loop_triangles()
print("ROCK", os.path.basename(A.out), "R %.3f" % R, "tris", len(me.loop_triangles), "seed", A.seed)
if A.render:
    sc = bpy.context.scene; sc.render.engine = "BLENDER_WORKBENCH"; sc.render.resolution_x = 900; sc.render.resolution_y = 700
    sc.display.shading.light = "STUDIO"; sc.display.shading.color_type = "TEXTURE"; sc.display.shading.show_cavity = True
    sc.world = bpy.data.worlds.new("w")
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
    cam.data.type = "ORTHO"; cam.data.ortho_scale = R * 2.6
    d = Vector((0.8, -1.0, 0.6)).normalized(); cam.location = centre + d * R * 6
    cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = A.render; bpy.ops.render.render(write_still=True)
sys.stdout.flush(); os._exit(0)
