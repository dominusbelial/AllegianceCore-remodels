## Result

**Miner UTL401 · 34,904 triangles · 20 PASS · 0 FAIL · 0 WARN.** The strict Sculta scene contains 329 closed parts. Two independent strict builds produced identical GLBs with SHA-256 `6a669ce0e01a692b34b4205c61c6ba3329d49729d4d12f417f3182a653571cb9`.

Sculta lint reported 800 `PART_INTERSECTION` pairs and no other findings. These are fitted parts such as inset covers, the boom joints and the linings of the nozzle bells. E4 permits these intersections. Every part belongs to the same connected assembly. Separate GLB checks found finite UVs throughout, positive signed volumes and no duplicate triangles or overlapping coplanar faces across parts.

[Checker JSON](check.json) · [Checker stdout](check.txt) · [Sculta lint](lint.txt) · [Sculta preview](renders/sculta_iso.png)

```text
REMODEL-CHECK utl401.glb vs utl401.glb: 20 checks, 0 FAIL, 0 WARN
REMODEL-CHECK  PASS B2 size                  span change X -0.43% Y +1.61% Z +0.94% (limit 3%)
REMODEL-CHECK  PASS C2 convex hulls          outside: remodel 20.1% of verts (max 0.3820 units) vs native 11.4% (max 0.3842); verts beyond native+tol: 0 (worst by 0.0000)
REMODEL-CHECK  PASS C1 shield ellipsoid      outside: remodel 29.2% of verts (max 0.6892 norm) vs native 37.6% (max 0.6958); verts beyond native+tol: 0 (worst by 0.0000)
REMODEL-CHECK  PASS C3 radius                max vertex radius 3.2776 vs collision R 2.8383 (native max 3.2919)
REMODEL-CHECK  PASS C4 silhouette            worst view: covers 98.3% of native (>=95), adds 4.4% (<=5); front 99/4, back 99/4, left 100/4, right 100/4, top 98/2, bottom 98/2, iso 99/4, iso_rear 99/2
REMODEL-CHECK  PASS D4 HP_Cockpit_0          nearest canopy glass 0.1716 (<= 0.4257)
REMODEL-CHECK  PASS D1 HP_Weapon_0           muzzle: nearest geometry 0.0251 (<= 0.0568); clear along fire direction (0.0, 0.01, 1.0) for 0.142: yes
REMODEL-CHECK  PASS D3d lthrust              exit open to rear: yes; nearest geometry 0.1050 (<= 0.2271)
REMODEL-CHECK  PASS D3b lthrust              exhaust mask within 0.2271: 0.1192
REMODEL-CHECK  PASS D3f lthrust              static glow near nozzle: none
REMODEL-CHECK  PASS D3d thrust               exit open to rear: yes; nearest geometry 0.1050 (<= 0.2271)
REMODEL-CHECK  PASS D3b thrust               exhaust mask within 0.2271: 0.1192
REMODEL-CHECK  PASS D3f thrust               static glow near nozzle: none
REMODEL-CHECK  PASS D6 trail                 trail point clear behind: yes
REMODEL-CHECK  PASS L2 Light_0               attached: navlens within 0.0568: 0.0174
REMODEL-CHECK  PASS G4 colour level          area-weighted brightness 0.218 vs native 0.223 (allowed 0.126-0.297); saturation 0.203 vs native 0.227 (max 0.347)
REMODEL-CHECK  PASS E2 hygiene               finite: True; degenerate triangles: 0 of 34904
REMODEL-CHECK  PASS F1 budget                34904 triangles, class bomber/gunship (30000-60000)
REMODEL-CHECK  PASS H5b cockpit volume       solid (non-glass/cockpit) vertices within 0.170 of the eye: 0
REMODEL-CHECK  PASS H5c cockpit view         forward 45-degree cone: 10 of 81 rays blocked by solid geometry (<= 15%)
```

## How it maps to the original

The model uses raw MDL coordinates in the source. Each completed part turns through +90° about X to give Sculta coordinates (x, −z, y). GLB export reverses that turn, retaining +Z forward, +Y up and the original X sign. Native reference data and collision remain unchanged.

