## Result

**Stealth Fighter · wc_icsf · ship 411** — 38,296 triangles, 30 passes, 0 FAIL, 0 WARN. The worst of eight views covers 98.3% of the original silhouette. The greatest added area is 2.6%.

Sculta strict scene evaluation produced 486 watertight, single-shell parts. All meshes have UVs, finite attributes and positive signed volumes. The 532 cockpit triangles use 1.39% of the model. The 894 findings in [lint.txt](lint.txt) are all permitted `PART_INTERSECTION` reports, including the layered armour, pressed-in fittings and mounts. The intersection graph connects every part to the hull. There are no `FLOATING_SHELL` findings or approximate booleans.

The [scene](wc_icsf.glb) rebuilt byte-for-byte from [the Sculta source](wc_icsf.sculta). Its SHA-256 is `940dbddd821f09205decf18aea11a09e2c8bbf1b9064318463e55f29b672b25f`. The workspace's Git metadata is read-only, so [wc_icsf.bundle](wc_icsf.bundle) carries the commits. The exported GLB is alongside the bundle, as the repository ignores generated GLBs.

[Full Blender output](check.txt) and [machine-readable results](check.json) accompany the final checker lines below.

```text
REMODEL-CHECK wc_icsf.glb vs wc_icsf.glb: 30 checks, 0 FAIL, 0 WARN
REMODEL-CHECK  PASS B2 size                  span change X +0.23% Y +0.86% Z -0.09% (limit -3% .. +3.0/+3.0/+3.0%, upper widened only to reach native mounts/lights)
REMODEL-CHECK  PASS C2 convex hulls          outside: remodel 8.0% of verts (max 0.0290 units) vs native 13.6% (max 0.0000); verts beyond native+tol: 0 (worst by 0.0000)
REMODEL-CHECK  PASS C1 shield ellipsoid      outside: remodel 33.6% of verts (max 0.2936 norm) vs native 46.0% (max 0.2861); verts beyond native+tol: 0 (worst by 0.0000)
REMODEL-CHECK  PASS C3 radius                max vertex radius 3.3566 vs collision R 3.2046 (native max 3.3594)
REMODEL-CHECK  PASS C4 silhouette            worst view: covers 98.3% of native (>=95), adds 2.6% (<=5); front 98/2, back 98/2, left 99/3, right 99/3, top 99/2, bottom 99/2, iso 99/1, iso_rear 99/1
REMODEL-CHECK  PASS D2 HP_Turret_0           turret pivot: nearest geometry 0.0208 (housing expected within 0.0961)
REMODEL-CHECK  PASS D1 HP_Weapon_0           muzzle: nearest geometry 0.0008 (<= 0.0641); clear along fire direction (-0.0, -0.0, 1.0) for 0.160: yes
REMODEL-CHECK  PASS D1 HP_Weapon_1           muzzle: nearest geometry 0.0485 (<= 0.0641); clear along fire direction (0.0, -0.0, 1.0) for 0.160: yes
REMODEL-CHECK  PASS D1 HP_Weapon_2           muzzle: nearest geometry 0.0093 (<= 0.0641); clear along fire direction (0.0, 0.0, -1.0) for 0.160: yes
REMODEL-CHECK  PASS D1 HP_Weapon_3           muzzle: nearest geometry 0.0485 (<= 0.0641); clear along fire direction (0.0, 0.0, 1.0) for 0.160: yes
REMODEL-CHECK  PASS D1 HP_Weapon_4           muzzle: nearest geometry 0.0519 (<= 0.0641); clear along fire direction (-0.0, -0.0, 1.0) for 0.160: yes
REMODEL-CHECK  PASS D4 HP_Cockpit_0          nearest canopy glass 0.0776 (<= 0.4807)
REMODEL-CHECK  PASS D2 HP_Turret_1           turret pivot: nearest geometry 0.0282 (housing expected within 0.0961)
REMODEL-CHECK  PASS D3d lthrust              exit open to rear: yes; nearest geometry 0.0421 (<= 0.2564)
REMODEL-CHECK  PASS D3b lthrust              exhaust mask within 0.2564: 0.0596
REMODEL-CHECK  PASS D3f lthrust              static glow near nozzle: none
REMODEL-CHECK  PASS D3d rthrust              exit open to rear: yes; nearest geometry 0.0421 (<= 0.2564)
REMODEL-CHECK  PASS D3b rthrust              exhaust mask within 0.2564: 0.0596
REMODEL-CHECK  PASS D3f rthrust              static glow near nozzle: none
REMODEL-CHECK  PASS D7 lsmoke                smoke/rocket point open to rear: yes
REMODEL-CHECK  PASS D7 rsmoke                smoke/rocket point open to rear: yes
REMODEL-CHECK  PASS D6 trail                 trail point clear behind: yes
REMODEL-CHECK  PASS L2 Light_0               attached: navlens within 0.0641: 0.0534
REMODEL-CHECK  PASS L2 Light_1               attached: navlens within 0.0641: 0.0092
REMODEL-CHECK  PASS L2 Light_2               attached: navlens within 0.0641: 0.0015
REMODEL-CHECK  PASS G4 colour level          area-weighted brightness 0.390 vs native 0.407 (allowed 0.255-0.519); saturation 0.135 vs native 0.238 (max 0.358)
REMODEL-CHECK  PASS E2 hygiene               finite: True; degenerate triangles: 0 of 38296
REMODEL-CHECK  PASS F1 budget                38296 triangles, class fighter/scout (20000-40000)
REMODEL-CHECK  PASS H5b cockpit volume       solid (non-glass/cockpit) vertices within 0.192 of the eye: 0
REMODEL-CHECK  PASS H5c cockpit view         forward 45-degree cone: 11 of 81 rays blocked by solid geometry (<= 15%)
```

