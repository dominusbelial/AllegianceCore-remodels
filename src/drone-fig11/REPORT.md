## Result

**Interceptor FIG11, ship type 212 — 31,080 triangles. Acceptance remains blocked by B2.** The supplied Blender checker returned 39 passes, 1 failure and 0 warnings. B2 conflicts with two required attachment positions. The calculation is under Problems. The checker, sidecar and native assets are unchanged.

```text
REMODEL-CHECK fig11.glb vs fig11.glb: 40 checks, 1 FAIL, 0 WARN
REMODEL-CHECK  FAIL B2 size                  span change X -0.50% Y +5.07% Z -1.40% (limit 3%)
```

[Complete checker output](check.txt) · [JSON](check.json) · [Sculta lint](lint.txt) · [Source](fig11.sculta) · [GLB](fig11.glb)

| Measurement | Result |
| --- | --- |
| Sculta strict scene export | 348 closed parts, each unwrapped with origin pivot |
| Lint | 701 `PART_INTERSECTION` findings between separate parts only |
| Eight silhouettes | Minimum coverage 95.5%, maximum added area 2.8% |
| Collision | 0 vertices beyond local C1 or C2 tolerances. Maximum radius 2.4071, below 2.4094 |
| Mesh | 0 degenerate triangles, finite attributes including UVs, no repeated triangle coordinates |
| Colour | Brightness 0.370 vs native 0.453, saturation 0.127 vs native 0.201 |
| Cockpit | 0 solid vertices in the reserved sphere. 12/81 blocked rays (14.81%). Interior 352 triangles |
| Fixtures | All eight firing lines clear, all 14 lenses present, both floating points clear |

A second strict scene export matched the first GLB byte for byte. SHA-256 `43eabb90d1284dfdc6aa9972ecda1064788569a44f4c9e28083f859cfc42dc51`.

## How it maps to the original

Native coordinates (X, Y, Z) map to Sculta (X, −Z, Y). Export restores +Z nose, +Y up and the original X sign. The axial tables follow sections through the native belly, cockpit shoulders and dorsal taper. The wing tables follow the leading edge, rising tips and sloping rear faces. The tail tips are shortened to meet the absolute radius even though the native mesh reaches 2.5031.

The sampled texture supplied the warm grey and khaki palette, dark joints, pane divisions, four green ports on each inner wing, three warm nose panes and black/yellow aft stripes. The paired blue discs read as intake fans in the texture. I interpreted the green rear triangles as luminous panels because the sidecar specifies only one thrust point. The centre bell interrupts the stripes at that point. Only its recessed white mask uses `exhaust`. The channel stays clear both toward the physical tail and along the sidecar's +Z effect rays.

I used the fixed mounts to infer six swept gun supports, a dorsal gun and a shallow belly launcher. Their hardware is absent from the reference skin. Lamp colours follow the individual records, including the red shoulder lamp at native X +0.344. Lights 9 and 15 stay in free space. Non-emissive lenses face out from separate housings. A separate ray check from the lenses found no opaque obstructions along their outward axes.

The dark centre canopy follows the texture. I interpreted the forward shoulder and belly panels as bronze-tinted glazing to open the sight lines below and beside the windscreen. The exterior retains the opaque-looking panel divisions. The seat and control layout are inferred. The following control pivots are in native units, for downstream rigging. The mesh pivots remain at the origin as specified.

| Control | X | Y | Z |
| --- | ---: | ---: | ---: |
| Stick base | 0.057 | 0.023 | 0.729 |
| Throttle base | −0.134 | 0.081 | 0.590 |
| Seat base | 0 | 0.024 | 0.494 |

The comparison sheets pair the supplied texture views on the left with orthographic Blender renders on the right at matching scale. Lighting differs. [Front quarter](compare_iso.png) · [Rear quarter](compare_iso_rear.png) · [Plan](compare_top.png) · [Left](compare_left.png). The [eye view](renders/eye_studio.png) uses the native camera point with glazing hidden in Blender. The [strict Sculta preview](renders/iso.png) shows the complete scene.

## Problems

The exact remaining failure is `REMODEL-CHECK  FAIL B2 size                  span change X -0.50% Y +5.07% Z -1.40% (limit 3%)`.

B2 measures every mesh vertex, including lenses and weapons. A point on any triangle must lie between its vertices' minimum and maximum Y. The sidecar and native mesh impose these bounds even if the nearest surface at each mount is infinitesimally thin.

| Constraint | Native Y calculation | Required bound |
| --- | --- | ---: |
| B2 maximum height | (0.77517092 − (−0.33077201)) × 1.03 | ≤ 1.13912122 |
| L2 Light_1 | 0.73881507 − 0.02 × 2.4093845 | max Y ≥ 0.69062738 |
| D1 HP_Weapon_7 (`missemt`) | −0.517749 + 0.02 × 2.4093845 | min Y ≤ −0.46956131 |
| Minimum height with both mounts | 0.69062738 − (−0.46956131) | ≥ 1.16018869 |

The minimum exceeds B2 by 0.02106747 units. The minimum possible increase is 4.905%. I preserved the fixed points and reduced the crown, lens and launcher profiles. The delivered mesh spans −0.47015 to +0.69190, or 1.16205 units. The lens and launcher pass at 0.0469 and 0.0476 units from their records. There is no geometry-only route to 0 FAIL under these three tests.

During fitting, Sculta reported `ERR: line 46: | base(): unknown pipeline op 'base'` before listing the supported operations. Material helpers now take their mesh as a function argument. Three strict loft/profile diagnostics were resolved by fixing the return edges and section order.

```text
ERR: line 266: invariant violation on 'cheek_5': self-intersecting surface on result (faces of one shell pass through each other) near (0.097, -2.097, -0.165); reduce bevel/shell/solidify thickness or widen overlap/clearance (auto-rolled back)
ERR: line 597: invariant violation on 'flange': self-intersecting surface on result (faces of one shell pass through each other) near (0.976, -0.300, 0.226); reduce bevel/shell/solidify thickness or widen overlap/clearance (auto-rolled back)
ERR: line 740: invariant violation on 'ventral_sight': self-intersecting surface on result (faces of one shell pass through each other) near (0.268, -1.160, -0.269); reduce bevel/shell/solidify thickness or widen overlap/clearance (auto-rolled back)
```

The initial solid nose blocked the forward cone. Opening the nose and fitting sight panes cleared H5c. Intermediate L2 passes included `static glow at a blinking light (L4 violation)`. Trimming the emissive panels around the four affected lights cleared the messages. Small lint gaps were resolved by reseating the fittings. The remaining permitted intersections join distinct components such as armour to shell, blades to hub and bezels to housings.

## Next

Resolve the FIG11 height conflict before acceptance. A model-specific B2 Y allowance of 5.1% would accommodate this export while retaining the two point tolerances and the existing X and Z limits. This is a proposed rule change only. Rerun the unchanged geometry against the approved rules, then check blink timing, throttle colours, trail and the cockpit in the game inspector. These runtime checks are outside this scratch workspace.

The workspace Git directory was read-only. [The commit bundle](fig11.bundle) starts from `ae101a7`. The ignored GLB is supplied separately in this directory and can be rebuilt from the committed source.
