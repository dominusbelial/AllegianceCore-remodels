## Result

**Adv Fighter · wc_icadv · ship 488** — 35,956 triangles, 405 watertight parts. The supplied Blender checker returned **29 PASS, 1 FAIL, 0 WARN**. Acceptance remains blocked at the belly launcher. The other four weapons, all five light records, cockpit, FX, colour, budget, hygiene and fit checks pass. Worst silhouette coverage was 96.7% and maximum addition was 4.4%.

Sculta 0.4.7 exported the complete scene under `--strict --scene`. A second export matched byte for byte, SHA-256 `5f0e2515cfbee3f30363d80f1601c06c2cb2b9278a2a598e76d80541ef40542e`. All UVs were finite. [Lint](lint.txt) counted 858 `PART_INTERSECTION` warnings from overlapping, individually closed parts. These are permitted by E4. The contacts form one connected assembly. No other lint findings remain.

The [full checker transcript](check.txt) and [JSON](check.json) accompany this summary.

```text
REMODEL-CHECK wc_icadv.glb vs wc_icadv.glb: 30 checks, 1 FAIL, 0 WARN
REMODEL-CHECK  FAIL D1 HP_Weapon_4           muzzle: nearest geometry 0.0672 (<= 0.0592); clear along fire direction (0.0, 0.0, 1.0) for 0.148: yes
REMODEL-CHECK  PASS B2 size                  span change X -0.71% Y +1.15% Z -2.73% (limit -3% .. +3.0/+3.0/+3.0%, upper widened only to reach native mounts/lights)
REMODEL-CHECK  PASS C2 convex hulls          outside: remodel 2.9% of verts (max 0.0295 units) vs native 8.7% (max 0.0000); verts beyond native+tol: 0 (worst by 0.0000)
REMODEL-CHECK  PASS C1 shield ellipsoid      outside: remodel 9.7% of verts (max 0.3154 norm) vs native 8.0% (max 0.3139); verts beyond native+tol: 0 (worst by 0.0000)
REMODEL-CHECK  PASS C3 radius                max vertex radius 2.9554 vs collision R 2.9576 (native max 3.0834)
REMODEL-CHECK  PASS C4 silhouette            worst view: covers 96.7% of native (>=95), adds 4.4% (<=5); front 98/4, back 98/4, left 98/2, right 98/2, top 98/2, bottom 98/2, iso 97/1, iso_rear 97/2
REMODEL-CHECK  PASS D1 HP_Weapon_0           muzzle: nearest geometry 0.0479 (<= 0.0592); clear along fire direction (0.0, 0.0, 1.0) for 0.148: yes
REMODEL-CHECK  PASS D1 HP_Weapon_1           muzzle: nearest geometry 0.0479 (<= 0.0592); clear along fire direction (0.0, 0.0, 1.0) for 0.148: yes
REMODEL-CHECK  PASS D1 HP_Weapon_2           muzzle: nearest geometry 0.0236 (<= 0.0592); clear along fire direction (0.0, 0.0, 1.0) for 0.148: yes
REMODEL-CHECK  PASS D1 HP_Weapon_3           muzzle: nearest geometry 0.0422 (<= 0.0592); clear along fire direction (0.0, 0.0, 1.0) for 0.148: yes
REMODEL-CHECK  PASS D4 HP_Cockpit_0          nearest canopy glass 0.1173 (<= 0.4436)
REMODEL-CHECK  PASS D3d lthrust              exit open to rear: yes; nearest geometry 0.1741 (<= 0.2366)
REMODEL-CHECK  PASS D3b lthrust              exhaust mask within 0.2366: 0.1741
REMODEL-CHECK  PASS D3f lthrust              static glow near nozzle: none
REMODEL-CHECK  PASS D3d rthrust              exit open to rear: yes; nearest geometry 0.1741 (<= 0.2366)
REMODEL-CHECK  PASS D3b rthrust              exhaust mask within 0.2366: 0.1741
REMODEL-CHECK  PASS D3f rthrust              static glow near nozzle: none
REMODEL-CHECK  PASS D7 rsmoke                smoke/rocket point open to rear: yes
REMODEL-CHECK  PASS D7 lsmoke                smoke/rocket point open to rear: yes
REMODEL-CHECK  PASS D6 trail                 trail point clear behind: yes
REMODEL-CHECK  PASS L2 Light_0               attached: navlens within 0.0592: 0.0078
REMODEL-CHECK  PASS L2 Light_1               attached: navlens within 0.0592: 0.0058
REMODEL-CHECK  PASS L2 Light_2               attached: navlens within 0.0592: 0.0008
REMODEL-CHECK  PASS L2 Light_3               attached: navlens within 0.0592: 0.0014
REMODEL-CHECK  PASS L2 Light_4               attached: navlens within 0.0592: 0.0046
REMODEL-CHECK  PASS G4 colour level          area-weighted brightness 0.388 vs native 0.389 (allowed 0.242-0.497); saturation 0.103 vs native 0.164 (max 0.284)
REMODEL-CHECK  PASS E2 hygiene               finite: True; degenerate triangles: 0 of 35956
REMODEL-CHECK  PASS F1 budget                35956 triangles, class fighter/scout (20000-40000)
REMODEL-CHECK  PASS H5b cockpit volume       solid (non-glass/cockpit) vertices within 0.177 of the eye: 0
REMODEL-CHECK  PASS H5c cockpit view         forward 45-degree cone: 10 of 81 rays blocked by solid geometry (<= 15%)
```