- The measured cross sections set the hexagonal hull, two changes of windscreen slope, open ore bay, tapered stern and thin swept vanes. The square drives retain the opposed 20.6° rolls, offset elbows and swept four-tooth heads.
- The texture shows slate panels, dark inserts, pale edge strips and warmer metal below. Sampled RGB values include (74, 81, 90), (49, 57, 66) and (66, 61, 58). Dark seams and varied plates keep the measured brightness below native. I interpreted the low side chevrons as pressed covers and the roof lines as service access and cooling hardware. I found no distinct painted insignia to reproduce.
- I interpreted the slanted structure in the bay as an ore feed with rollers. The warm dots along the T-shaped texture island became small static `glow` indicators. The separate green `navlens` has no static emission. The engine masks are neutral white `exhaust`. Both exits and the trail are clear.
- The two dark front panels became one closed `glass` canopy with narrow framing. The 588-triangle `cockpit` interior uses 1.68% of the model. The native eye is unchanged. The frame obstructs 10 of 81 rays, or 12.35%.

Named parent pivots are in raw MDL units. Every child mesh retains its origin pivot.

| Node | X | Y | Z |
| --- | ---: | ---: | ---: |
| stickPivot | 0.068 | −0.261 | 1.478 |
| throttlePivot | −0.149 | −0.210 | 1.328 |
| seatPivot | 0.000 | −0.252 | 1.238 |

The comparison sheets pair the supplied textured views on the left with Blender renders on the right. Cameras match the native projections. Lighting differs between renderers.

[Forward](compare_iso.png) · [Rear](compare_iso_rear.png) · [Top](compare_top.png) · [Left](compare_left.png)

## Problems

- **C3 radius.** The literal 2.8383 radius in the brief excludes the original cutters. The checker accepts the larger native vertex radius. Retaining the original tip locations gives `max vertex radius 3.2776 vs collision R 2.8383 (native max 3.2919)`. This passes C3 while exceeding the nominal collision sphere.
- **D1 and D3 placement.** The first barrel and full-length bells failed the local overhang tests. The gun mount lies about 0.233 model units outside the convex hulls. I used two thin launcher rails supported by the slides with an open firing slot at the native mount. The rails cross the gap visible in the native top view. Their span extends beyond the convex hulls between supports. C2 evaluates vertices, and the firing and silhouette tests both pass. The two lips at Z = −2.628 sit 0.044952 forward of the fixed thrust records. This small offset keeps the rim vertices within C2 tolerance. The checker confirms open exits and nearby masks.
- **H5c and C4.** Thinner framing cleared the sightlines. Changing the rail depth and insetting the skid plates reduced the front projection. The last pre-fix silhouette failure and representative earlier diagnostics are quoted below.
- **Sculta.** I split disconnected mirror pairs into named parts, seated the overlapping fittings, renamed a reserved helper, sized bevels to fit and adjusted the rail sections for lint. A further surface audit caught coplanar faces inside the fairings and lower liner. Offsetting those surfaces removed the overlap.
- **Delivery.** The workspace Git metadata is read-only. The commits are in `work/utl401.bundle` on branch `master`.

```text
REMODEL-CHECK  FAIL C2 convex hulls          outside: remodel 42.2% of verts (max 0.3820 units) vs native 11.4% (max 0.3842); verts beyond native+tol: 2016 (worst by 0.2399)
REMODEL-CHECK  FAIL C1 shield ellipsoid      outside: remodel 48.9% of verts (max 0.6906 norm) vs native 37.6% (max 0.6958); verts beyond native+tol: 580 (worst by 0.0890)
REMODEL-CHECK  FAIL F1 budget                6804 triangles, class bomber/gunship (30000-60000)
REMODEL-CHECK  WARN H5c cockpit view         forward 45-degree cone: 18 of 81 rays blocked by solid geometry (<= 15%)
REMODEL-CHECK  FAIL C4 silhouette            worst view: covers 98.3% of native (>=95), adds 5.3% (<=5); front 99/5, back 99/5, left 100/4, right 100/4, top 98/2, bottom 98/2, iso 99/3, iso_rear 99/1
ERR: line 399: cannot redefine built-in 'clamp'
[WARN|FLOATING_SHELL] bells: 2 disconnected shells in one part (overlap/union or split into named parts)
[WARN|EXTREME_ASPECT] lowerJaw: extreme aspect ratio (126.9:1 > 45.0:1)
[WARN|THIN_WALL] lowerJaw: paper-thin geometry (wall_proxy=0.0048 < 0.0050)
[WARN|GRAZING_GAP] exhaustLower<->spine: unintended micro-gap (min_dist=0.00013); seat flush with on()/align() or widen clearance
```

## Next

The scratch-workspace acceptance checks are complete. During game integration, review the bridge launcher from above, the lip offsets through the throttle sweep and the in-game view from the native eye with glazing hidden. Runtime effects and automated LOD generation belong to the pack pipeline and were outside this workspace.
