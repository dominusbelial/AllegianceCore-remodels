## Result

Sm Std Constructor **utl402** (type 97, also used by 110) passed all **17 checks with 0 FAIL and 0 WARN** using the supplied ship command at length 50.0. The scene contains **58,060 triangles** in 274 closed parts. All parts have finite UVs and origin pivots. The largest individual mesh has 2,314 exported positions.

Two strict Sculta scene builds, with different preview views, produced identical GLBs. SHA-256 is `7aebf6b654211b1a18fc5a5ad83c291e08556f4f2367da421872ed00a4cdecfe`.

Lint reported 479 findings, all `PART_INTERSECTION` between separate parts as allowed by E4. The covers overlap their seals, fittings seat into their supports, and the main sections interlock. [Lint findings](lint.txt) list each pair. There are no disconnected-shell or grazing-gap findings.

[JSON results](check.json) and [checker output](check.txt) accompany the build.

```text
REMODEL-CHECK utl402.glb vs utl402.glb: 17 checks, 0 FAIL, 0 WARN
REMODEL-CHECK  PASS B2 size                  span change X +0.82% Y +2.47% Z -0.76% (limit 3%)
REMODEL-CHECK  PASS C2 convex hulls          outside: remodel 8.7% of verts (max 0.1163 units) vs native 5.9% (max 0.0826); verts beyond native+tol: 0 (worst by 0.0000)
REMODEL-CHECK  PASS C1 shield ellipsoid      outside: remodel 8.8% of verts (max 0.4691 norm) vs native 22.0% (max 0.4751); verts beyond native+tol: 0 (worst by 0.0000)
REMODEL-CHECK  PASS C3 radius                max vertex radius 6.3454 vs collision R 6.3748 (native max 6.4595)
REMODEL-CHECK  PASS C4 silhouette            worst view: covers 97.4% of native (>=95), adds 3.7% (<=5); front 99/4, back 99/4, left 99/2, right 99/2, top 99/0, bottom 99/0, iso 97/0, iso_rear 98/1
REMODEL-CHECK  PASS D4 HP_Cockpit_0          nearest canopy glass 0.0220 (<= 0.9562)
REMODEL-CHECK  PASS D3d thrust               exit open to rear: yes; nearest geometry 0.1293 (<= 0.5100)
REMODEL-CHECK  PASS D3b thrust               exhaust mask within 0.5100: 0.3181
REMODEL-CHECK  PASS D3f thrust               static glow near nozzle: none
REMODEL-CHECK  PASS D6 trail                 trail point clear behind: yes
REMODEL-CHECK  PASS L2 Light_0               attached: navlens within 0.1275: 0.0145
REMODEL-CHECK  PASS L2 Light_1               attached: navlens within 0.1275: 0.0169
REMODEL-CHECK  PASS G4 colour level          area-weighted brightness 0.223 vs native 0.226 (allowed 0.128-0.301); saturation 0.234 vs native 0.275 (max 0.395)
REMODEL-CHECK  PASS E2 hygiene               finite: True; degenerate triangles: 0 of 58060
REMODEL-CHECK  PASS F1 budget                58060 triangles, class corvette/constructor (50000-90000)
REMODEL-CHECK  PASS H5b cockpit volume       solid (non-glass/cockpit) vertices within 0.382 of the eye: 0
REMODEL-CHECK  PASS H5c cockpit view         forward 45-degree cone: 10 of 81 rays blocked by solid geometry (<= 15%)
```

## How it maps to the original

Sculta coordinates (x, aft, height) export as native (x, height, −aft). The nose points along +Z and up is +Y. Neither collision nor the native sidecar changed. The four sloping upper bays retain the different spacing at the roof and waist. The narrower wheelhouse, cutback prow, recessed keel, swept rear yokes and thin drooping vanes follow the native sections.

The texture's blue-gray panel samples averaged roughly RGB (67, 75, 85) and (51, 59, 69). The glazing sample averaged (42, 42, 32). I interpreted the dark trapezoids as access doors and the paired warm panes as smoked glazing. The repeated dark roof details became locking bars. The low-poly shoulder and belly shapes do not define moving tools, so I interpreted them as folded jacks and tool drawers with circular sockets. The rear sloping plate carries cooling fins. These are static details. I found no distinct painted light dots, illuminated windows, insignia or stripes to reproduce as `glow` or `marking`.

