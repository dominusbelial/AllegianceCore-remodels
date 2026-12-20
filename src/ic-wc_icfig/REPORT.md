## Result

**30 PASS, 0 FAIL, 0 WARN** with the 2026-12-19 D1 amendment. C2 found zero vertices beyond the allowed limit. The missile muzzle is 0.0976 units from `HP_Weapon_4` against a limit of 0.1497. All five firing paths are clear.

The strict Sculta scene export has **23,316 triangles in 436 closed parts**. A second strict export matched byte for byte. The GLB SHA-256 is `16c60d8318672690e549a21e95c577bde4e8518e85646862529646432c8bd65e`.

[Lint output](lint.txt) contains 876 `PART_INTERSECTION` findings and no other findings. The overlaps seat the separate shells, fixtures and trim. All parts connect to the keel through those intersections. A separate triangle check found no overlapping coplanar faces between parts. Every primitive has finite UVs.

[Full checker log](check.txt) · [Machine-readable results](check.json)

```text
REMODEL-CHECK wc_icfig.glb vs wc_icfig.glb: 30 checks, 0 FAIL, 0 WARN
REMODEL-CHECK  PASS B2 size                  span change X -0.28% Y +0.72% Z -2.51% (limit -3% .. +3.0/+3.0/+3.0%, upper widened only to reach native mounts/lights)
REMODEL-CHECK  PASS C2 convex hulls          outside: remodel 4.0% of verts (max 0.0286 units) vs native 7.8% (max 0.0000); verts beyond native+tol: 0 (worst by 0.0000)
REMODEL-CHECK  PASS C1 shield ellipsoid      outside: remodel 9.2% of verts (max 0.3073 norm) vs native 9.3% (max 0.3139); verts beyond native+tol: 0 (worst by 0.0000)
REMODEL-CHECK  PASS C3 radius                max vertex radius 2.9553 vs collision R 2.9576 (native max 3.0834)
REMODEL-CHECK  PASS C4 silhouette            worst view: covers 97.9% of native (>=95), adds 4.0% (<=5); front 99/4, back 99/4, left 99/3, right 99/3, top 99/3, bottom 99/3, iso 98/1, iso_rear 98/2
REMODEL-CHECK  PASS D1 HP_Weapon_0           muzzle: nearest geometry 0.0234 (<= 0.2267, native itself is 0.2119 away); clear along fire direction (0.0, 0.0, 1.0) for 0.148: yes
REMODEL-CHECK  PASS D1 HP_Weapon_1           muzzle: nearest geometry 0.0234 (<= 0.2256, native itself is 0.2108 away); clear along fire direction (0.0, 0.0, 1.0) for 0.148: yes
REMODEL-CHECK  PASS D1 HP_Weapon_2           muzzle: nearest geometry 0.0212 (<= 0.0592); clear along fire direction (0.0, 0.0, 1.0) for 0.148: yes
REMODEL-CHECK  PASS D1 HP_Weapon_3           muzzle: nearest geometry 0.0422 (<= 0.0592); clear along fire direction (0.0, 0.0, 1.0) for 0.148: yes
REMODEL-CHECK  PASS D4 HP_Cockpit_0          nearest canopy glass 0.1197 (<= 0.4436)
REMODEL-CHECK  PASS D1 HP_Weapon_4           muzzle: nearest geometry 0.0976 (<= 0.1497, native itself is 0.1349 away); clear along fire direction (0.0, 0.0, 1.0) for 0.148: yes
REMODEL-CHECK  PASS D3d lthrust              exit open to rear: yes; nearest geometry 0.1457 (<= 0.2366)
REMODEL-CHECK  PASS D3b lthrust              exhaust mask within 0.2366: 0.1457
REMODEL-CHECK  PASS D3f lthrust              static glow near nozzle: none
REMODEL-CHECK  PASS D3d rthrust              exit open to rear: yes; nearest geometry 0.1443 (<= 0.2366)
REMODEL-CHECK  PASS D3b rthrust              exhaust mask within 0.2366: 0.1443
REMODEL-CHECK  PASS D3f rthrust              static glow near nozzle: none
REMODEL-CHECK  PASS D7 rsmoke                smoke/rocket point open to rear: yes
REMODEL-CHECK  PASS D7 lsmoke                smoke/rocket point open to rear: yes
REMODEL-CHECK  PASS D6 trail                 trail point clear behind: yes
REMODEL-CHECK  PASS L2 Light_0               attached: navlens within 0.0592: 0.0127
REMODEL-CHECK  PASS L2 Light_1               attached: navlens within 0.0592: 0.0082
REMODEL-CHECK  PASS L2 Light_2               attached: navlens within 0.0592: 0.0154
REMODEL-CHECK  PASS L2 Light_3               attached: navlens within 0.0592: 0.0146
REMODEL-CHECK  PASS L2 Light_4               attached: navlens within 0.0592: 0.0082
REMODEL-CHECK  PASS G4 colour level          area-weighted brightness 0.380 vs native 0.416 (allowed 0.261-0.529); saturation 0.159 vs native 0.187 (max 0.307)
REMODEL-CHECK  PASS E2 hygiene               finite: True; degenerate triangles: 0 of 23316
REMODEL-CHECK  PASS F1 budget                23316 triangles, class fighter/scout (20000-40000)
REMODEL-CHECK  PASS H5b cockpit volume       solid (non-glass/cockpit) vertices within 0.177 of the eye: 0
REMODEL-CHECK  PASS H5c cockpit view         forward 45-degree cone: 11 of 81 rays blocked by solid geometry (<= 15%)
```