## How it maps to the original

The source uses the native X, Y, Z coordinates. A +90° X rotation takes them to Sculta (X, −Z, Y). GLB export reverses that rotation, preserving the X sign, +Y up and +Z nose. The fixed mounts, sidecar and native collision data are unchanged.

- The broad forward wedge narrows at the waist into the tapered spine. Three deep bands cross the paired ventral cooler trunks. The raked fins retain the slight lateral and fore-aft offset between the two sides. I treated small differences between corresponding hull vertices as modelling tolerances and mirrored the paired mechanical details.
- The forward smoked canopy follows the cockpit eye at (0, −0.177, 2.367). I interpreted the raised glazed structure as a separate observation blister beneath the dorsal turret. The sloped window in the tail texture surrounds the aft turret. The checker found no solid vertices in the reserved eye volume. The lower nose and sill account for the 11 blocked rays at the periphery of the cone.
- The long guns terminate at the forward pair of mounts. The short guns sit in cutouts. The negative-X auxiliary gun faces aft as recorded for `rwepemt1`. The fifth launcher sits under the keel. Both turret housings come within 0.032 of their native pivots.
- Each outboard hexagonal casing has a forward fan, side cover, striped skirt and rear-facing bell at Z ≈ 0.406. The two recessed white `exhaust` masks leave colour and brightness to the game. I interpreted the other blue patches under the tail as cooler openings because they have no thrust records. Only painted indicators and the tiny blue gun inserts use static `glow`. The three `navlens` fixtures use the recorded colours without static emission.
- I sampled the atlas for the green-grey armour, darker seams and warm markings. The large upper plate sample averaged about (128, 143, 132) in 8-bit RGB. The fin devices, six-blade belly insignia, pod bands and dorsal stripes are raised `marking` parts. The atlas guided the three-louvre intakes, service lids and ribbed spine. Flat palette materials omit the painted grime and highlights.

Named cockpit parent pivots in raw MDL space are also present in the GLB. Individual part pivots stay at the datum.

| Node | X | Y | Z |
|---|---:|---:|---:|
| `seat` | 0 | −0.393 | 2.290 |
| `stick` | 0 | −0.471 | 2.553 |
| `throttle` | −0.179 | −0.446 | 2.398 |

The comparison sheets use matching orthographic cameras, scale and studio lighting. Native is on the left in each of the [forward](compare_iso.png), [aft](compare_iso_rear.png), [top](compare_top.png) and [right](compare_right.png) views. The native GLB has clockwise winding. I reversed it in the temporary Blender comparison scene while preserving its supplied normals and UVs. The checker used the untouched reference. [Renders](renders/) include Sculta's iso and quad views and five Blender views.

## Problems

**C3 and the white nose light conflict if the nominal radius is applied literally.** Light_0 lies 3.4100 units from the origin. Even the closest allowed lens surface needs a radius of at least 3.3459, beyond R = 3.2046. The supplied checker compares against the larger of R and the native mesh maximum. The remodel reaches 3.3566, inside the native 3.3594. The lens centre is about 0.0609 from the record and its nearest surface is 0.0534 away. I kept the record fixed.

Earlier diagnostics and their resolutions follow. The first yoke used degrees in trigonometric functions that take radians. I corrected the hexagon, reduced its vertical span, tilted the turret bases and lowered the fin sockets. The canopy now uses explicit loft sections and separate struts. I split mirrored assemblies into individual named parts. Lowering the central sill and repositioning the forward frame restored the view.

```text
ERR: line 69: invariant violation on 'yokes': self-intersecting surface on result (faces of one shell pass through each other) near (0.883, -0.801, -0.336); reduce bevel/shell/solidify thickness or widen overlap/clearance (auto-rolled back)
ERR: line 29: | bevel(): bevel: width=0.005 folds faces through each other near (0.241, -0.474, 2.852) (there is almost no room between these edges); use a smaller width, select fewer edges, or bevel before adding fine detail
- [WARN|FLOATING_SHELL] barrels: 2 disconnected shells in one part (overlap/union or split into named parts)
REMODEL-CHECK  FAIL C2 convex hulls          outside: remodel 29.3% of verts (max 0.1659 units) vs native 13.6% (max 0.0000); verts beyond native+tol: 850 (worst by 0.1339)
REMODEL-CHECK  FAIL C1 shield ellipsoid      outside: remodel 41.0% of verts (max 0.2936 norm) vs native 46.0% (max 0.2861); verts beyond native+tol: 162 (worst by 0.0346)
REMODEL-CHECK  FAIL F1 budget                7912 triangles, class fighter/scout (20000-40000)
REMODEL-CHECK  WARN H5c cockpit view         forward 45-degree cone: 17 of 81 rays blocked by solid geometry (<= 15%)
```

The first fit model lacked surface hardware. The completed weapon, nozzle, armour and cockpit assemblies bring it into budget. Blender 5.3.1 also printed `DeprecationWarning: 'Material.use_nodes' is expected to be removed in Blender 6.0` from the supplied checker's colour sampler. G4 ran successfully and there were no final checker warnings.

## Next

The remaining review belongs in the game inspector. Check the throttle sweep, blinking lenses, smoke and trail, then inspect the forward view with the canopy hidden. The static renders cannot show the runtime effects. Pack conversion, LOD generation and in-game performance tests are outside this scratch build.
