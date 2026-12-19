"""Batch brief generator for props (RULES section P). Run inside Blender:

  blender -b -noaudio --factory-startup -P gen_props.py -- --ws <workspace> --kind missile|probe|pickup|prize \
      --batch '<json list of {"rep": stem, "variants": [stem, ...]}>' --core <core2txt dir> \
      [--style styles/x.md] [--notes notes/x.md] [--title "Missiles A"]

The workspace must hold ref/<stem>.glb + ref/<stem>.glbside.json + ref/views/<stem>/ for every rep AND variant.
Writes <ws>/BRIEF.md. Positions are raw .mdl space (+Z nose, +Y up), same transforms as the checker.
"""
import bpy, sys, os, json, csv, math, argparse, collections
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

ap = argparse.ArgumentParser()
ap.add_argument("--ws", required=True); ap.add_argument("--kind", required=True,
                choices=["missile", "probe", "pickup", "prize"])
ap.add_argument("--batch", required=True); ap.add_argument("--core", required=True)
ap.add_argument("--style"); ap.add_argument("--notes"); ap.add_argument("--title", default="")
ap.add_argument("--checker", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "remodel-check", "check.py"))
A = ap.parse_args(sys.argv[sys.argv.index("--") + 1:])
ws = A.ws; batch = json.loads(A.batch)
BUDGET = {"missile": (300, 1_500), "probe": (1_000, 4_000), "pickup": (500, 2_000), "prize": (500, 1_500)}
lo, hi = BUDGET[A.kind]

# ---- core: which game objects use each model, at which radius
uses = collections.defaultdict(list)
def tsv(name): return list(csv.DictReader(open(os.path.join(A.core, name)), delimiter="\t"))
exp_names = collections.defaultdict(list)
for r in tsv("Expendables.csv"): exp_names[r["EXPENDABLE ID"]].append(r["NAME"].strip())
for table in ("Weapons.csv", "Shields.csv", "Afterburners.csv", "Cloaks.csv", "Packs.csv"):
    for r in tsv(table):
        uses[r["MODEL NAME"].strip().lower()].append((r["NAME"].strip(), ""))
for r in tsv("Expendables.csv"):
    m = r["MODEL NAME"].strip().lower(); nm = r["NAME"].strip()
    if m and all(nm != n for n, _ in uses[m]): uses[m].append((nm, ""))
uses["acs14"].append(("every cash and powerup prize (hard-coded, treasureIGC.cpp:118/153)", ""))
for table in ("ExpendableMissiles.csv", "ExpendableProbes.csv"):
    for r in tsv(table):
        nm = (exp_names.get(r["ID"]) or [r.get("COPY OF NAME", "").strip()])[0]
        uses[r["MODEL NAME"].strip().lower()].append((nm, r.get("RADIUS", "")))

def f3(v): return "%.3f, %.3f, %.3f" % tuple(v)
def d3(v):
    n = math.sqrt(sum(x * x for x in v)) or 1; return "%+.2f, %+.2f, %+.2f" % tuple(x / n for x in v)

def native(stem):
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
    P = np.array(P)
    return P, T, meshes, BVHTree.FromPolygons([Vector(p) for p in P], T)

