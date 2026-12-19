## Result

All 53 Blender checks passed, including all 11 muzzle tests. Each strict Sculta 0.4.7 scene export rebuilt byte-for-byte. The six scripts are standalone. Each model has a 1400 px Sculta render, a comparison sheet and the full checker output in both JSON and text.

| Model | Triangles | FAIL/WARN | Lint |
|---|---:|---:|---|
| [wep07](compare_wep07.png) | 1,904 | 0/0 | 95 PART_INTERSECTION only |
| [wep08](compare_wep08.png) | 1,812 | 0/0 | 75 PART_INTERSECTION only |
| [wep09](compare_wep09.png) | 1,712 | 0/0 | 98 PART_INTERSECTION only |
| [wep10](compare_wep10.png) | 1,992 | 0/0 | 96 PART_INTERSECTION only |
| [wep11](compare_wep11.png) | 1,988 | 0/0 | 131 PART_INTERSECTION only |
| [wep12](compare_wep12.png) | 1,660 | 0/0 | 106 PART_INTERSECTION only |

Across eight views per model, minimum native coverage was 96.2% on wep11 and maximum added area was 4.3% on wep09. The largest span change was +2.76% on wep09's Y axis. All six fit their collision radii and passed the local hull test. [View the whole batch](compare_variants.png).

## How it maps to the original

Each script uses thousandths of a raw model unit, with X unchanged, Y up and Z toward the muzzle. A final +90° X rotation gives Sculta coordinates (x, −z, y) before its GLB conversion. The checker confirmed positive Z fire clearance. All parts have origin pivots and unwrapped UVs. The sidecars, collision data and native files are unchanged.

I measured section widths and axial stations on the six native meshes. For wep09–12 I sampled the supplied 128 × 128 atlases and used the textured views to place the colour cues. The figures below give the checker's area-weighted solid brightness in remodel / native order.

| Model | Shape and interpretation | Brightness |
|---|---|---|
| wep07 | Tapered hexagonal power cell, flared bell and diamond lance. I treated the native point as the end of a fine emitter, leaving a recessed port just inside the radius. | 0.742 / 1.000 |
| wep08 | Swept breech, flattened hexagonal jacket and flared brake. The single axial barrel and one mount support one bore despite the Mini-Gun name. I interpreted the jacket flats as cooling covers. | 0.702 / 1.000 |
| wep09 | The Gat Gun has one ribbed tube and an open gap above the swept lower guide. I read the cyan and lime lines as static indicators and the circular shoulder detail as a pivot. | 0.249 / 0.263 |
| wep10 | Six bored tubes follow the individual frame offsets. The longer square center shaft stays solid. The receiver has green shoulder and hatch indicators, cyan top and rear strips and vertical vents. | 0.258 / 0.261 |
| wep11 | The shared laser and autocannon keeps the long box shroud, narrow ribbed neck and square brake. The dark center became a bore and the amber markings became static indicators. | 0.260 / 0.296 |
| wep12 | Short double flare, olive receiver and tapered square muzzle. I treated the four orange bars per face as emitter elements and retained the cyan side lines, circular indicator and rear contacts. | 0.182 / 0.196 |

The comparison sheets use matching Blender cameras, scale and lighting for each pair. The source GLBs have face winding opposite their vertex normals. I reversed the native faces in memory for these renders and restored their shading normals. The checker used the original files directly.

## Problems

- Neither wep07 nor wep08 has a texture PNG or an embedded texture. Their native GLBs use white default materials, and their textured reference views match the clay views. I used neutral silver, graphite recesses and small tonal differences between plates. The checker measured native saturation 0.000 for both and accepted 0.029 and 0.035 respectively. Their original paint schemes remain unknown.
- Sculta lint reported only `[WARN|PART_INTERSECTION]` with the message `parts volumetrically interpenetrate (add clearance or boolean-union)`. These are separate fitted parts such as sleeves, liners, panel edges and fasteners. The counts above include every such finding. Each assembly formed one connected group. A separate triangle check found overlapping faces at the two wep09 sockets during development. I raised those socket rims and verified no remaining same-facing coplanar overlaps. UVs, normals and tangents were finite.
- The checker logs include `DeprecationWarning: 'Material.use_nodes' is expected to be removed in Blender 6.0` from the checker's material reads. Blender 5.3.1 completed all checks. There are no checker WARN results.
- The workspace Git metadata is read-only. I made the commits using a temporary clone based on `5ff93d6` and included the GLBs in `batch.bundle` despite the workspace ignore pattern.

Earlier failed checks are reproduced below. I reduced the disruptor's radial subdivisions and tip bead, lowered the Mini-Gun hub and vents, moved the Gat Gun bridge and cyan strip inward, simplified the long cannon's fittings, and recessed the SkyCap sockets and shortened its hatch seat. The final logs supersede these diagnostics.

```text
wep07
REMODEL-CHECK  FAIL C2 convex hulls          outside: remodel 30.2% of verts (max 0.0058 units) vs native 63.1% (max 0.0000); verts beyond native+tol: 72 (worst by 0.0013)
REMODEL-CHECK  FAIL F1 budget                2280 triangles, class pickup (500-2000)
REMODEL-CHECK  FAIL C2 convex hulls          outside: remodel 28.2% of verts (max 0.0047 units) vs native 63.1% (max 0.0000); verts beyond native+tol: 8 (worst by 0.0003)
wep08
REMODEL-CHECK  FAIL C2 convex hulls          outside: remodel 17.9% of verts (max 0.0150 units) vs native 23.9% (max 0.0000); verts beyond native+tol: 36 (worst by 0.0031)
REMODEL-CHECK  FAIL B2 size                  span change X -0.45% Y +3.09% Z -0.14% (limit 3%)
wep09
REMODEL-CHECK  FAIL C2 convex hulls          outside: remodel 28.0% of verts (max 0.0140 units) vs native 34.9% (max 0.0000); verts beyond native+tol: 58 (worst by 0.0053)
wep11
REMODEL-CHECK  FAIL F1 budget                2108 triangles, class pickup (500-2000)
wep12
REMODEL-CHECK  FAIL B2 size                  span change X +5.70% Y +2.05% Z +0.86% (limit 3%)
REMODEL-CHECK  FAIL C2 convex hulls          outside: remodel 31.6% of verts (max 0.0093 units) vs native 46.6% (max 0.0000); verts beyond native+tol: 90 (worst by 0.0028)
```

## Next

Review the six pickups at radius 5 under game lighting and random spin, especially the two neutral finishes and SkyCap's orange bars. This scratch workspace supports offline inspection and checker verification. In-game review and art approval remain open.
