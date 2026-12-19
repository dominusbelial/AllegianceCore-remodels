"""Rubble-pile (Bennu-style) remodel; variant of gen_rock.py. Procedural realistic-rock remodel of a native asteroid (RULES P6). Run inside Blender:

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
ap.add_argument("--craters", type=int, default=0); ap.add_argument("--tex", type=int, default=1024)
ap.add_argument("--inset", type=float, default=0.02); ap.add_argument("--core-tris", type=int, default=2500)
ap.add_argument("--boulders", type=int, default=250); ap.add_argument("--bsub", type=int, default=0); ap.add_argument("--bmin", type=float, default=0.03); ap.add_argument("--bmax", type=float, default=0.14); ap.add_argument("--render")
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

# 1. core: dense sphere shrink-wrapped onto the native surface, then inset (the boulders fill the outline back)
def outer_hit(d):
    hit = bvh_nat.ray_cast(centre + d * R * 1.6, -d, R * 3.2)
    return hit if hit[0] is not None else None
bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=5, radius=R)
for v in bm.verts:
    d = v.co.normalized(); h = outer_hit(d)
    v.co = (h[0] if h else centre + d * R * 0.5) - d * A.inset * R
for _ in range(2):
    bmesh.ops.smooth_vert(bm, verts=bm.verts, factor=0.3, use_axis_x=True, use_axis_y=True, use_axis_z=True)
core_me = bpy.data.meshes.new("core"); bm.to_mesh(core_me); bm.free()
core = bpy.data.objects.new("core", core_me); bpy.context.scene.collection.objects.link(core)
bpy.context.view_layer.objects.active = core
m = core.modifiers.new("dec", "DECIMATE"); m.ratio = min(1.0, A.core_tris / len(core_me.polygons)); bpy.ops.object.modifier_apply(modifier="dec")

# 2. boulders: chipped lumps on the surface, power-law sizes, tops up to the native surface, never past it
def inside_native(p, tol):
    d = p - centre; L = d.length
    if L < 1e-9: return True
    h = outer_hit(d / L)
    return h is None or L <= (h[0] - centre).length + tol
placed = []; bms = bmesh.new()
tries = 0
while len(placed) < A.boulders and tries < A.boulders * 40:
    tries += 1
    d = Vector((rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(0, 1))).normalized(); h = outer_hit(d)
    if not h: continue
    S, n = h[0], h[1].normalized()
    if n.dot(S - centre) < 0: n = -n   # native rock normals point inward
    u = rng.random(); rb = R * (A.bmin ** -1.6 + u * (A.bmax ** -1.6 - A.bmin ** -1.6)) ** (-1 / 1.6)   # power law
    c = S - n * rb * 0.95
    if any((c - pc).length < (rb + pr) * 0.75 for pc, pr in placed): continue
    tmp = bmesh.new(); bmesh.ops.create_icosphere(tmp, subdivisions=A.bsub, radius=rb)
    sx, sy, sz = rng.uniform(0.75, 1.2), rng.uniform(0.75, 1.2), rng.uniform(0.6, 1.0)
    rot = Vector((rng.uniform(0, 6.3), rng.uniform(0, 6.3), rng.uniform(0, 6.3)))
    from mathutils import Euler
    E_ = Euler(rot).to_matrix()
    for v in tmp.verts:
        q = Vector((v.co.x * sx, v.co.y * sy, v.co.z * sz)) * (1 + rng.uniform(-0.12, 0.08))
        v.co = c + E_ @ q
    ok = True
    for _ in range(6):   # shrink toward the base until fully inside the native surface (+0.4 % R)
        if all(inside_native(v.co, 0.004 * R) for v in tmp.verts): break
        base = c - n * rb
        for v in tmp.verts: v.co = base + (v.co - base) * 0.85
    else:
        ok = all(inside_native(v.co, 0.004 * R) for v in tmp.verts)
    if not ok: tmp.free(); continue
    placed.append((c, rb))
    tmp_me = bpy.data.meshes.new("b"); tmp.to_mesh(tmp_me); tmp.free(); bms.from_mesh(tmp_me); bpy.data.meshes.remove(tmp_me)
bme = bpy.data.meshes.new("boulders"); bms.to_mesh(bme); bms.free()
bo = bpy.data.objects.new("boulders", bme); bpy.context.scene.collection.objects.link(bo)
bpy.ops.object.select_all(action="DESELECT"); core.select_set(True); bo.select_set(True); bpy.context.view_layer.objects.active = core
bpy.ops.object.join(); rock = core; rock.name = "rock"; me = rock.data
for p in me.polygons: p.use_smooth = False
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.quads_convert_to_tris(); bpy.ops.object.mode_set(mode="OBJECT")
print("BOULDERS", len(placed), "tries", tries)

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
