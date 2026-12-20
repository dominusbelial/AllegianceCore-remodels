"""Remodel checker (rules in RULES-draft.md). Run inside Blender:

  blender -b --factory-startup -P check.py -- \
      --native ref/X.glb --side ref/X.glbside.json --remodel work/X.glb \
      --kind ship|station|missile|probe|pickup|prize --length <game length> [--station-radius R] [--dock-radius r] \
      [--json out.json]

Everything is evaluated in raw .mdl space (+Z nose, +Y up).  Transforms used:
  * glTF import (Blender Z-up) -> mdl: (x, y, z)_mdl = (bx, bz, -by)
  * raw .cvh hull vertices / ellipse -> mdl: negate Z (measured; equals HitTest::Load x-flip + render RY(pi))
  * raw .cvh frame -> mdl: position (x, y, -z); forward (-fx, -fy, fz)   (HitTest.cpp:796-800 + RY(pi))
  * .mdl frames (thrust/smoke/trail/wepemt...) are already mdl space; their 'forward' points to the rear.
Rules that say "no worse than native" run the same measurement on the native mesh and compare.
"""
import bpy, bmesh, sys, json, math, os, argparse, tempfile
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

ap = argparse.ArgumentParser()
ap.add_argument("--native", required=True); ap.add_argument("--side", required=True)
ap.add_argument("--remodel", required=True)
ap.add_argument("--kind", choices=["ship", "station", "missile", "probe", "pickup", "prize", "asteroid"], required=True,
                help="missile/probe/pickup/prize = RULES section P prop profile (no shields, cockpit, docking, trail)")
ap.add_argument("--length", type=float, default=0.0, help="ship hull length (game units)")
ap.add_argument("--station-radius", type=float, default=0.0)
ap.add_argument("--dock-radius", type=float, default=25.0, help="largest docking ship radius (game units)")
ap.add_argument("--exit-speed", type=float, default=50.0, help="core float constant 4")
ap.add_argument("--json")
ap.add_argument("--no-silhouette", action="store_true")
A = ap.parse_args(sys.argv[sys.argv.index("--") + 1:])

side = json.load(open(A.side))
col = side["collision"]
R = col["radius"]                      # collision radius, model units
results = []                           # (id, status, message)
def res(rid, ok, msg, warn=False):
    results.append((rid, "PASS" if ok else ("WARN" if warn else "FAIL"), msg))

# ------------------------------------------------------------------ mesh loading
def load(glb):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=glb)
    P, T, M = [], [], []
    for o in bpy.data.objects:
        if o.type != "MESH" or "lod" in o.name.lower():
            continue
        me = o.data; mw = o.matrix_world; base = len(P)
        for v in me.vertices:
            w = mw @ v.co; P.append((w.x, w.z, -w.y))
        me.calc_loop_triangles()
        for t in me.loop_triangles:
            T.append(tuple(base + i for i in t.vertices))
            mat = me.materials[t.material_index].name if me.materials else ""
            M.append(mat.split(".")[0].lower())
    P = np.array(P, dtype=np.float64); T = np.array(T, dtype=np.int64)
    bvh = BVHTree.FromPolygons([Vector(p) for p in P], [tuple(t) for t in T])
    return {"P": P, "T": T, "M": np.array(M), "bvh": bvh, "C": surface_colours()}