## How it maps to the original

[Forward quarter](compare_iso.png) · [Aft quarter](compare_iso_rear.png) · [Top](compare_top.png) · [Left](compare_left.png)

The source uses raw model coordinates. Each finished part rotates +90° around X to put height on Sculta Z and the nose on Sculta −Y. GLB export restores +Y up, +Z forward and the native X sign. The asymmetric wing and fin offsets, separate engine centres, unequal gun stations and offset missile rail follow the reference. The fin trailing points stop at Z −2.82 and the chin barrel at +2.866 to fit the collision sphere. The sidecar and native art are unchanged.

The atlas guided the details missing from the 498-triangle mesh. I interpreted the pod discs as intakes and service fans, the small paired cheek dots as static lights, the belly swirl as a marked access cover and the dark raised spine as the emblem carrier. The texture places the crest beside the cockpit, so the fins carry plain segmented panels. Grey-green plate and dark trim samples came from the atlas, including RGB (169,180,165) on the nose and (62,78,74) on the wing. The studio renders use different lighting from the supplied native views. G4 measures a slightly darker remodel. The two white annular exhaust masks leave the smoke paths open. The game supplies their colour and the five navigation blinks.

The separate smoked canopy encloses the eye at (0, 0.095, 1.704). Cockpit furniture uses 264 triangles. The suggested local rotation points below are in raw model coordinates. All exported part origins remain at zero per the Sculta brief.

| Control | Pivot (X, Y, Z) |
| --- | --- |
| stick | (0.050, −0.149, 1.806) |
| throttle | (−0.156, −0.132, 1.686) |
| seat | (0, −0.171, 1.556) |

## Problems

The previous build exceeded C2 at three copies of the same vertex on the missile lip. The sidecar assigns that launcher to `HP_Weapon_4` (`missemt`). The paired guns at `HP_Weapon_0` and `HP_Weapon_1` remain 0.0234 units from their mounts.

I raised the tube axis from Y −0.949 to −0.939 and narrowed the octagonal profile, reducing the lip radius from 0.047415 to 0.019. The muzzle stays at Z 1.0741 and clears the keel. The native mesh is 0.1349 units from the mount. Amended D1 allows the larger of 2% of R and that native distance plus 0.5% of R, so the tube fits without a collision exception.

Run `python3 work/mount_fit.py` from the workspace to check the exported tube against the native hull planes. All 66 distinct tube vertices sit inside the hull with at least 0.000823 units of clearance before C2 tolerance. The other 435 parts match the previous GLB, including geometry, UVs and materials. I regenerated all four comparison sheets. Only the left sheet changed because the tube is hidden in the other three views.

The first keel loft crossed its own lower bevel. I raised the belt above the bevel and rebuilt in strict mode. The parser also required plain numeric rotation angles.

```text
ERR: line 30: invariant violation on 'keel': self-intersecting surface on result (faces of one shell pass through each other) near (0.645, 0.026, -0.511); reduce bevel/shell/solidify thickness or widen overlap/clearance (auto-rolled back)
ERR: line 185: expected ')', got identifier 'deg'
```

The workspace Git metadata was read-only. I committed through a temporary copy and bundled the history in `wc_icfig.bundle`.

## Next

The offline checks pass. In the game inspector, review the launch effect at the fixed missile mount, cockpit view, throttle sweep and blinking fixtures.
