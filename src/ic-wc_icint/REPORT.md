## Result

**Interceptor 412 · wc_icint · 28 PASS, 1 FAIL, 0 WARN.** The forward gun point conflicts with the native collision envelope. Acceptance remains blocked on D1 for HP_Weapon_1. The supplied references, sidecar and checker are unchanged.

The strict scene contains 31,146 triangles in 503 parts. Its worst silhouette coverage is 98.6% and its greatest addition is 3.9%. A second strict export matched the GLB byte for byte. SHA-256 is `a0b7d79ead185cc85cccac19c9a350bf8a17f32e25cd2dd147ed7b16171d2fb2`.

[Sculta lint](lint.txt) reported 1,014 findings, all permitted `PART_INTERSECTION` contacts between separate parts. Plates seat into their backing, fittings enter their mounts and the internal components intersect the closed canopy. There were no other lint findings or strict build warnings. A separate Blender check found positive signed volumes, finite UVs and no coplanar face overlap between parts. The cockpit accounts for 212 triangles.

The [checker transcript](check.txt) and [machine-readable results](check.json) cover the delivered GLB. The complete rule output follows.

```text
REMODEL-CHECK wc_icint.glb vs wc_icint.glb: 29 checks, 1 FAIL, 0 WARN
REMODEL-CHECK  FAIL D1 HP_Weapon_1           muzzle: nearest geometry 0.3058 (<= 0.0441); clear along fire direction (0.0, 0.0, 1.0) for 0.110: yes
REMODEL-CHECK  PASS B2 size                  span change X -0.09% Y -0.07% Z +0.17% (limit -3% .. +3.0/+3.0/+3.0%, upper widened only to reach native mounts/lights)
REMODEL-CHECK  PASS C2 convex hulls          outside: remodel 11.2% of verts (max 0.0212 units) vs native 24.9% (max 0.0001); verts beyond native+tol: 0 (worst by 0.0000)
REMODEL-CHECK  PASS C1 shield ellipsoid      outside: remodel 22.5% of verts (max 0.3477 norm) vs native 38.3% (max 0.3509); verts beyond native+tol: 0 (worst by 0.0000)
REMODEL-CHECK  PASS C3 radius                max vertex radius 2.9487 vs collision R 2.2034 (native max 2.9560)
REMODEL-CHECK  PASS C4 silhouette            worst view: covers 98.6% of native (>=95), adds 3.9% (<=5); front 99/4, back 99/4, left 99/1, right 99/1, top 99/1, bottom 99/1, iso 99/1, iso_rear 100/1
REMODEL-CHECK  PASS D4 HP_Cockpit_0          nearest canopy glass 0.1229 (<= 0.3305)
REMODEL-CHECK  PASS D1 HP_Weapon_0           muzzle: nearest geometry 0.0007 (<= 0.0441); clear along fire direction (0.0, 0.0, 1.0) for 0.110: yes
REMODEL-CHECK  PASS D1 HP_Weapon_2           muzzle: nearest geometry 0.0186 (<= 0.0441); clear along fire direction (0.0, 0.0, 1.0) for 0.110: yes
REMODEL-CHECK  PASS D1 HP_Weapon_3           muzzle: nearest geometry 0.0203 (<= 0.0441); clear along fire direction (0.0, 0.0, 1.0) for 0.110: yes
REMODEL-CHECK  PASS D3d lthrust              exit open to rear: yes; nearest geometry 0.1186 (<= 0.1763)
REMODEL-CHECK  PASS D3b lthrust              exhaust mask within 0.1763: 0.1528
REMODEL-CHECK  PASS D3f lthrust              static glow near nozzle: none
REMODEL-CHECK  PASS D3d rthrust              exit open to rear: yes; nearest geometry 0.1183 (<= 0.1763)
REMODEL-CHECK  PASS D3b rthrust              exhaust mask within 0.1763: 0.1525
REMODEL-CHECK  PASS D3f rthrust              static glow near nozzle: none
REMODEL-CHECK  PASS D7 lsmoke                smoke/rocket point open to rear: yes
REMODEL-CHECK  PASS D7 rsmoke                smoke/rocket point open to rear: yes
REMODEL-CHECK  PASS D6 trail                 trail point clear behind: yes
REMODEL-CHECK  PASS L2 Light_0               floating (0.128 from native): remodel geometry within 0.0441: none
REMODEL-CHECK  PASS L2 Light_1               attached: navlens within 0.0441: 0.0096
REMODEL-CHECK  PASS L2 Light_2               attached: navlens within 0.0441: 0.0056
REMODEL-CHECK  PASS L2 Light_3               attached: navlens within 0.0441: 0.0085
REMODEL-CHECK  PASS L2 Light_4               attached: navlens within 0.0441: 0.0004
REMODEL-CHECK  PASS G4 colour level          area-weighted brightness 0.358 vs native 0.360 (allowed 0.222-0.461); saturation 0.122 vs native 0.163 (max 0.283)
REMODEL-CHECK  PASS E2 hygiene               finite: True; degenerate triangles: 0 of 31146
REMODEL-CHECK  PASS F1 budget                31146 triangles, class fighter/scout (20000-40000)
REMODEL-CHECK  PASS H5b cockpit volume       solid (non-glass/cockpit) vertices within 0.132 of the eye: 0
REMODEL-CHECK  PASS H5c cockpit view         forward 45-degree cone: 9 of 81 rays blocked by solid geometry (<= 15%)
```