def surface_colours():
    """Per-triangle (area, sRGB colour) of the surface as drawn: texture sampled at the triangle's UV centroid
    when the material has an image, else the material base colour (linear -> sRGB). Skips emissive/see-through
    roles (glass, glow, exhaust, navlens, cockpit) and LOD meshes. Used by G4."""
    out = []; cache = {}
    def tex_of(mat):
        if mat is None or not mat.use_nodes: return None
        for n in mat.node_tree.nodes:
            if n.type == "TEX_IMAGE" and n.image and n.image.size[0] > 0:
                im = n.image
                if im.name not in cache:
                    w, h = im.size; px = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(px)
                    cache[im.name] = (px.reshape(h, w, 4)[..., :3], w, h)
                return cache[im.name]
        return None
    def base_srgb(mat):
        b = mat.node_tree.nodes.get("Principled BSDF") if (mat and mat.use_nodes) else None
        c = np.array(b.inputs["Base Color"].default_value[:3]) if b else np.array([.5, .5, .5])
        return np.where(c <= 0.0031308, 12.92 * c, 1.055 * np.power(np.clip(c, 0, None), 1 / 2.4) - 0.055)
    for o in bpy.data.objects:
        if o.type != "MESH" or "lod" in o.name.lower(): continue
        me = o.data; me.calc_loop_triangles(); uv = me.uv_layers.active.data if me.uv_layers else None
        mw = o.matrix_world
        for t in me.loop_triangles:
            mat = me.materials[t.material_index] if me.materials else None
            role = (mat.name.split(".")[0].lower() if mat else "")
            if role in ("glass", "glow", "exhaust", "navlens", "cockpit"): continue
            a = (mw @ me.vertices[t.vertices[1]].co - mw @ me.vertices[t.vertices[0]].co).cross(
                 mw @ me.vertices[t.vertices[2]].co - mw @ me.vertices[t.vertices[0]].co).length / 2
            tx = tex_of(mat)
            if tx is not None and uv is not None:
                img, w, h = tx
                u = sum(uv[li].uv[0] for li in t.loops) / 3 % 1.0; v = sum(uv[li].uv[1] for li in t.loops) / 3 % 1.0
                col = img[min(int(v * h), h - 1), min(int(u * w), w - 1)]
            else:
                col = base_srgb(mat)
            out.append((a, *col))
    return np.array(out) if out else np.zeros((0, 4))

nat = load(A.native)
rem = load(A.remodel)

def tri_bvh(mesh, mask):
    T = mesh["T"][mask]
    if len(T) == 0:
        return None
    return BVHTree.FromPolygons([Vector(p) for p in mesh["P"]], [tuple(t) for t in T])

# ------------------------------------------------------------------ transforms
def cvh_pos(p): return Vector((p[0], p[1], -p[2]))
def cvh_fwd(f): return Vector((-f[0], -f[1], f[2])).normalized()
frames = {f["name"]: f for f in col.get("frames", [])}
mdlframes = {f["name"]: f for f in side.get("mdlFrames", []) if f.get("name")}

# ------------------------------------------------------------------ B2 size
bn0, bn1 = nat["P"].min(0), nat["P"].max(0); br0, br1 = rem["P"].min(0), rem["P"].max(0)
span = (br1 - br0) / (bn1 - bn0) * 100 - 100
# B2 amendment 2026-12-19: native data can put a required point (weapon muzzle, attached nav light) outside the
# native mesh; D1/L2 then force geometry there. The upper limit per axis also covers the span of those points
# (pulled in by their own 2 % R tolerance); the lower limit stays native - 3 %.
_req = []
for _m in side.get("mounts", []):
    if _m["kind"] == "Weapon":
        _fr = {f["name"]: f for f in col.get("frames", [])}.get(_m["nativeName"])
        _req.append(np.array(cvh_pos(_fr["position"]) if _fr else _m["position"], float))
_Rr = col["radius"]
for _l in side.get("lights", []):
    _p = np.array(_l["position"], float)
    if np.linalg.norm(_p) > 1e-6: _req.append(_p)
if _req:
    _Q = np.vstack(_req + [bn0, bn1]); q0 = _Q.min(0) + 0.02 * _Rr; q1 = _Q.max(0) - 0.02 * _Rr
    allow_hi = np.maximum(3.0, ((q1 - q0) / (bn1 - bn0) * 100 - 100) + 0.5)
else:
    allow_hi = np.full(3, 3.0)
res("B2 size", np.all(span >= -3.0) and np.all(span <= allow_hi),
    "span change X %+.2f%% Y %+.2f%% Z %+.2f%% (limit -3%% .. +%.1f/+%.1f/+%.1f%%, upper widened only to reach native mounts/lights)"
    % (tuple(span) + tuple(allow_hi)))

