"""Per-model brief generator for Sculta remodels (rules: RULES-draft.md). Run inside Blender:

  blender -b --factory-startup -P gen.py -- --ws <workspace> --model <stem> --kind ship|station \
      --type-id <core id> --core <core2txt dir> [--style styles/x.md] [--notes notes/<stem>.md]

The workspace must already hold ref/<stem>.glb + ref/<stem>.glbside.json + ref/views/ (setup.sh does it).
Writes <ws>/BRIEF.md. All positions are raw .mdl space (+Z nose, +Y up), same transforms as the checker.
"""
import bpy, sys, os, json, csv, math, argparse
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

ap = argparse.ArgumentParser()
ap.add_argument("--ws", required=True); ap.add_argument("--model", required=True)
ap.add_argument("--kind", choices=["ship", "station"], required=True)
ap.add_argument("--type-id", required=True); ap.add_argument("--core", required=True)
ap.add_argument("--style"); ap.add_argument("--notes")
ap.add_argument("--checker", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "remodel-check", "check.py"))
A = ap.parse_args(sys.argv[sys.argv.index("--") + 1:])
ws, stem = A.ws, A.model
side = json.load(open(f"{ws}/ref/{stem}.glbside.json")); col = side["collision"]; R = col["radius"]

# ---- core row
table = "TypesOfShips.csv" if A.kind == "ship" else "TypesOfStations.csv"
rows = list(csv.reader(open(os.path.join(A.core, table)), delimiter="\t")); h = rows[0]
row = next(r for r in rows[1:] if r[0] == A.type_id)
name = row[h.index("NAME")]
length = float(row[h.index("LENGTH")]) if A.kind == "ship" else 0.0
st_radius = float(row[h.index("RADIUS")]) if A.kind == "station" else 0.0
# largest docking ship (non-capital hulls) for station corridors
srows = list(csv.reader(open(os.path.join(A.core, "TypesOfShips.csv")), delimiter="\t")); sh = srows[0]
dock_r = max(float(r[sh.index("LENGTH")]) / 2 for r in srows[1:] if float(r[sh.index("LENGTH")]) < 100)
consts = {r[0]: r[1] for r in csv.reader(open(os.path.join(A.core, "Constants.csv")), delimiter="\t")}
exit_speed = float(consts.get("4", 50))

# ---- native mesh
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=f"{ws}/ref/{stem}.glb")
P, T, meshes = [], [], []
for o in bpy.data.objects:
    if o.type != "MESH": continue
    lod = "lod" in o.name.lower()
    o.data.calc_loop_triangles(); meshes.append((o.name, len(o.data.loop_triangles), lod))
    if lod: continue
    base = len(P); mw = o.matrix_world
    P += [(lambda w: (w.x, w.z, -w.y))(mw @ v.co) for v in o.data.vertices]
    T += [tuple(base + i for i in t.vertices) for t in o.data.loop_triangles]
P = np.array(P); bvh = BVHTree.FromPolygons([Vector(p) for p in P], T)
bb0, bb1 = P.min(0), P.max(0); ntri = len(T)

def cvh_pos(p): return (p[0], p[1], -p[2])
def cvh_fwd(f): return (-f[0], -f[1], f[2])
def f3(v): return "%.3f, %.3f, %.3f" % tuple(v)
def d3(v):
    n = math.sqrt(sum(x * x for x in v)) or 1; return "%+.2f, %+.2f, %+.2f" % tuple(x / n for x in v)
frames = {f["name"]: f for f in col.get("frames", [])}
mdlf = {f["name"]: f for f in side.get("mdlFrames", []) if f.get("name")}

# ---- budget
if A.kind == "station":
    lo, hi, cls = 100_000, 200_000, "station"
else:
    lo, hi, cls = ((20_000, 40_000, "fighter/scout") if length < 20 else (30_000, 60_000, "bomber/gunship") if length < 40
                   else (50_000, 90_000, "corvette/constructor") if length < 100 else (80_000, 150_000, "cruiser/carrier"))

