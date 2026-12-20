## Result

**Hvy Interceptor · wc_ichvy · type 481**  
31,046 triangles across 379 closed parts. All 29 checks passed, with **0 FAIL and 0 WARN**. The eight views cover at least 98.5% of the native silhouette and add at most 3.6%. The largest change in any bounding-box span is +0.58%.

Sculta 0.4.7 evaluated the scene in strict mode. A second export without rendering was byte-identical. SHA-256 for both files was `11cdca062441922d9d4679035d29556ee1d9a793d65ac1854546938f6709ab02`. A GLB audit found 45,551 vertices, finite UVs on every vertex and one watertight component per mesh. Sculta lint reported 795 `PART_INTERSECTION` findings and no other findings. These are contacts between separate meshes, including the armour returns seated inside the shell, lenses in bezels, controls inside the closed canopy and rings on barrels. See [lint.txt](lint.txt).

Rebuild from the workspace root with the following command.

```sh
~/.local/bin/sculta eval --strict --scene --out work/wc_ichvy.glb --render work/renders/sculta_iso.png --view iso --size 1400 work/wc_ichvy.sculta
```

The full Blender log is in [check.txt](check.txt) and the machine-readable results are in [check.json](check.json). The checker printed the following results.

```text
REMODEL-CHECK wc_ichvy.glb vs wc_ichvy.glb: 29 checks, 0 FAIL, 0 WARN
REMODEL-CHECK  PASS B2 size                  span change X +0.00% Y +0.58% Z +0.49% (limit -3% .. +3.0/+3.0/+3.0%, upper widened only to reach native mounts/lights)
REMODEL-CHECK  PASS C2 convex hulls          outside: remodel 14.0% of verts (max 0.8248 units) vs native 33.7% (max 0.8298); verts beyond native+tol: 0 (worst by 0.0000)
REMODEL-CHECK  PASS C1 shield ellipsoid      outside: remodel 17.0% of verts (max 0.3193 norm) vs native 36.2% (max 0.3209); verts beyond native+tol: 0 (worst by 0.0000)
REMODEL-CHECK  PASS C3 radius                max vertex radius 2.9522 vs collision R 2.3156 (native max 2.9560)
REMODEL-CHECK  PASS C4 silhouette            worst view: covers 98.5% of native (>=95), adds 3.6% (<=5); front 99/4, back 99/4, left 99/1, right 99/1, top 99/1, bottom 99/1, iso 99/1, iso_rear 99/1
REMODEL-CHECK  PASS D4 HP_Cockpit_0          nearest canopy glass 0.1231 (<= 0.3473)
REMODEL-CHECK  PASS D1 HP_Weapon_0           muzzle: nearest geometry 0.0040 (<= 0.0463); clear along fire direction (0.0, 0.0, 1.0) for 0.116: yes
REMODEL-CHECK  PASS D1 HP_Weapon_1           muzzle: nearest geometry 0.0366 (<= 0.0463); clear along fire direction (0.0, 0.0, 1.0) for 0.116: yes
REMODEL-CHECK  PASS D1 HP_Weapon_2           muzzle: nearest geometry 0.0208 (<= 0.0463); clear along fire direction (0.0, 0.0, 1.0) for 0.116: yes
REMODEL-CHECK  PASS D1 HP_Weapon_3           muzzle: nearest geometry 0.0213 (<= 0.0463); clear along fire direction (0.0, 0.0, 1.0) for 0.116: yes
REMODEL-CHECK  PASS D3d lthrust              exit open to rear: yes; nearest geometry 0.1388 (<= 0.1852)
REMODEL-CHECK  PASS D3b lthrust              exhaust mask within 0.1852: 0.1388
REMODEL-CHECK  PASS D3f lthrust              static glow near nozzle: none
REMODEL-CHECK  PASS D3d rthrust              exit open to rear: yes; nearest geometry 0.1385 (<= 0.1852)
REMODEL-CHECK  PASS D3b rthrust              exhaust mask within 0.1852: 0.1385
REMODEL-CHECK  PASS D3f rthrust              static glow near nozzle: none
REMODEL-CHECK  PASS D7 lsmoke                smoke/rocket point open to rear: yes
REMODEL-CHECK  PASS D7 rsmoke                smoke/rocket point open to rear: yes
REMODEL-CHECK  PASS D6 trail                 trail point clear behind: yes
REMODEL-CHECK  PASS L2 Light_0               attached: navlens within 0.0463: 0.0121
REMODEL-CHECK  PASS L2 Light_1               attached: navlens within 0.0463: 0.0043
REMODEL-CHECK  PASS L2 Light_2               attached: navlens within 0.0463: 0.0056
REMODEL-CHECK  PASS L2 Light_3               attached: navlens within 0.0463: 0.0085
REMODEL-CHECK  PASS L2 Light_4               attached: navlens within 0.0463: 0.0178
REMODEL-CHECK  PASS G4 colour level          area-weighted brightness 0.314 vs native 0.357 (allowed 0.220-0.459); saturation 0.079 vs native 0.164 (max 0.284)
REMODEL-CHECK  PASS E2 hygiene               finite: True; degenerate triangles: 0 of 31046
REMODEL-CHECK  PASS F1 budget                31046 triangles, class fighter/scout (20000-40000)
REMODEL-CHECK  PASS H5b cockpit volume       solid (non-glass/cockpit) vertices within 0.139 of the eye: 0
REMODEL-CHECK  PASS H5c cockpit view         forward 45-degree cone: 11 of 81 rays blocked by solid geometry (<= 15%)
```