# ------------------------------------------------------------------ collision hulls (mdl space)
hulls = []
for h in col.get("hulls", []):
    bm = bmesh.new()
    for v in h["vertices"]:
        bm.verts.new(cvh_pos(v["p"]))
    bmesh.ops.convex_hull(bm, input=bm.verts)
    bm.normal_update()
    c = sum((v.co for v in bm.verts), Vector()) / len(bm.verts)
    planes = []
    for f in bm.faces:
        n = f.normal.copy(); d = n.dot(f.verts[0].co)
        if n.dot(c) > d: n, d = -n, -d
        planes.append((np.array(n), d))
    hulls.append(planes); bm.free()

def hull_sdist(P):
    """Signed distance (approx, >0 outside) of points P to the union of convex hulls."""
    best = np.full(len(P), np.inf)
    for planes in hulls:
        N = np.array([n for n, _ in planes]); D = np.array([d for _, d in planes])
        best = np.minimum(best, (P @ N.T - D).max(1))
    return best

def nearest_native(P):
    out = np.empty((len(P), 3))
    for i, p in enumerate(P):
        hit = nat["bvh"].find_nearest(Vector(p)); out[i] = hit[0]
    return out

def relative_overhang(rid, field, tol, unit):
    """Remodel vertices outside a field (>0) are allowed only where the nearest native surface point
    is at least as far outside, minus tol."""
    fr = field(rem["P"]); out = fr > 0
    fn_native = field(nat["P"])
    bad = 0; worst = 0.0
    if out.any():
        idx = np.nonzero(out)[0]
        if len(idx) > 20000:
            idx = idx[np.linspace(0, len(idx) - 1, 20000).astype(int)]
        nn = nearest_native(rem["P"][idx]); fn = field(nn)
        excess = fr[idx] - np.maximum(fn, 0) - tol
        bad = int((excess > 0).sum()); worst = float(max(excess.max(), 0))
    res(rid, bad == 0,
        "outside: remodel %.1f%% of verts (max %.4f %s) vs native %.1f%% (max %.4f); verts beyond native+tol: %d (worst by %.4f)"
        % (100 * out.mean(), fr.max(), unit, 100 * (fn_native > 0).mean(), fn_native.max(), bad, worst))

if hulls:
    relative_overhang("C2 convex hulls", hull_sdist, 0.01 * R, "units")

ee = col.get("ellipseEquation")
if A.kind == "ship" and ee:
    E = np.array(ee)
    def ell(P): return np.sqrt(((P / E) ** 2).sum(1)) - 1.0
    relative_overhang("C1 shield ellipsoid", ell, 0.02, "norm")

rr = np.sqrt((rem["P"] ** 2).sum(1)).max(); rn = np.sqrt((nat["P"] ** 2).sum(1)).max()
res("C3 radius", rr <= max(R, rn) * 1.0001, "max vertex radius %.4f vs collision R %.4f (native max %.4f)" % (rr, R, rn))