sections = []; checks = []
for g in batch:
    stem = g["rep"]; variants = g.get("variants", []); kind = g.get("kind", A.kind)
    glo, ghi = BUDGET[kind]
    side = json.load(open(f"{ws}/ref/{stem}.glbside.json")); col = side["collision"]; R = col["radius"]
    P, T, meshes, bvh = native(stem); bb0, bb1 = P.min(0), P.max(0)
    rows = []
    for f in side.get("mdlFrames", []):
        n = f.get("name") or "?"
        role = ("engine nozzle exit: `exhaust` mask, open to the rear (D3)" if "thrust" in n else
                "trail point: keep clear behind (D7)" if n == "trail" else
                "smoke/rocket particles: keep clear behind (D7)" if ("smoke" in n or "rocket" in n) else
                "muzzle (D1)" if "wepemt" in n else "fixed point (D7)")
        rows.append("| `%s` | %s | %s | %s |" % (n, f3(f["position"]), d3(f["forward"]), role))
    lights = side.get("lights", [])
    lrows = ["| Light_%d | %s | rgb(%.2f, %.2f, %.2f) |" % (i, f3(l["position"]), *l["color"][:3]) for i, l in enumerate(lights)]
    used = []
    for s in [stem] + variants:
        u = uses.get(s, [])
        used.append("`%s` (texture `ref/views/%s/texture_*.png`): %s" % (
            s, s, "; ".join(("%s r=%s" % (n, r)) if r else n for n, r in u) or "not referenced by these tables"))
    radii = sorted({float(r) for s in [stem] + variants for _, r in uses.get(s, []) if r})
    if kind in ("pickup", "prize"):
        radii = []
    sizetxt = ("drawn in space as dropped treasure at a FIXED radius of 5 game units (treasureIGC.cpp:193), random"
               " spin (treasureIGC.cpp:181-190): the engine scales your model by 5 / %.3f, so it is small on screen;"
               " big readable shapes first" % R) if kind in ("pickup", "prize") else ("drawn in game at radius %s (game units); the engine scales your model by radius / %.3f, so it must"
               " read from the smallest to the largest of these" % (", ".join("%g" % r for r in radii), R)) if radii else ""
    ee = col.get("ellipseEquation")
    sections.append(f"""### `{stem}`{" (+ " + ", ".join("`%s`" % v for v in variants) + " share this mesh)" if variants else ""}

- Native: {len(T)} triangles ({", ".join("%s %d%s" % (n, t, " LOD" if l else "") for n, t, l in meshes)}).
  Bounding box x {bb0[0]:.3f} … {bb1[0]:.3f}, y {bb0[1]:.3f} … {bb1[1]:.3f}, z {bb0[2]:.3f} … {bb1[2]:.3f}.
  Collision radius R = {R:.4f}; {len(col.get("hulls", []))} convex hull(s).
- Views: `ref/views/{stem}/` (tex_*, clay_*, texture_*).
- Used by: {"; ".join(used)}.
- Size: {sizetxt or "no core radius found"}.
- Points (fixed, build around them):

| Point | Position | Direction | Role |
|---|---|---|---|
{chr(10).join(rows) if rows else "| (none) | | | |"}
{("- Lights (navlens fixture at each, colour = record):" + chr(10) + chr(10) + "| Light | Position | Colour |" + chr(10) + "|---|---|---|" + chr(10) + chr(10).join(lrows)) if lrows else ""}
- Kind `{kind}`: budget **{glo:,}–{ghi:,} triangles**.
- Deliver `work/{stem}.glb`{"".join(", `work/%s.glb`" % v for v in variants)}: {"the SAME geometry, each with the palette of its own native texture (one parameterised Sculta def)" if variants else "one model"}.
""")
    for s in [stem] + variants:
        checks.append(f"/snap/blender/current/blender -b -noaudio --factory-startup -P {A.checker} -- --native ref/{s}.glb "
                      f"--side ref/{s}.glbside.json --remodel work/{s}.glb --kind {kind} --json work/check_{s}.json")

