## Result

**Fighter/Bomber · fig02ops1 · type 158** passed 34 of 34 checks with **0 FAIL and 0 WARN**. The strict scene export has 34,936 triangles in 326 watertight parts. The eight silhouettes cover at least 98.6% of native and add at most 4.3%. The largest vertex radius is 3.0750 for a 3.0834 collision radius. The checker found no excessive local overhang.

Sculta 0.4.7 lint returned 636 `PART_INTERSECTION` findings and no other findings. These are contacts between separate parts, including the fitted skins, rings, teeth, bolts and their supports. All 326 parts belong to one connected contact graph. I also checked for coincident triangle area between parts, signed volume and UV range. The final scan found no coplanar overlaps or inverted parts. The UVs span 0 to 1. See [lint output](lint.txt), [checker output](check.txt) and [JSON results](check.json).

I rebuilt [the source](fig02ops1.sculta) twice with strict scene export. The [GLB](fig02ops1.glb) matched byte for byte. Its SHA-256 is `8b609abf6ff9c835ebbbfae38b7379665a8ebf81de9b45762c5147955a22c1d2`.

```text
REMODEL-CHECK fig02ops1.glb vs fig02ops1.glb: 34 checks, 0 FAIL, 0 WARN
REMODEL-CHECK  PASS B2 size                  span change X -0.17% Y -0.45% Z +0.21% (limit -3% .. +3.0/+3.0/+3.0%, upper widened only to reach native mounts/lights)
REMODEL-CHECK  PASS C2 convex hulls          outside: remodel 12.8% of verts (max 0.3336 units) vs native 22.7% (max 0.3101); verts beyond native+tol: 0 (worst by 0.0000)
REMODEL-CHECK  PASS C1 shield ellipsoid      outside: remodel 0.3% of verts (max 0.0028 norm) vs native 1.3% (max 0.0020); verts beyond native+tol: 0 (worst by 0.0000)
REMODEL-CHECK  PASS C3 radius                max vertex radius 3.0750 vs collision R 3.0834 (native max 3.0834)
REMODEL-CHECK  PASS C4 silhouette            worst view: covers 98.6% of native (>=95), adds 4.3% (<=5); front 99/4, back 99/4, left 99/2, right 99/2, top 99/4, bottom 99/4, iso 99/2, iso_rear 99/2
REMODEL-CHECK  PASS D1 HP_Weapon_0           muzzle: nearest geometry 0.0444 (<= 0.0617); clear along fire direction (0.0, 0.0, 1.0) for 0.154: yes
REMODEL-CHECK  PASS D1 HP_Weapon_1           muzzle: nearest geometry 0.0429 (<= 0.0617); clear along fire direction (0.0, 0.0, 1.0) for 0.154: yes
REMODEL-CHECK  PASS D1 HP_Weapon_2           muzzle: nearest geometry 0.0199 (<= 0.0617); clear along fire direction (0.0, 0.0, 1.0) for 0.154: yes
REMODEL-CHECK  PASS D1 HP_Weapon_3           muzzle: nearest geometry 0.0191 (<= 0.0617); clear along fire direction (0.0, 0.0, 1.0) for 0.154: yes
REMODEL-CHECK  PASS D4 HP_Cockpit_0          nearest canopy glass 0.1175 (<= 0.4625)
REMODEL-CHECK  PASS D1 HP_Weapon_4           muzzle: nearest geometry 0.0043 (<= 0.0617); clear along fire direction (0.0, 0.0, 1.0) for 0.154: yes
REMODEL-CHECK  PASS D1 HP_Weapon_5           muzzle: nearest geometry 0.0040 (<= 0.0617); clear along fire direction (0.0, 0.0, 1.0) for 0.154: yes
REMODEL-CHECK  PASS D1 HP_Weapon_6           muzzle: nearest geometry 0.0116 (<= 0.0617); clear along fire direction (0.0, 0.0, 1.0) for 0.154: yes
REMODEL-CHECK  PASS D1 HP_Weapon_7           muzzle: nearest geometry 0.0181 (<= 0.0617); clear along fire direction (0.0, 0.0, 1.0) for 0.154: yes
REMODEL-CHECK  PASS D1 HP_Weapon_8           muzzle: nearest geometry 0.0191 (<= 0.0617); clear along fire direction (0.0, 0.0, 1.0) for 0.154: yes
REMODEL-CHECK  PASS D3d lthrust              exit open to rear: yes; nearest geometry 0.0810 (<= 0.2467)
REMODEL-CHECK  PASS D3b lthrust              exhaust mask within 0.2467: 0.0810
REMODEL-CHECK  PASS D3f lthrust              static glow near nozzle: none
REMODEL-CHECK  PASS D3d rthrust              exit open to rear: yes; nearest geometry 0.0810 (<= 0.2467)
REMODEL-CHECK  PASS D3b rthrust              exhaust mask within 0.2467: 0.0810
REMODEL-CHECK  PASS D3f rthrust              static glow near nozzle: none
REMODEL-CHECK  PASS D7 rsmoke                smoke/rocket point open to rear: yes
REMODEL-CHECK  PASS D7 lsmoke                smoke/rocket point open to rear: yes
REMODEL-CHECK  PASS D6 trail                 trail point clear behind: yes
REMODEL-CHECK  PASS L2 Light_0               attached: navlens within 0.0617: 0.0060
REMODEL-CHECK  PASS L2 Light_1               attached: navlens within 0.0617: 0.0090
REMODEL-CHECK  PASS L2 Light_2               attached: navlens within 0.0617: 0.0008
REMODEL-CHECK  PASS L2 Light_3               attached: navlens within 0.0617: 0.0021
REMODEL-CHECK  PASS L2 Light_4               attached: navlens within 0.0617: 0.0201
REMODEL-CHECK  PASS G4 colour level          area-weighted brightness 0.376 vs native 0.390 (allowed 0.243-0.498); saturation 0.089 vs native 0.164 (max 0.284)
REMODEL-CHECK  PASS E2 hygiene               finite: True; degenerate triangles: 0 of 34936
REMODEL-CHECK  PASS F1 budget                34936 triangles, class fighter/scout (20000-40000)
REMODEL-CHECK  PASS H5b cockpit volume       solid (non-glass/cockpit) vertices within 0.185 of the eye: 0
REMODEL-CHECK  PASS H5c cockpit view         forward 45-degree cone: 10 of 81 rays blocked by solid geometry (<= 15%)
```