# ------------------------------------------------------------------ C4 silhouette (8 ortho views)
def silhouettes():
    views = {"front": (0, 0, 1), "back": (0, 0, -1), "left": (-1, 0, 0), "right": (1, 0, 0),
             "top": (0, 1, 0), "bottom": (0, -1, 0), "iso": (1, 1, 1), "iso_rear": (-1, 1, -1)}
    allP = np.vstack([nat["P"], rem["P"]]); c = (allP.min(0) + allP.max(0)) / 2
    ext = np.sqrt(((allP - c) ** 2).sum(1)).max() * 2.1
    out = {}
    for name, d in views.items():
        d = np.array(d, float); d /= np.linalg.norm(d)
        up = np.array([0, 1, 0.]) if abs(d[1]) < 0.9 else np.array([0, 0, 1.])
        u = np.cross(up, d); u /= np.linalg.norm(u); v = np.cross(d, u)
        masks = []
        for mesh in (nat, rem):
            img = np.zeros((256, 256), bool)
            Q = mesh["P"] - c
            xy = np.stack([Q @ u, Q @ v], 1) / ext * 256 + 128
            for t in mesh["T"]:
                a, b, cc = xy[t[0]], xy[t[1]], xy[t[2]]
                x0, y0 = np.floor(np.minimum(np.minimum(a, b), cc)).astype(int)
                x1, y1 = np.ceil(np.maximum(np.maximum(a, b), cc)).astype(int)
                x0, y0 = max(x0, 0), max(y0, 0); x1, y1 = min(x1, 255), min(y1, 255)
                if x1 < x0 or y1 < y0: continue
                gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + .5, np.arange(y0, y1 + 1) + .5)
                det = (b[1] - cc[1]) * (a[0] - cc[0]) + (cc[0] - b[0]) * (a[1] - cc[1])
                if abs(det) < 1e-12:
                    continue
                l1 = ((b[1] - cc[1]) * (gx - cc[0]) + (cc[0] - b[0]) * (gy - cc[1])) / det
                l2 = ((cc[1] - a[1]) * (gx - cc[0]) + (a[0] - cc[0]) * (gy - cc[1])) / det
                inside = (l1 >= 0) & (l2 >= 0) & (l1 + l2 <= 1)
                img[y0:y1 + 1, x0:x1 + 1] |= inside
            masks.append(img)
        n, r = masks
        cover = (n & r).sum() / max(n.sum(), 1); added = (r & ~n).sum() / max(n.sum(), 1)
        out[name] = (cover, added)
    return out

if not A.no_silhouette:
    sil = silhouettes()
    worst_cover = min(v[0] for v in sil.values()); worst_add = max(v[1] for v in sil.values())
    res("C4 silhouette", worst_cover >= 0.95 and worst_add <= 0.05,
        "worst view: covers %.1f%% of native (>=95), adds %.1f%% (<=5); " % (100 * worst_cover, 100 * worst_add)
        + ", ".join("%s %.0f/%.0f" % (k, 100 * v[0], 100 * v[1]) for k, v in sil.items()))

# ------------------------------------------------------------------ helpers for points
mats = rem["M"]
def mat_bvh(names):
    return tri_bvh(rem, np.isin(mats, names))
solid_names = [m for m in set(mats) if m not in ("glass", "cockpit", "navlens", "exhaust", "glow")]
bvh_all = rem["bvh"]
def near(bvh, p):
    if bvh is None: return float("inf")
    h = bvh.find_nearest(Vector(p)); return h[3] if h[0] else float("inf")
def ray(bvh, p, d, dist):
    if bvh is None: return None
    h = bvh.ray_cast(Vector(p), Vector(d), dist); return h[3] if h[0] else None

# ------------------------------------------------------------------ D1 weapons, D2 turrets, D4 cockpit
for m in side.get("mounts", []):
    kind, name = m["kind"], m["nodeName"]
    fr = frames.get(m["nativeName"])
    pos = cvh_pos(fr["position"]) if fr else Vector(m["position"])
    if kind == "Weapon":
        fwd = cvh_fwd(fr["forward"]) if fr else Vector((0, 0, 1))
        dn = near(bvh_all, pos)
        front = ray(bvh_all, pos + fwd * 0.02 * R, fwd, 0.05 * R)
        # D1 amendment 2026-12-19: some native mounts float off the native mesh (and outside its collision); then the
        # muzzle only has to be as close as native's own geometry is (+0.5 % R), like floating lights (L2).
        dnat = nat["bvh"].find_nearest(Vector(pos))[3]
        lim = max(0.02 * R, dnat + 0.005 * R)
        res("D1 " + name, dn <= lim and front is None,
            "muzzle: nearest geometry %.4f (<= %.4f%s); clear along fire direction %s for %.3f: %s"
            % (dn, lim, "" if lim == 0.02 * R else ", native itself is %.4f away" % dnat,
               tuple(round(x, 2) for x in fwd), 0.05 * R, "yes" if front is None else "blocked at %.4f" % front))
    elif kind == "Turret":
        dn = near(bvh_all, pos)
        res("D2 " + name, dn <= 0.01 * R * 3, "turret pivot: nearest geometry %.4f (housing expected within %.4f)" % (dn, 0.03 * R))
    elif kind == "Cockpit":
        g = mat_bvh(["glass"])
        dg = near(g, pos)
        res("D4 " + name, dg <= 0.15 * R, "nearest canopy glass %.4f (<= %.4f)" % (dg, 0.15 * R))