The single trapezoidal nozzle ends at aft station 6.2441115 around native Y −0.54876834. The recessed `exhaust` uses white base and emission. Runtime effects supply its color and the trail. Separate unlit `navlens` fixtures carry green on −X and red on +X. No weapon mounts are present.

The closed `canopy` uses `glass`. The native eye remains at (0, 0.530, 3.651). The optional interior is omitted. Proposed future pivot positions in native XYZ are seat (0, 0.150, 3.540), stick (0.150, 0.125, 3.855) and throttle (−0.235, 0.145, 3.655). These are layout references for a future cockpit.

The [iso](compare_iso.png), [rear iso](compare_iso_rear.png), [top](compare_top.png) and [right side](compare_right.png) sheets use matched orthographic cameras and lighting. Additional [stern](renders/stern.png), [underside](renders/under.png) and [Sculta](renders/sculta_quad.png) views show the fittings.

## Problems

The initial blockout produced these messages.

```text
REMODEL-CHECK  FAIL C1 shield ellipsoid      outside: remodel 65.4% of verts (max 0.4684 norm) vs native 22.0% (max 0.4751); verts beyond native+tol: 298 (worst by 0.0497)
REMODEL-CHECK  FAIL C4 silhouette            worst view: covers 91.3% of native (>=95), adds 1.7% (<=5); front 91/1, back 91/1, left 99/0, right 99/0, top 95/1, bottom 95/1, iso 97/1, iso_rear 97/2
REMODEL-CHECK  FAIL F1 budget                7680 triangles, class corvette/constructor (50000-90000)
REMODEL-CHECK  WARN H5c cockpit view         forward 45-degree cone: 13 of 81 rays blocked by solid geometry (<= 15%)
```

The round nozzle crossed the local shield limit. I fitted a trapezoidal opening to the splayed keel. Matching all eight corners of each yoke restored the frontal outline. The hardware brought the model into budget. Lowering the coaming cleared the central sight line. A later full-width metal brow blocked too much of the view, so the central joint is glass and only the ends have solid clips. Of the ten final blocked rays, eight meet the lower coaming and two meet the outer rails.

Further fitting exposed these limits.

```text
REMODEL-CHECK  FAIL B2 size                  span change X +0.99% Y +4.06% Z -0.76% (limit 3%)
REMODEL-CHECK  FAIL C2 convex hulls          outside: remodel 11.6% of verts (max 0.1401 units) vs native 5.9% (max 0.0826); verts beyond native+tol: 328 (worst by 0.0374)
REMODEL-CHECK  FAIL C4 silhouette            worst view: covers 97.5% of native (>=95), adds 6.5% (<=5); front 100/7, back 100/7, left 99/2, right 99/2, top 99/0, bottom 99/0, iso 98/0, iso_rear 98/1
REMODEL-CHECK  FAIL C1 shield ellipsoid      outside: remodel 8.9% of verts (max 0.4691 norm) vs native 22.0% (max 0.4751); verts beyond native+tol: 100 (worst by 0.0099)
```

I lowered the deck hardware and roof grip, reduced the light housings, inset the jack assemblies and raised the drawer guides. I also widened the glazing joint and seated the vents and heat shield deeper to clear these lint findings.

```text
- [WARN|EXTREME_ASPECT] windshield_joint: extreme aspect ratio (45.9:1 > 45.0:1)
- [WARN|GRAZING_GAP] afterbay<->shield_cap: unintended micro-gap (min_dist=0.00100); seat flush with on()/align() or widen clearance
- [WARN|GRAZING_GAP] crown<->vent_1: unintended micro-gap (min_dist=0.00007); seat flush with on()/align() or widen clearance
```

The same gap affected vents 2–4. No checker warning remains. For comparison renders only, I reversed the native clockwise faces in memory while retaining the authored normals. This corrected dark backface shading in Blender. The checker read the unchanged reference GLB.

The workspace Git metadata is read-only. The commits are in `utl402.bundle`. The generated GLB is supplied separately in this directory as specified by the repository ignore rules.

## Next

Review the canopy from the native eye and test throttle, afterburner, trail and navigation blinking at both game sizes in the inspector. These runtime checks were outside the scratch workspace. The supplied renders show static materials.
