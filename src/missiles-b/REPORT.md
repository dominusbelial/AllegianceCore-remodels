## Result

All 50 checks passed with the Blender commands in BRIEF.md. Sculta 0.4.7 rebuilt all five GLBs byte-for-byte with `eval --strict --scene`. The two percentages in the last columns are the worst cases across eight orthographic views.

| Model | Triangles | FAIL/WARN | Lint | Min. coverage | Max. added |
|---|---:|---:|---|---:|---:|
| [mis400 · Doomsday Resonator](compare_mis400.png) | 1,500 | 0/0 | 48 intersections | 97.2% | 3.6% |
| [mis403 · Zeus](compare_mis403.png) | 1,424 | 0/0 | 65 intersections | 99.1% | 0.4% |
| [mis404 · Kinetic Torpedo](compare_mis404.png) | 1,468 | 0/0 | 29 intersections | 98.4% | 0.8% |
| [mis405 · Lightning 1 & 2](compare_mis405.png) | 1,196 | 0/0 | 35 intersections | 99.7% | 1.4% |
| [mis406 · Thunder](compare_mis406.png) | 1,380 | 0/0 | 38 intersections | 99.3% | 1.1% |

[Batch comparison](compare_variants.png) shows all five assets at individual scales. Each model sheet pairs the native textured GLB with the remodel under the same lighting, scale and camera for iso, rear iso, side and top views. The comparison scene reverses native clockwise faces and uses flat face normals for the reference render. The supplied files are unchanged. The `renders` folder contains Sculta's 1,400 px iso previews. Each `check_misNNN.json` has the full measurements, with console output in the corresponding TXT file.

## How it maps to the original

Sculta exports (x, y, z) as (x, z, −y). The four axial models rotate +90° about X before export, restoring raw native XYZ with +Z at the nose. The canister stands along native Y, so its local Z maps directly to Y. All parts have origin pivots and unwrapped UVs. The largest absolute span change is 2.06%. All five maximum vertex radii are below R, including the two cases where the originals exceeded R.

- **mis400** retains the octagonal belly, flattened forward shoulder, blunt red cap and four wedge fins. The two red targets follow the sloping faces. The fuzzy yellow line reads as a narrow raised hoop, and the red edge paint continues onto the fins. The small, indistinct fin lettering is omitted. The native rear corners reach 4.0753 against R 3.6927. The tapered trailing edges bring that down to 3.6831.
- **mis403** keeps the six-sided barrel, forward blue canards and swept blue tailplanes. The texture's dark transverse lines became collars and its blue borders became stepped fin panels. The small dark tip reads as a smoked seeker. The family resemblance follows the supplied Zeus reference and the shared style brief. Batch A was outside this workspace.
- **mis404** keeps both silver drums, narrower waist and center seam. The dark cap line suggested a split cover. The green-over-red dots on the mirrored UVs became static indicators on opposite faces. There are no nav or thrust records. The caps roll inward to stay within R 0.6291, reducing the native maximum of 0.6416 to 0.6287.
- **mis405** serves both Lightning entries. Native vertices place the red arrow fins aft of the yellow taper, with wider horizontal blades. The shaft sits at Y 0.0329 and the blades at 0.019. The red band follows the texture, and the gold fin stripe becomes a root rail.
- **mis406** keeps the slightly low axis, widening shaft, straight payload section, steep nose taper and short fins. The gray atlas suggests an unpainted casing with a dark nose seam. The small tip is smoked glass. The paired access covers are an interpretation of the plain casing.

Each of the four motors has one metal bell and a neutral white, non-emissive `exhaust` interior. The engine supplies the running color. The +Z effect vectors on mis400 and mis403 point into the model, so their motor sleeves leave an axial channel clear for the checker's rays. The −Z vectors on mis405 and mis406 point out of the tail. Collision, scale data and effect points stay native.

## Problems

**Thunder's exit plane conflicts with C2.** The checker returned this result at the exact −5.758122 thrust plane.

```text
REMODEL-CHECK  FAIL C2 convex hulls          outside: remodel 20.0% of verts (max 0.3310 units) vs native 41.7% (max 0.3315); verts beyond native+tol: 58 (worst by 0.0249)
```

The hull ends at −5.6360 and the additional allowance is 0.0972. The lip is at −5.733, leaving the fixed thrust point 0.025122 units aft (0.26% of R). The mask is 0.1347 units from the point against a 0.7777 limit. D3 and D7 pass. The other three lips meet their thrust planes.

**Fit and budget iterations.** The first Lightning bell and roots added too much area head-on. Zeus had a similar issue at the collar edges. Representative initial checker messages follow.

```text
REMODEL-CHECK  FAIL C4 silhouette            worst view: covers 99.7% of native (>=95), adds 9.1% (<=5); front 100/9, back 100/9, left 100/1, right 100/1, top 100/1, bottom 100/1, iso 100/1, iso_rear 100/1
REMODEL-CHECK  FAIL C4 silhouette            worst view: covers 99.5% of native (>=95), adds 18.8% (<=5); front 100/19, back 100/19, left 100/1, right 100/1, top 99/0, bottom 99/0, iso 100/0, iso_rear 100/0
REMODEL-CHECK  FAIL B2 size                  span change X -0.07% Y -0.92% Z +3.04% (limit 3%)
REMODEL-CHECK  FAIL F1 budget                1972 triangles, class missile (300-1500)
REMODEL-CHECK  FAIL C2 convex hulls          outside: remodel 21.0% of verts (max 0.0549 units) vs native 24.7% (max 0.0000); verts beyond native+tol: 288 (worst by 0.0180)
```

Narrowing the Lightning bell and fitting the Zeus collars to the six flats restored the end views. Seating the torpedo lamps deeper fixed Z span. Thunder returned to six flats, and the torpedo uses simpler rim profiles. Thinner roundels and shorter fin tips fixed Doomsday overhang. Removing hidden profile steps made room for its filled red centers.

**Lint.** There are no checker warnings. Every lint entry is `[WARN|PART_INTERSECTION]` with the message `parts volumetrically interpenetrate (add clearance or boolean-union)`. E4 allows these joins. They seat collars in casings, fins in root rails, markings and lamps in their backing surfaces, and liners inside bells. The `lint_misNNN.txt` files identify every pair. Strict evaluation produced no approximate booleans. A separate GLB audit found finite positions, normals, tangents and UVs, with positive signed volume for every part. A coplanar triangle check found a shared cap plane inside Thunder. Extending the bell into the booster by 0.014 units cleared the overlap. The final scan found no coplanar overlaps between parts.

**Delivery.** The workspace Git metadata is read-only. A separate Git directory under /tmp holds the commits based on a9ad3cd. The bundle includes the five GLBs despite the workspace ignore rule. A concurrent edit to mis405 during the first build prompted isolated staging and a fresh build of the complete batch.

## Next

Review the [lineup](compare_variants.png) at gameplay scale, particularly Doomsday's trailing edges and Thunder's small lip offset. The in-game throttle and trail review, automatic LOD generation and salvo performance gate belong to pack integration. This scratch batch covers the full-detail art and offline checks.