# ------------------------------------------------------------------ D3 engines / D6 trail / D7 effect points
thrust = [(n, f) for n, f in mdlframes.items() if "thrust" in n]
smoke = [(n, f) for n, f in mdlframes.items() if "smoke" in n or "rocket" in n]
trailf = [(n, f) for n, f in mdlframes.items() if n == "trail"]
glow_b = mat_bvh(["glow"]); exh_b = mat_bvh(["exhaust"]); solid_b = mat_bvh(solid_names)
nozzle_r = max(0.08 * R, 0.05)
for n, f in thrust:
    p = Vector(f["position"]); rear = Vector(f["forward"]).normalized()
    back = ray(solid_b, p + rear * 0.002 * R, rear, 0.25 * R)
    dn = near(bvh_all, p); de = near(exh_b, p); dg = near(glow_b, p)
    res("D3d " + n, back is None and dn <= nozzle_r,
        "exit open to rear: %s; nearest geometry %.4f (<= %.4f)" % ("yes" if back is None else "blocked at %.4f" % back, dn, nozzle_r))
    res("D3b " + n, de <= nozzle_r, "exhaust mask within %.4f: %s" % (nozzle_r, "%.4f" % de if de < 1e9 else "none"), warn=True)
    res("D3f " + n, dg > nozzle_r, "static glow near nozzle: %s" % ("none" if dg > nozzle_r else "%.4f (engine glow must be `exhaust`, not `glow`)" % dg))
for n, f in smoke:
    p = Vector(f["position"]); rear = Vector(f["forward"]).normalized()
    back = ray(solid_b, p + rear * 0.002 * R, rear, 0.25 * R)
    res("D7 " + n, back is None, "smoke/rocket point open to rear: %s" % ("yes" if back is None else "blocked at %.4f" % back))
for n, f in trailf:
    p = Vector(f["position"]); rear = Vector(f["forward"]).normalized()
    back = ray(solid_b, p + rear * 0.002 * R, rear, 0.5 * R)
    res("D6 trail" if A.kind == "ship" else "D7 trail point", back is None, "trail point clear behind: %s" % ("yes" if back is None else "blocked at %.4f" % back))

# ------------------------------------------------------------------ L lights
lens_b = mat_bvh(["navlens"])
attached = floating = 0
for i, l in enumerate(side.get("lights", [])):
    p = Vector(l["position"])
    if p.length < 1e-6:
        res("L2 Light_%d" % i, True, "native position at origin: broken native data, ignored", warn=True); continue
    dnat = nat["bvh"].find_nearest(p)[3]
    if dnat <= 0.05 * R:
        attached += 1
        dl = near(lens_b, p); dg = near(glow_b, p)
        res("L2 Light_%d" % i, dl <= 0.02 * R,
            "attached: navlens within %.4f: %s%s" % (0.02 * R, "%.4f" % dl if dl < 1e9 else "none",
              "" if dg > 0.02 * R else "; static glow at a blinking light (L4 violation)"))
    else:
        floating += 1
        dr = near(bvh_all, p)
        res("L2 Light_%d" % i, dr > 0.02 * R, "floating (%.3f from native): remodel geometry within %.4f: %s"
            % (dnat, 0.02 * R, "none" if dr > 0.02 * R else "%.4f" % dr))

# ------------------------------------------------------------------ G4 colour level (brightness / saturation vs native)
def colour_stats(C):
    if len(C) == 0: return None
    w = C[:, 0] / C[:, 0].sum(); rgb = np.clip(C[:, 1:4], 0, 1)
    lum = rgb @ np.array([0.2126, 0.7152, 0.0722])
    mx, mn = rgb.max(1), rgb.min(1); sat = np.where(mx > 1e-6, (mx - mn) / np.maximum(mx, 1e-6), 0)
    return float(w @ lum), float(w @ sat)