## How it maps to the original

- The script draws in raw MDL coordinates and turns each part by +90° about X into Sculta space, giving (X, −Z, Y). GLB export restores +Z forward, +Y up and the original X sign. All part pivots use the common origin. No native sidecar data changed.
- The central loft follows the original shoulder, cheek, keel and jaw stations. Diamond wing sections taper into the clipped tips. The narrow tail rises into the trail point between the two canted fins. The negative-X fin and its lamp sit 0.011 farther out than their positive-X counterparts.
- The raised teeth, cheek scrolls, wing sweeps, segmented spine, yellow engine bands and belly wheel follow the bitmap. The rear crossplane's yellow patch is on negative X, as indicated by its native UVs near the striped end of the atlas strip. The supplied top preview shows that patch on the other side. Re-rendering the native GLB confirmed negative X. I found no distinct fin badge in the texture.
- I interpreted the pairs of white cheek dots as landing lamps, the circular pod faces as fans, the dark strips under the tail as service grilles and the ventral spiral as an access wheel. The cool grey-green palette uses the texture's dark fields and pale bone colours. Measured brightness is 0.376 against native 0.390. The comparison sheets use the supplied textured views on the left and studio-lit Blender renders on the right, so their lighting differs.
- The dorsal and chin gun assemblies cover both the mount and emitter records. The native cheek emitters are about 0.31 from the original mesh. I used paired launchers with slender swept guides at the release points. These are the most visible addition in plan. The checker distances of 0.0444 and 0.0429 measure the guides, while the round barrels sit farther aft. The belly tube and two transverse pod ports cover the other three records.
- The nozzle mouths are individually registered to the two thrust records. Each bell has a recessed white `exhaust` disc, 0.081 behind its lip into the pod. The centres are clear toward the stern. The blue patch at the tail has no third thrust record, so I left that area dark. Only the cheek lamps use static `glow`. All five blink fixtures use the specified `navlens` colours.
- The closed smoked canopy is independent of the 424-triangle cockpit. The [eye view](renders/pilot.png) is a Blender perspective render from (0, 0.095, 1.704) toward +Z with the canopy hidden. Ten of 81 test rays meet solid geometry, concentrated along the lower edge and frame. No solid vertices enter the reserved eye volume.

Control references in MDL units for later rigging are listed below. The scene uses the brief's common origin on the named meshes.

| Control | Pivot (X, Y, Z) |
|---|---|
| Stick base | (0, −0.1675, 1.844) |
| Throttle axle | (−0.176, −0.061, 1.748) |
| Seat centre | (0, −0.155, 1.671) |

## Problems

- Straight barrels at the cheek records exceeded the convex allowance. I shortened the tubes, swept the launch guides inboard and fitted the missile rack tightly around its native point. The initial diagnostic was `outside: remodel 23.3% of verts (max 0.3336 units) vs native 22.7% (max 0.3101); verts beyond native+tol: 1352 (worst by 0.1724)`.
- The first raised skins produced `worst view: covers 98.5% of native (>=95), adds 6.4% (<=5); front 99/6, back 99/6, left 99/2, right 99/2, top 99/4, bottom 99/4, iso 99/2, iso_rear 99/2`. I lowered the wing skins into the spars, narrowed the fin inserts and recessed the ventral wheel.
- A pod door gave `muzzle: nearest geometry 0.0166 (<= 0.0617); clear along fire direction (0.0, 0.0, 1.0) for 0.154: blocked at 0.0900`. I shortened both doors. The checker uses +Z for the two MDL-only side ports. I also bored the shells through the transverse ports and separately ray-tested from all nine points along the brief's directions, including ±X for weapons 7 and 8. All nine paths were clear for 0.1542.
- The extra canopy crossbar and high nose plate gave `forward 45-degree cone: 18 of 81 rays blocked by solid geometry (<= 15%)`. I removed the extra bar, lowered the plate and seated the longerons into it. The final view passes.
- Early lint included `barrels: 2 disconnected shells in one part (overlap/union or split into named parts)` and `barrels: paper-thin geometry (wall_proxy=0.0042 < 0.0050)`. I separated mirrored parts, joined cooling bands to their sleeve and thickened the barrel walls. I staggered overlapping end faces on the hazard bands, gun jackets and fan hubs.
- The workspace Git metadata is read-only. I recorded commits in a temporary clone based on `d308a00` and packaged them in `fig02ops1.bundle`.

## Next

Review the [forward](compare_iso.png), [aft](compare_iso_rear.png), [plan](compare_top.png) and [left](compare_left.png) comparisons, particularly the cheek guides. The isolated workspace covers the mesh and offline checker. In-game review still needs the converter's role chunks and LODs, a throttle sweep, blink timing, smoke and trail playback, and an inspector check from the native eye.