# ---- tables
mount_rows = []
for m in side.get("mounts", []):
    fr = frames.get(m["nativeName"]); mf = mdlf.get(m["nativeName"])
    if fr:
        pos, d, src = cvh_pos(fr["position"]), cvh_fwd(fr["forward"]), "points "
    else:
        pos, d, src = m["position"], [-x for x in mf["forward"]] if mf else m["forward"], "points "
    role = {"Weapon": "gun/launcher muzzle (D1)", "Turret": "turret gun pivot (D2)", "Cockpit": "cockpit eye point (H5a)",
            "MainEngine": "engine nozzle exit (D3)" if "thrust" in m["nativeName"] else "trail point (D6)",
            "Thruster": "smoke point at a nozzle (D7)", "DockingEntrance": "landing bay plane (D5d)",
            "DockingExit": "launch point (D5a)"}.get(m["kind"], m["kind"])
    if m["kind"] in ("MainEngine", "Thruster") and mf:
        d = mf["forward"]; dirtxt = "exhaust → %s" % d3(d)
    elif m["kind"] == "Weapon":
        dirtxt = "fires → %s" % d3(d)
    elif m["kind"] == "DockingExit":
        dirtxt = "ships fly out → %s" % d3(d)
    elif m["kind"] == "Cockpit":
        dirtxt = "looks → %s" % d3(d)
    else:
        dirtxt = d3(d)
    mount_rows.append("| %s | `%s` | %s | %s | %s |" % (m["nodeName"], m["nativeName"], f3(pos), dirtxt, role))

light_rows = []; nfl = natt = 0
for i, l in enumerate(side.get("lights", [])):
    p = l["position"]; c = l["color"]
    cname = ("red" if c[0] > .8 and c[1] < .3 else "green" if c[1] > .8 and c[0] < .3 else
             "white" if min(c[:3]) > .8 else "blue" if c[2] > .8 else "rgb(%.2f,%.2f,%.2f)" % tuple(c[:3]))
    if math.sqrt(sum(x * x for x in p)) < 1e-6:
        kind = "broken native data (at origin): ignore"
    else:
        dn = bvh.find_nearest(Vector(p))[3]
        if dn <= 0.05 * R: kind = "attached: `navlens` fixture here, lens colour %s" % cname; natt += 1
        else: kind = "**floating** (%.2f off the hull): leave in open space, no geometry near it" % dn; nfl += 1
    light_rows.append("| Light_%d | %s | %s | %s |" % (i, cname, f3(p), kind))

thrusts = [n for n in mdlf if "thrust" in n]
eye = next((m for m in side.get("mounts", []) if m["kind"] == "Cockpit"), None)
style = open(A.style).read().strip() if A.style else "(no faction style sheet yet)"
notes = open(A.notes).read().strip() if A.notes else "(none)"
ee = col.get("ellipseEquation")
views = sorted(os.listdir(f"{ws}/ref/views"))
texs = [v for v in views if v.startswith("texture_")]
cmd_kind = (f"--kind ship --length {length}" if A.kind == "ship"
            else f"--kind station --station-radius {st_radius} --dock-radius {dock_r} --exit-speed {exit_speed}")
checker_cmd = (f"/snap/blender/current/blender -b -noaudio --factory-startup -P {A.checker} -- --native ref/{stem}.glb "
               f"--side ref/{stem}.glbside.json --remodel work/{stem}.glb {cmd_kind} --json work/check.json")