sn, sr = colour_stats(nat["C"]), colour_stats(rem["C"])
if sn and sr:
    Ln, Sn = sn; Lr, Sr = sr
    okL = Lr <= Ln * 1.20 + 0.03 and Lr >= Ln * 0.70 - 0.03
    okS = Sr <= Sn + 0.12
    res("G4 colour level", okL and okS,
        "area-weighted brightness %.3f vs native %.3f (allowed %.3f-%.3f); saturation %.3f vs native %.3f (max %.3f)"
        % (Lr, Ln, Ln * 0.70 - 0.03, Ln * 1.20 + 0.03, Sr, Sn, Sn + 0.12))
else:
    res("G4 colour level", True, "no native texture/colours to compare", warn=True)

# ------------------------------------------------------------------ E hygiene
P, T = rem["P"], rem["T"]
fin = np.isfinite(P).all()
a = P[T[:, 1]] - P[T[:, 0]]; b = P[T[:, 2]] - P[T[:, 0]]
area = np.linalg.norm(np.cross(a, b), axis=1) / 2
degen = int((area < 1e-10).sum())
res("E2 hygiene", fin and degen == 0, "finite: %s; degenerate triangles: %d of %d" % (fin, degen, len(T)))

# ------------------------------------------------------------------ F1 budget
ntri = len(T)
PROP_BUDGET = {"asteroid": (2_000, 8_000), "missile": (300, 1_500), "probe": (1_000, 4_000), "pickup": (500, 2_000), "prize": (500, 1_500)}
if A.kind in PROP_BUDGET:
    (lo, hi), cls = PROP_BUDGET[A.kind], A.kind
elif A.kind == "station":
    lo, hi, cls = 100_000, 200_000, "station"
else:
    L = A.length
    lo, hi, cls = ((20_000, 40_000, "fighter/scout") if L < 20 else (30_000, 60_000, "bomber/gunship") if L < 40
                   else (50_000, 90_000, "corvette/constructor") if L < 100 else (80_000, 150_000, "cruiser/carrier"))
res("F1 budget", lo <= ntri <= hi, "%d triangles, class %s (%d-%d)" % (ntri, cls, lo, hi))

# ------------------------------------------------------------------ H5 cockpit (ships)
ck = next((m for m in side.get("mounts", []) if m["kind"] == "Cockpit"), None)
if A.kind == "ship" and ck:
    fr = frames.get(ck["nativeName"])
    eye = cvh_pos(fr["position"]) if fr else Vector(ck["position"])
    fwd = cvh_fwd(fr["forward"]) if fr else Vector((0, 0, 1))
    rv = 0.06 * R
    sv = np.unique(rem["T"][np.isin(rem["M"], solid_names)].ravel())
    inside = int((np.linalg.norm(rem["P"][sv] - np.array(eye), axis=1) < rv).sum())
    res("H5b cockpit volume", inside == 0, "solid (non-glass/cockpit) vertices within %.3f of the eye: %d" % (rv, inside))
    # view cone: 45 deg half angle, rays blocked by solid geometry within 0.6 R
    up = Vector((0, 1, 0)); right = fwd.cross(up).normalized(); up2 = right.cross(fwd)
    n = 0; blocked = 0
    for k in range(0, 6):
        ang = math.radians(45) * k / 5
        for j in range(16 if k else 1):
            ph = 2 * math.pi * j / 16
            d = (fwd * math.cos(ang) + (right * math.cos(ph) + up2 * math.sin(ph)) * math.sin(ang)).normalized()
            n += 1
            if ray(solid_b, eye + d * 0.001, d, 0.6 * R) is not None: blocked += 1
    res("H5c cockpit view", blocked / n <= 0.15, "forward 45-degree cone: %d of %d rays blocked by solid geometry (<= 15%%)" % (blocked, n), warn=True)

