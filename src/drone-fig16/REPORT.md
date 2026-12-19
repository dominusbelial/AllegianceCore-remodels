## Result

**Hvy Interceptor [DR] · ship 243 · fig16** passed all 29 checks with **0 FAIL and 0 WARN**. The strict Sculta 0.4.7 scene has 31,796 triangles across 457 watertight parts. Every part has UVs and finite attributes. A separate GLB audit found no duplicate triangles or negative-volume parts. The largest part has 672 exported vertices.

Two strict scene builds produced identical bytes. The SHA-256 of `fig16.glb` is `c7ca583710ab1972c81a9a5a4fffc0449950160ab36f2c2d81e5b9a743413e43`.

Sculta lint reported `LINT: 784 finding(s)`. All 784 are `PART_INTERSECTION` between separate parts, allowed under E4. Skins sit in the pressure body, hardware seats into panels, and lens sockets overlap the tips. There are no other lint findings. See [lint output](lint.txt), [checker JSON](check.json) and [checker output](check.txt).

```text
REMODEL-CHECK fig16.glb vs fig16.glb: 29 checks, 0 FAIL, 0 WARN
REMODEL-CHECK  PASS B2 size                  span change X -0.24% Y +1.28% Z +1.15% (limit 3%)
REMODEL-CHECK  PASS C2 convex hulls          outside: remodel 17.4% of verts (max 1.4743 units) vs native 33.1% (max 1.4841); verts beyond native+tol: 0 (worst by 0.0000)
REMODEL-CHECK  PASS C1 shield ellipsoid      outside: remodel 0.0% of verts (max -0.0004 norm) vs native 0.0% (max -0.0000); verts beyond native+tol: 0 (worst by 0.0000)
REMODEL-CHECK  PASS C3 radius                max vertex radius 2.8954 vs collision R 2.9087 (native max 2.9087)
REMODEL-CHECK  PASS C4 silhouette            worst view: covers 97.8% of native (>=95), adds 3.5% (<=5); front 98/3, back 98/3, left 98/1, right 98/1, top 99/1, bottom 99/1, iso 99/1, iso_rear 99/1
REMODEL-CHECK  PASS D4 HP_Cockpit_0          nearest canopy glass 0.1357 (<= 0.4363)
REMODEL-CHECK  PASS D1 HP_Weapon_0           muzzle: nearest geometry 0.0240 (<= 0.0582); clear along fire direction (0.0, 0.0, 1.0) for 0.145: yes
REMODEL-CHECK  PASS D1 HP_Weapon_1           muzzle: nearest geometry 0.0161 (<= 0.0582); clear along fire direction (0.0, 0.0, 1.0) for 0.145: yes
REMODEL-CHECK  PASS D1 HP_Weapon_2           muzzle: nearest geometry 0.0196 (<= 0.0582); clear along fire direction (0.0, 0.0, 1.0) for 0.145: yes
REMODEL-CHECK  PASS D1 HP_Weapon_3           muzzle: nearest geometry 0.0193 (<= 0.0582); clear along fire direction (0.0, 0.0, 1.0) for 0.145: yes
REMODEL-CHECK  PASS D3d lthrust              exit open to rear: yes; nearest geometry 0.0819 (<= 0.2327)
REMODEL-CHECK  PASS D3b lthrust              exhaust mask within 0.2327: 0.1176
REMODEL-CHECK  PASS D3f lthrust              static glow near nozzle: none
REMODEL-CHECK  PASS D3d rthrust              exit open to rear: yes; nearest geometry 0.0817 (<= 0.2327)
REMODEL-CHECK  PASS D3b rthrust              exhaust mask within 0.2327: 0.1174
REMODEL-CHECK  PASS D3f rthrust              static glow near nozzle: none
REMODEL-CHECK  PASS D7 lsmoke                smoke/rocket point open to rear: yes
REMODEL-CHECK  PASS D7 rsmoke                smoke/rocket point open to rear: yes
REMODEL-CHECK  PASS D6 trail                 trail point clear behind: yes
REMODEL-CHECK  PASS L2 Light_0               attached: navlens within 0.0582: 0.0143
REMODEL-CHECK  PASS L2 Light_1               attached: navlens within 0.0582: 0.0053
REMODEL-CHECK  PASS L2 Light_2               attached: navlens within 0.0582: 0.0094
REMODEL-CHECK  PASS L2 Light_3               attached: navlens within 0.0582: 0.0016
REMODEL-CHECK  PASS L2 Light_4               attached: navlens within 0.0582: 0.0122
REMODEL-CHECK  PASS G4 colour level          area-weighted brightness 0.329 vs native 0.356 (allowed 0.219-0.458); saturation 0.124 vs native 0.165 (max 0.285)
REMODEL-CHECK  PASS E2 hygiene               finite: True; degenerate triangles: 0 of 31796
REMODEL-CHECK  PASS F1 budget                31796 triangles, class fighter/scout (20000-40000)
REMODEL-CHECK  PASS H5b cockpit volume       solid (non-glass/cockpit) vertices within 0.175 of the eye: 0
REMODEL-CHECK  PASS H5c cockpit view         forward 45-degree cone: 12 of 81 rays blocked by solid geometry (<= 15%)
```