## How it maps to the original

I used the native cross-sections for the belly, broad engine shoulders, pinched nose, swept low wings and canted rudders. The script works in raw mdl coordinates. Each finish helper turns (X,Y,Z) into Sculta (X,−Z,Y), unwraps the part and fixes the origin. GLB export restores +Z nose, +Y up and the original X sign. The cheek guns, nozzle spacing, wing roots and lens offsets retain the native left/right differences.

The circular areas on the shoulder fronts read as fan inlets in fig16bmp. I interpreted the dark nose patch as smoked glass, the two pale dots between the exhausts as fixed lamps, and the darker fields around the upper deck as access covers and cooling vents. The texture supplied the grey-green plate colours, dark seams, wing 88s, nose wedge and numeral, side arrows, cross emblems and striped aft collar. The cross is on the engine wall where the native UVs put it. I left the fins unmarked. The blurred lettering under the arrows was too small to read reliably.

The rear has two open metal bells with neutral white `exhaust` inserts. The four coloured `navlens` fixtures use the sidecar colours. Light_0 has no fixture. The wingtip rails are separate from the cheek weapons. The belly launch tube is recessed into a clear channel.

The closed `glass` canopy has an armoured rear fairing. I moved the bow aft from the painted division to clear the eye cone. The nine remaining blocked rays meet the lower nose. The eye stays at (0.011055, 0.319593, 1.132591). For rigging, use the following mdl-space pivots on the named cockpit parts. The exported part origins stay at zero as required by the brief.

| Part | X | Y | Z |
| --- | ---: | ---: | ---: |
| stick base | 0.011 | 0.13173 | 1.23466 |
| throttle base | 0.151 | 0.12750 | 1.13400 |
| seat lower hinge | 0.011 | 0.13454 | 0.95927 |

The sheets pair the supplied textured views with matched orthographic Blender renders at the same scale. [Forward quarter](compare_iso.png) · [Aft quarter](compare_iso_rear.png) · [Top](compare_top.png) · [Left](compare_left.png). [Sculta preview](renders/sculta_iso.png) uses the tool's own camera and lighting.

## Problems

The exact remaining error is

```text
REMODEL-CHECK  FAIL D1 HP_Weapon_1           muzzle: nearest geometry 0.3058 (<= 0.0441); clear along fire direction (0.0, 0.0, 1.0) for 0.110: yes
```

The sole convex collision hull has an outward plane with unit normal approximately (−0.02795650, −0.85805732, 0.51279253) and plane constant 1.36466941 in mdl space. The dot product at `fwepemt` (0.011055, −0.566175, 2.346484) is 1.68876101. That puts the point **0.324092** beyond this plane.

C2 allows 0.02203398 beyond native. Even rounding native's maximum overhang up to 0.0002 leaves a minimum distance of 0.301858 from the point to any compliant mesh. A triangle cannot project farther along this normal than its farthest vertex. D1 requires a distance of at most 0.04406796. These intervals do not overlap. The native GLB itself measured 0.3267 from the point. I kept the short, forward-facing muzzle at (0.011, −0.294, 2.156) and the fire corridor clear.

As a cross-check, I temporarily extended a barrel to the fixed point on a ventral cradle. The unmodified checker returned the following lines for that diagnostic build. I excluded the extension from the delivery.

```text
REMODEL-CHECK  FAIL B2 size                  span change X -0.09% Y -0.07% Z +3.73% (limit -3% .. +3.0/+3.0/+3.0%, upper widened only to reach native mounts/lights)
REMODEL-CHECK  FAIL C2 convex hulls          outside: remodel 11.9% of verts (max 0.3524 units) vs native 24.9% (max 0.0001); verts beyond native+tol: 348 (worst by 0.3304)
REMODEL-CHECK  FAIL C1 shield ellipsoid      outside: remodel 23.5% of verts (max 0.3477 norm) vs native 38.3% (max 0.3509); verts beyond native+tol: 348 (worst by 0.2022)
REMODEL-CHECK  PASS D1 HP_Weapon_1           muzzle: nearest geometry 0.0188 (<= 0.0441); clear along fire direction (0.0, 0.0, 1.0) for 0.110: yes
```

Two other literal limits differ from the supplied acceptance test. The native wingtips already exceed R. I followed the checker's C3 comparison against the native maximum, keeping the maximum radius at 2.9487 versus 2.9560 native. The thrust points also sit roughly 0.041 beyond the stern plane. I placed the bell lips at Z = −2.220, about 0.025 inboard of those points to respect C2, and left the exhausts open aft. The sidecar effect directions point along +Z, so the bell throats and centre passage also clear the checker's inward rays.

The workspace Git directory was read-only. I made the commits in a temporary clone and packaged the history in [wc_icint.bundle](wc_icint.bundle).

## Next

Resolve the fixed point upstream before accepting the model. If the offset is intentional, define a model-specific D1 allowance for the remote firing point while retaining the clearance test. Otherwise verify the original `fwepemt` frame against the intended chin muzzle. Rerun the supplied checker after that decision. In-game throttle, blink and pilot-view tests remain for the viewer stage.