## How it maps to the original

The source uses raw (X, Y, Z) stations from the 560-triangle reference. Each material helper rotates by +90° around X to place (X, −Z, Y) in Sculta. GLB export restores +Z forward, +Y up with X unchanged. Every part has an origin pivot and unwrap. The fixed sidecar and collision data are unchanged.

- The narrow beak, shoulder wings, hexagonal pods, hump behind the canopy, low equipment box, rising tail and canted twin rudders track the original sections. I shortened the far tips at the tail to stay inside R. The native maximum vertex radius is 3.0834, beyond R of 2.957642. The remodel reaches 2.9554.
- The native texture supplied the dark grey-green plates and pale skull, hooked wing bones, dorsal vertebrae and flank ribs. Frequent RGB samples included (41,57,58), (58,69,66) and (197,206,206). The teeth and markings are individual relief pieces. The UVs place the single tail warning on negative X. The fin faces show dark panels, so I omitted a speculative emblem.
- I interpreted the painted fans as recessed compressors with spinners, the circles on the pod sides as service ports, the paired bright cheek dots as static lamps and the yellow belly motif as a rotor surround. I used the native glazing boundaries to place the canopy rails. The chassis under the eye is lowered for sight clearance. The forward cone has 10 blocked rays of 81, mostly at the lower edge.
- The two thrust points locate separate flared bells with neutral white `exhaust` interiors. The ducts stay open along the smoke rays and the tail spine clears the trail ray. Red on +X, green on −X and the three white lenses use `navlens` with no static emission. The four painted lower cheek dots alone use `glow`.
- Four bored barrels follow the two cheek, dorsal and chin stations. The texture shows no distinct tube at `missemt`. I used a shallow launch cassette and guides there. Its lower lip reaches the C2 limit within 0.00003 units.

The seat, headrest, console, throttle and stick use 220 triangles of `cockpit`. Suggested animation pivots in native units are stick (0, −0.158, 1.818), throttle (−0.156, −0.083, 1.693), seat (0, −0.111, 1.494). Export pivots stay at the common origin per brief. The eye remains (0, 0.095, 1.704).

The [forward](compare_iso.png), [aft](compare_iso_rear.png), [top](compare_top.png) and [right](compare_right.png) sheets use matching orthographic cameras and lights in Blender. For the native render only, I corrected inward winding and regenerated normals in memory. The checker read the original GLB. [Renders](renders/) also includes the Sculta preview.

## Problems

The only outstanding checker message is

```text
REMODEL-CHECK  FAIL D1 HP_Weapon_4           muzzle: nearest geometry 0.0672 (<= 0.0592); clear along fire direction (0.0, 0.0, 1.0) for 0.148: yes
```

The D1 target sphere lies wholly outside the C2 envelope. Run `python3 work/mount_fit.py` from the workspace root to reproduce this using only the native sidecar. In MDL space the single convex hull has a supporting face with outward unit normal (0.000095014, −0.999513585, 0.031186279) and plane constant 0.991856353. The projection of the fixed `missemt` point (0.019067, −1.055536, 1.075961) lies 0.096723251 beyond that plane. Native overhang is zero to checker precision.

C2 permits 0.029576420 beyond the plane. Every point on a triangle interpolates its vertices, so the same bound holds across each face. The nearest possible surface is therefore at least **0.067146831** away. D1 permits **0.059152840**, a shortfall of **0.007993991**. Moving the lip down to satisfy D1 violates C2. I retained the collision fit and a clear firing path. Neither test nor reference data was changed.

Earlier issues resolved during modelling included

```text
ERR: line 19: cyl(): invalid axis: got -0.932, not x, y or z (quote the axis if a variable or part has that name)
REMODEL-CHECK  FAIL D6 trail                 trail point clear behind: blocked at 0.0600
REMODEL-CHECK  FAIL E2 hygiene               finite: True; degenerate triangles: 44 of 26704
REMODEL-CHECK  WARN H5c cockpit view         forward 45-degree cone: 16 of 81 rays blocked by solid geometry (<= 15%)
```

Quoting the stud axis avoided parameter shadowing. Lowering the last dorsal panel cleared the trail. Removing the bevel on the small concave vertebral inlays eliminated collapsed faces. Moving the canopy hoop aft and lowering the front bridge cleared the sight warning. Thinner wing sections kept the relief inside the silhouette allowance. The Blender transcript includes Python API deprecation notices for the checker's material reads. These did not prevent G4 evaluation.

The workspace Git metadata is read-only. Commits were made against a temporary bare clone and collected in `wc_icadv.bundle`, including the exported GLB.

## Next

To unblock acceptance while keeping the native points and collision, review a D1 allowance of 0.0673 specifically for `wc_icadv/missemt`. This is a proposed exception only. Rerun the original acceptance workflow after the rules owner resolves the conflict. In-game throttle, afterburner, blink timing and cockpit-view review remain downstream inspector checks.