## How it maps to the original

The native 467-triangle mesh supplied the station widths, center offsets, keel heights, swept wing planform and fin cant. I rounded the section corners and fitted separate skins to a slightly smaller body to leave room for the seams. The plates approximate small left/right differences with local centerlines. The cheek guns, lights and exhausts use individual positions. Each part turns MDL `(x,y,z)` into Sculta `(x,-z,y)` before export. The GLB conversion restores +Z forward, +Y up and the original X sign. The sidecar and collision data are unchanged.

The [front quarter](compare_iso.png), [rear quarter](compare_iso_rear.png), [top](compare_top.png) and [right side](compare_right.png) sheets use matched orthographic cameras and lighting. The native render uses the full-detail mesh with its clockwise winding reversed in the temporary Blender scene for shading. The Sculta preview is [renders/iso.png](renders/iso.png).

I interpreted the circular shoulder paintings as fan intakes with vanes and a spinner, the dark dorsal area as a closed glazed hood, and the ventral blister as the chin gun mount. The bitmap's horizontal bands and rectangles guided panel seams, radiator banks and access covers. Mean upper-body RGB in the sampled texture region was about (122,136,126), with (35,41,37) below. The palette uses muted sage, gray metal and dark trim. The glass has a smoother outline than the painted canopy. The raised wing 88s, cheek 3s and triangles, quartered side badges, arrows and tail stripes follow the bitmap. I reduced the unreadable lettering below the arrows to small strokes.

I read the two pale dots between the painted engines as static indicators. Only these use `glow`. Two white `exhaust` masks replace the blue paint. The five non-emissive `navlens` fixtures use the recorded white, red and green positions and colors. The belly tube, long chin gun and paired cheek weapons all point forward.

The closed `canopy` uses `glass`. The optional interior uses 368 triangles in `cockpit`. The eye stays at (0.011055, 0.319593, 1.132591). Nine low rays meet the prow and three meet the thin forward arch. The 12/81 result is just inside H5c. Suggested rig pivots are given in MDL units. The exported parts retain the brief's common origin pivot.

| Node | X | Y | Z | Location |
|---|---:|---:|---:|---|
| stick | 0.055 | 0.075 | 1.287 | column base |
| throttle | -0.206 | 0.091 | 1.090 | lever base |
| seat | 0.011 | 0.125 | 0.867 | lower seat hinge |

## Problems

- The native stern ends at Z −2.2034. Placing the metal lips at the thrust points near −2.245 put their vertices about 0.0125 beyond the C2 allowance. I recessed both lips to −2.231, about **0.014 units forward of the effect planes**. The thrust axes and native effect records stay fixed. Both mouths, smoke paths and trail are clear. This is the geometric compromise with the literal D3 exit-plane requirement.
- Early solid hoops caused `forward 45-degree cone: 53 of 81 rays blocked by solid geometry (<= 15%)`. I replaced them with thin curved strips, lowered the sill and faired the back of the glass into the spine.
- The first pass with the raised badges and stripes produced `worst view: covers 97.9% of native (>=95), adds 5.3% (<=5)`. Reducing the underlying mantle and seating the plates deeper brought added area down to 3.5%. The last belly tube adjustment cleared `verts beyond native+tol: 4 (worst by 0.0004)`.
- Sculta rejected the initial helper syntax with `ERR: line 30: | finish(): unknown pipeline op 'finish'` (diagnostic prefix). The script calls the helper directly. The shape probe also returned `ERR: line 2: cannot redefine built-in 'section'`. The final script avoids that name.
- Sculta reported `ERR: line 558: invariant violation on 'prowPlate4_2R': self-intersecting surface on result (faces of one shell pass through each other) near (0.196, -2.055, -0.221); reduce bevel/shell/solidify thickness or widen overlap/clearance (auto-rolled back)` and later `ERR: line 546: invariant violation on 'prowPlate4_1R': self-intersecting surface on result (faces of one shell pass through each other) near (0.177, -2.058, -0.195); reduce bevel/shell/solidify thickness or widen overlap/clearance (auto-rolled back)`. I thinned the converging plates and restored the tip slope. The final build uses strict evaluation throughout.
- Earlier lint findings included `[WARN|THIN_WALL] hoop1: paper-thin geometry (wall_proxy=0.0047 < 0.0050)` and `[WARN|GRAZING_GAP] ductL<->mantle: unintended micro-gap (min_dist=0.00100); seat flush with on()/align() or widen clearance`. Wider arches and deeper contact at the ducts, rails and tabs resolved those categories.
- The workspace mounted `.git` read-only. I recorded the commits in a temporary repository based on the original commit and exported them to `work/fig16.bundle`.

## Next

In the game inspector, check the recessed lip against the native plume through the throttle range, confirm blink timing and trail alignment, and review the lower edge of the cockpit view with the glass hidden. Runtime effects, role merging and automatic LOD generation belong to the pack integration stage and were not exercised in this scratch workspace.