out = f"""# Remodel brief: {name} (`{stem}`, {A.kind} type {A.type_id})

Generated by `tools/brief-gen/gen.py` from the model's own native data. Rules: `RULES.md` in this workspace (rule ids in
brackets). You are working in `{ws}` (a private scratch workspace, not a game repo). Do not touch any other
directory except /tmp. Do not install anything. Never `git stash`.

## Goal

Build a new, much more detailed model of the native **{name}** as a **Sculta** script. Same silhouette,
proportions, part layout and asymmetry as the native model; added detail only [H1]. It must still read as the
same {A.kind} next to the original. Where the low-poly original is ambiguous, follow its texture and say so in
the report [H3].

**The checker decides.** Run it often (command below). Finish only when it reports **0 FAIL**; explain every WARN
in the report. The checker compares against the native model, so most limits are "no worse than native".

## The tool: Sculta 0.4.7

- Binary `~/.local/bin/sculta` (full path). Read `~/.local/bin/sculta spec` first, then the topics you need
  (`--topic deform|curves|uv|remesh|scene`).
- Build: `~/.local/bin/sculta eval --strict --scene --out work/{stem}.glb --render work/renders/NAME.png --view iso --size 1400 work/{stem}.sculta`
  (`--view front|back|left|right|top|iso|quad`). Look at every render and compare with `ref/views/`.
- `~/.local/bin/sculta lint work/{stem}.sculta`: clean except `PART_INTERSECTION` between separate parts [E4].
- Keep strict mode; if a boolean reports `SCULTA_BOOLEAN_APPROXIMATE`, change the geometry.
- Pitfalls: `| pivot((0,0,0))` on every part; `mirror` keeps the source (use `scale(-1,1,1)` for a mirrored copy);
  open `revolve` profiles close to the axis; limits 2048 macro calls / 8192 comprehension iterations.

## Frame [B1]

The exported GLB must be in raw native `.mdl` space, exactly like `ref/{stem}.glb`: **+Z = nose, +Y = up**, same
X sign. Sculta is Z-up and converts on GLB export; work out the mapping and prove it with the checker (it fails on
a wrong frame). All coordinates in this brief are in that space, in model units.

## Reference (`ref/`)

- `ref/{stem}.glb`: native model, {ntri} triangles in the full-detail meshes
  ({", ".join("%s %d%s" % (n, t, " (LOD)" if l else "") for n, t, l in meshes)}).
  Bounding box x {bb0[0]:.3f} … {bb1[0]:.3f}, y {bb0[1]:.3f} … {bb1[1]:.3f}, z {bb0[2]:.3f} … {bb1[2]:.3f}.
- `ref/views/tex_*.png` (textured) and `clay_*.png` (shape) from 8 directions. Camera names follow Blender axes,
  not the ship; orient yourself with the iso views and the mounts.
- Native texture(s): {", ".join("`ref/views/%s`" % t for t in texs) or "(none)"}. Use them for where plates,
  markings, windows and lights go. Do not copy their engine glow colour (see Engines).
- `ref/{stem}.glbside.json`: native sidecar (mounts, lights, collision). Do not edit.

## Size and collision [B2, C1-C4]

Collision stays native; your mesh must fit it **no worse than the native mesh does** (the checker measures both):
- Bounding box within 3 % of native on every axis.
- Collision radius R = {R:.4f}: no vertex beyond it [C3].
- Convex collision hulls: a vertex may be outside them only where the native mesh is too, plus {0.01 * R:.4f} [C2].
{"- Shield ellipsoid (x/%.3f)²+(y/%.3f)²+(z/%.3f)² ≤ 1: stay inside wherever native does, + 0.02 [C1]." % tuple(ee) if (ee and A.kind == "ship") else ""}
- Silhouette from 8 views: cover ≥ 95 % of native, add ≤ 5 % [C4]. **Previous remodels all failed this by being
  slightly fatter than native (7-14 % added): stay inside the native outline.**

## Mounts and effect points [D1-D7]

These points are fixed; build the geometry around them. Directions are unit vectors in mdl space.

| Node | Native name | Position | Direction | Role |
|---|---|---|---|---|
{chr(10).join(mount_rows)}

- Weapons [D1]: a visible gun or launcher whose muzzle is within {0.02 * R:.4f} of the point, nothing solid in
  front of it for {0.05 * R:.4f} along the fire direction.
- Engines [D3]: {len(thrusts)} thrust point(s) ({", ".join("`%s`" % t for t in thrusts) or "none"}). One nozzle per thrust
  point, its exit plane at the point, **open to the rear** (nothing solid behind it for {0.25 * R:.4f}). Nozzle
  interior in material `exhaust`: **neutral white, never coloured, never `glow`**. The game draws the engine glow,
  trail and afterburner particles at these points and colours the `exhaust` mask by throttle at runtime.
- Smoke points [D7] and the trail point [D6]: clear behind (no solid geometry within {0.25 * R:.4f} / {0.5 * R:.4f}).
{"- Landing bays [D5d-g]: no geometry inside each bay's box (its `garage` points, shrunk 0.5); approach corridor from point A outward (ships up to radius %.1f game units, station scale %.3f) no more blocked than native; approach lights stay visible." % (dock_r, st_radius / R) if A.kind == "station" else ""}
{"- Launch exits [D5a-b]: a visible launch door or tube mouth at each launch point, and the launch corridor (along the direction above, length (largest ship radius + exit speed × 0.85 + 5) / scale) must be **open**: no door panels or rim structure across it." if A.kind == "station" else ""}

## Lights [L1-L7]

{natt} attached, {nfl} floating. The game draws the blinking light itself, at the native position and colour.

| Light | Colour | Position | What to build |
|---|---|---|---|
{chr(10).join(light_rows) if light_rows else "| (none) | | | no nav-light fixtures |"}

- Attached lights: a small housing + lens in material **`navlens`**, coloured like the record, centre within
  {0.02 * R:.4f} of the point, facing out, not buried. **Never static `glow` at a nav-light point.**
- Floating lights (runway/approach): no geometry within {0.02 * R:.4f}; don't hide them.
- Painted lights from the texture (windows, light dots) become static `glow` geometry [L6].

## Cockpit base [H5] (ships)

{"Eye point = `%s` at %s, looking %s." % (eye["nodeName"], f3(cvh_pos(frames[eye["nativeName"]]["position"]) if eye["nativeName"] in frames else eye["position"]), d3(cvh_fwd(frames[eye["nativeName"]]["forward"]) if eye["nativeName"] in frames else (0, 0, 1))) if eye else "No cockpit point."}
- Reserved volume: no solid (non-`glass`/`cockpit`) vertex within {0.06 * R:.4f} of the eye [H5b].
- Clear forward view: in a 45° cone from the eye, at most 15 % of rays may hit solid geometry within {0.6 * R:.4f};
  only thin canopy frame struts may cross it [H5c].
- Canopy: a separate closed part in material `glass` [H5d]. Optional simple interior (seat, console, stick) in
  material `cockpit`, ≤ ~2 % of the budget [H5e]. List pivot positions for stick, throttle and seat in the report
  [H5f].

## Materials [G1] (named exactly)

`hull` main plating · `trim` darker secondary plates/frames · `metal` bare metal (barrels, nozzle bells, pipes) ·
`glass` canopy/windows · `glow` static emissive only (painted lights, windows) · `exhaust` nozzle interiors
(neutral white) · `navlens` nav-light lenses (record colour) · `cockpit` interior · `marking` raised/inset marking
plates (only markings the native texture shows, ≥ {0.002 * R:.4f} off the surface) [H4].
Colours follow the native texture's palette. **Colour level [G4]: the checker fails a model whose average brightness or saturation is above native**
(sample the native texture's actual pixels, not the idea of the colour). Flat colour reads brighter than a grimy
texture of the same average: split large areas into plates with slightly varied shades and darker seams. Run `unwrap()` on every part.

## Budget [F1]

{cls}: **{lo:,}–{hi:,} triangles** (native {ntri}). Spend them on silhouette bevels, nozzles, canopy and fixtures
first, then surface detail. Too many triangles fails the check.

## Faction style [H2]

{style}

## Notes for this model

{notes}

## The checker

```
{checker_cmd}
```

Run it after every significant change. It prints one line per rule (PASS/WARN/FAIL with numbers) and writes
`work/check.json`. If it cannot run in your sandbox, write your own equivalent measurements in plain Python and
say so in the report.

## Deliverables

- `work/{stem}.sculta`: readable, commented by part, `def` helpers for repeated parts.
- `work/{stem}.glb` (exported with `--scene`), `work/renders/*.png`, `work/check.json` + checker output.
- `work/compare_<view>.png` for iso, iso_rear, top and one side: native view next to yours.
- `work/REPORT.md` with exactly these sections: `## Result` (triangles, checker output, lint), `## How it maps to
  the original`, `## Problems` (exact error texts, workarounds), `## Next`.

Commit as you go with clear messages. If `.git` is read-only in your sandbox, write a git bundle of your commits to
`work/{stem}.bundle`.
"""
open(f"{ws}/BRIEF.md", "w").write(out)
print("BRIEF-GEN wrote", f"{ws}/BRIEF.md", "triangles", ntri, "mounts", len(mount_rows), "lights", len(light_rows), "budget", lo, hi)

import os as _os
sys.stdout.flush(); sys.stderr.flush()
_os._exit(0)