# ------------------------------------------------------------------ D5 stations
if A.kind == "station":
    scale = A.station_radius / R if A.station_radius else 1.0
    # bays: garage<N>A..E boxes
    import re
    bays = {}
    for nme, f in frames.items():
        mm = re.match(r"(cap)?garage(\d)([A-E])$", nme)
        if mm: bays.setdefault((mm.group(1) or "") + mm.group(2), {})[mm.group(3)] = f
    def corridor_block(mesh_bvh, A_, d, length, rad):
        hits = 0; n = 0; first = None
        u = d.orthogonal().normalized(); v = d.cross(u)
        for k in range(0, 9):
            for j in range(12 if k else 1):
                ang = 2 * math.pi * j / 12; r = rad * k / 8
                o = A_ + (u * math.cos(ang) + v * math.sin(ang)) * r + d * 0.01
                h = mesh_bvh.ray_cast(o, d, length); n += 1
                if h[0]:
                    hits += 1; first = h[3] if first is None else min(first, h[3])
        return hits, n, first
    for key, fs in sorted(bays.items()):
        pts = np.array([list(cvh_pos(f["position"])) for f in fs.values()])
        lo3, hi3 = pts.min(0) + 0.5, pts.max(0) - 0.5
        C = (P[T[:, 0]] + P[T[:, 1]] + P[T[:, 2]]) / 3
        inb = int(np.all((C > lo3) & (C < hi3), 1).sum())
        res("D5d bay %s" % key, inb == 0, "triangles inside bay box: %d" % inb)
        if "A" in fs:
            Ap = cvh_pos(fs["A"]["position"]); d = cvh_fwd(fs["A"]["forward"])
            Rapp = (A.dock_radius + A.station_radius + 10) / scale
            bb = Ap.dot(d); cc = Ap.dot(Ap) - Rapp * Rapp
            t = math.sqrt(max(bb * bb - cc, 0)) - bb
            rad = (A.dock_radius + 6.3) / scale
            hr, n, fr_ = corridor_block(rem["bvh"], Ap, d, t, rad)
            hn, _, fn_ = corridor_block(nat["bvh"], Ap, d, t, rad)
            ok = hr <= hn and (fr_ is None or fn_ is None and False or fr_ >= (fn_ if fn_ is not None else 0) - 1e-6)
            res("D5e approach %s" % key, hr <= hn,
                "corridor %.1f long, radius %.2f: blocked rays remodel %d vs native %d of %d (first block %.3f vs %.3f)"
                % (t, rad, hr, hn, n, fr_ if fr_ is not None else -1, fn_ if fn_ is not None else -1))
    for nme, f in sorted(frames.items()):
        if not nme.startswith("launch"): continue
        Lp = cvh_pos(f["position"]); d = cvh_fwd(f["forward"])
        length = (A.dock_radius + A.exit_speed * 0.85 + 5) / scale
        rad = A.dock_radius / scale
        hr, n, fr_ = corridor_block(rem["bvh"], Lp, d, length, rad)
        hn, _, _ = corridor_block(nat["bvh"], Lp, d, length, rad)
        res("D5b %s" % nme, hr <= hn, "launch corridor %.2f long, radius %.2f, dir %s: blocked rays remodel %d vs native %d of %d"
            % (length, rad, tuple(round(x, 2) for x in d), hr, hn, n))

# ------------------------------------------------------------------ report
order = {"FAIL": 0, "WARN": 1, "PASS": 2}
nf = sum(1 for r in results if r[1] == "FAIL"); nw = sum(1 for r in results if r[1] == "WARN")
print("REMODEL-CHECK %s vs %s: %d checks, %d FAIL, %d WARN" % (os.path.basename(A.remodel), os.path.basename(A.native), len(results), nf, nw))
for rid, st, msg in sorted(results, key=lambda r: order[r[1]]):
    print("REMODEL-CHECK  %-4s %-24s %s" % (st, rid, msg))
if A.json:
    json.dump({"remodel": A.remodel, "native": A.native, "fail": nf, "warn": nw,
               "results": [{"id": r, "status": s, "message": m} for r, s, m in results]}, open(A.json, "w"), indent=1)

import os as _os
sys.stdout.flush(); sys.stderr.flush()
_os._exit(0)