## How it maps to the original

- The script models the ship in MDL coordinates. Each finished part rotates +90° about X into Sculta space, mapping (x, y, z) to (x, −z, y). GLB export reverses that rotation. The nose points along +Z and up is +Y. The fixed points, sidecar and native collision data are unchanged.
- The pressure cell and open tail follow cross-sections of the original mesh. The swept wing roots, tip fairings, canted fins, under-chin cradle and off-centre gun locations follow their native profiles. The shallow ventral launcher occupies a relief in the keel at the small native emitter. Both thrust axes have open bells with neutral white `exhaust` interiors. All five attached lights have individual non-emissive `navlens` fittings, including the inset green wingtip lens.
- I interpreted the texture's dark shoulder ovals with bright centres as intake mouths with stators and spinners. The transverse canopy band sits aft of the eye for visibility. The dorsal blocks became bolted hatches, narrow runners and cooling louvres. A sample of the main atlas region from (0,0) to (329,160) averaged RGB (94,105,97). I used green-grey upper plates, charcoal undersides and dark seams. The checker measures solid brightness at 0.314 against 0.357 native.
- The mirrored 3 and red triangle, wing 88s, service arrows, quartered pod badges and aft hazard bars follow the painted views. The badge is on the pod where it appears in the reference. The fins are plain. The small illegible block beneath the arrow became a maintenance plate. The bright blue patches are engine effects and the light points use runtime blinking. I found no separate static light dots or illuminated windows requiring `glow`.
- The closed smoked `glass` canopy covers an independent 404-triangle `cockpit` interior (1.30%). No solid vertex enters the eye reserve. The lower nose and sills account for the 11 obstructed rays out of 81. [The eye render](renders/eye.png) looks along +Z from (0.011, 0.320, 1.133) with the glass hidden.

| Pivot node | MDL X | MDL Y | MDL Z |
| --- | ---: | ---: | ---: |
| `stick_pivot` | 0.048 | 0.081 | 1.226 |
| `throttle_pivot` | −0.118 | 0.071 | 1.142 |
| `seat_pivot` | 0.011 | 0.115 | 0.915 |

The sheets use the supplied textured views on the left and Blender Cycles renders of the GLB on the right. They share an orthographic scale and crop. Lighting differs, and the white masks are shown without the game's throttle tint. See [iso](compare_iso.png), [rear iso](compare_iso_rear.png), [top](compare_top.png) and [left](compare_left.png). [Sculta's preview](renders/sculta_iso.png) uses its own camera and shading.

## Problems

**Radius and exit planes.** The literal radius in the brief is smaller than the distance to the native wingtip lights. C3 allows the larger of the collision radius and the native maximum. I retained the wings at radius 2.9522, inside the measured native 2.9560 but outside 2.3156. Extending the bells to Z = −2.245 put the lips 0.0416 behind the native tail. The checker reported the following failure.

```text
REMODEL-CHECK  FAIL C2 convex hulls          outside: remodel 14.3% of verts (max 0.8248 units) vs native 33.7% (max 0.8298); verts beyond native+tol: 636 (worst by 0.0184)
```

The final lips end at −2.226, leaving 0.0188 and 0.0185 units to the two fixed effect planes. This is within the native tail overhang allowance. Both mouths open aft and the internal channels also clear the sidecar's +Z test rays for thrust, smoke and trail.

**Construction and sightlines.** Early strict evaluations caught intersecting profiles. These are representative exact diagnostics from those iterations.

```text
ERR: line 169: invariant violation on 'p_cheek3_2': self-intersecting surface on result (faces of one shell pass through each other) near (0.280, -1.757, -0.064); reduce bevel/shell/solidify thickness or widen overlap/clearance (auto-rolled back)
ERR: line 198: invariant violation on 'arch': self-intersecting surface on result (faces of one shell pass through each other) near (0.404, -1.357, 0.065); reduce bevel/shell/solidify thickness or widen overlap/clearance (auto-rolled back)
ERR: line 216: invariant violation on 'chin_brake': self-intersecting surface on result (faces of one shell pass through each other) near (0.028, -2.215, -0.564); reduce bevel/shell/solidify thickness or widen overlap/clearance (auto-rolled back)
REMODEL-CHECK  WARN H5c cockpit view         forward 45-degree cone: 27 of 81 rays blocked by solid geometry (<= 15%)
- [WARN|GRAZING_GAP] hinge6_p<->wing_p: unintended micro-gap (min_dist=0.00051); seat flush with on()/align() or widen clearance
```

I offset cheek returns along each face normal, defined the arch's inner contour explicitly, closed the revolved brake section, moved the obstructing hoop aft and adjusted the depth of fasteners and panel returns. The final strict build has no approximate booleans or unresolved gaps. The earlier missing-mask warnings were from the incomplete tail. Both masks pass D3b in the finished assembly.

**Workspace.** The checkout's .git directory was read-only. I committed in a temporary local clone and packaged the history in `wc_ichvy.bundle`.

## Next

Review the four sheets and the cockpit sightline in the inspector. The in-game throttle sweep, blink timing, smoke and trail should be verified there after conversion. The Blender renders show the source model before runtime effects, AO baking or automatic LOD generation. No game files were changed.