style = open(A.style).read().strip() if A.style else "(no style sheet)"
notes = open(A.notes).read().strip() if A.notes else "(none)"
allstems = [s for g in batch for s in [g["rep"]] + g.get("variants", [])]
out = f"""# Remodel brief: {A.title or A.kind} batch ({len(batch)} meshes, {len(allstems)} game models)

Generated by `tools/brief-gen/gen_props.py`. Rules: `RULES.md` in this workspace (section P for props; rule ids in
brackets). You are working in `{ws}` (a private scratch workspace, not a game repo). Do not touch any other
directory except /tmp. Do not install anything. Never `git stash`.

## Goal

Build new, much more detailed versions of these {A.kind} models as **Sculta** scripts. Each one is a **drop-in
replacement**: the game loads it in place of the native file of the same name, with the native collision, points
and size unchanged. Same silhouette, proportions and part layout as the native model; added detail only [H1].
Where the low-poly original is ambiguous, follow its texture and say so in the report [H3].

**The checker decides.** Run it for every delivered model. Finish only when every model reports **0 FAIL**;
explain every WARN in the report.

## The tool: Sculta 0.4.7

- Binary `~/.local/bin/sculta` (full path). Read `~/.local/bin/sculta spec` first, then the topics you need
  (`--topic deform|curves|uv|remesh|scene`).
- Build: `~/.local/bin/sculta eval --strict --scene --out work/STEM.glb --render work/renders/NAME.png --view iso --size 1400 work/STEM.sculta`
  (`--view front|back|left|right|top|iso|quad`). Look at every render and compare with `ref/views/STEM/`.
- `~/.local/bin/sculta lint work/STEM.sculta`: clean except `PART_INTERSECTION` between separate parts [E4].
- Keep strict mode; if a boolean reports `SCULTA_BOOLEAN_APPROXIMATE`, change the geometry.
- Pitfalls: `| pivot((0,0,0))` on every part; `mirror` keeps the source (use `scale(-1,1,1)` for a mirrored copy);
  open `revolve` profiles close to the axis; limits 2048 macro calls / 8192 comprehension iterations.
- Shared parts (fins, nozzles, seeker heads) as `def` helpers in a shared file if Sculta supports includes,
  otherwise repeated per file.

## Frame and size [B1, B2, C2-C4] (every model)

- Raw native `.mdl` space, exactly like `ref/STEM.glb`: **+Z = nose, +Y = up**, same X sign. Sculta is Z-up and
  converts on GLB export; work out the mapping once and prove it with the checker.
- Bounding box within 3 % of native on every axis; no vertex beyond the collision radius R; outside the native
  convex hulls only where the native mesh is too (+1 % R); silhouette from 8 views covers ≥ 95 % of native and adds
  ≤ 5 %. **Stay inside the native outline.**
- The engine draws each model at the core radius (listed per model) by scaling it, so the same mesh may appear
  tiny or large. Big readable shapes first (body, fins, warhead/seeker, nozzle), fine detail second.

## Engines and points [D3, D7]

- One nozzle per `thrust` point, exit plane at the point, open to the rear (nothing solid behind it for 0.25 R).
  Nozzle interior in material `exhaust`: neutral white, never coloured, never `glow`. The game draws the glow and
  smoke there.
- `trail`, `smoke`, `rocket` points: nothing solid behind them.

## Materials [G1] (named exactly)

`hull` main body · `trim` secondary panels/bands · `metal` bare metal (nozzle bells, rails) · `glass` seeker
windows/lenses · `glow` static emissive only · `exhaust` nozzle interiors (neutral white) · `navlens` light lenses
(record colour) · `marking` raised/inset bands and stencil plates (only what the native texture shows) [H4].
Colours follow each model's own native texture; **identification bands and colour codes (missile types, part tiers) are the item's identity in game: keep them.** **Colour level [G4]: the checker fails a model whose average brightness or saturation is above native**
(sample the native texture's actual pixels, not the idea of the colour). Flat colour reads brighter than a grimy
texture of the same average: split large areas into plates with slightly varied shades and darker seams.
Run `unwrap()` on every part.

## Budget [F1, P3]

**{lo:,}–{hi:,} triangles per model** unless the model's section says otherwise. Many are on screen at once in big fights: spend triangles on silhouette
bevels, fins, nozzle and seeker first.

## Style [H2]

{style}

## Notes for this batch

{notes}

## Models

{chr(10).join(sections)}

## The checker (one run per delivered model)

```
{chr(10).join(checks)}
```

It prints one line per rule (PASS/WARN/FAIL) and writes `work/check_STEM.json`. If it cannot run in your sandbox,
write equivalent measurements in plain Python and say so in the report.

## Deliverables

- `work/<rep>.sculta` per mesh (readable, commented by part, `def` helpers; palette as a parameter where variants
  share the mesh).
- `work/STEM.glb` for every game model listed above ({len(allstems)} files, exported with `--scene`),
  `work/renders/*.png`, `work/check_STEM.json` + checker output for each.
- `work/compare_<rep>.png` per mesh: native iso and iso_rear next to yours, plus one `work/compare_variants.png`
  showing every variant side by side.
- `work/REPORT.md` with exactly these sections: `## Result` (table: model, triangles, FAIL/WARN, lint),
  `## How it maps to the original`, `## Problems` (exact error texts, workarounds), `## Next`.

Commit as you go with clear messages. If `.git` is read-only in your sandbox, write a git bundle of your commits to
`work/batch.bundle`.
"""
open(f"{ws}/BRIEF.md", "w").write(out)
print("BRIEF-GEN-PROPS wrote", f"{ws}/BRIEF.md", "meshes", len(batch), "models", len(allstems))
sys.stdout.flush(); sys.stderr.flush(); os._exit(0)
