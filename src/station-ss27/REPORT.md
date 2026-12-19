## Result

**SS27 Garrison · 151,854 triangles · 61 PASS · 0 FAIL · 0 WARN.** The supplied Blender station checker ran against the unchanged native GLB and sidecar. Both launch paths are clear. The two approaches match native obstruction counts and the first hits are farther from the docking planes.

| Measurement | Remodel | Native |
|---|---:|---:|
| Largest vertex radius | 29.5396 | 30.6818 |
| Approach 1, blocked rays | 10/97 | 10/97 |
| Approach 2, blocked rays | 12/97 | 12/97 |
| Launch 1 and 2, blocked rays per exit | 0/97 | 0/97 |
| Triangles in either protected box | 0 | — |
| Area-weighted brightness | 0.414 | 0.456 |
| Area-weighted saturation | 0.208 | 0.258 |

Across eight views the minimum cover is 98.1% and maximum added area is 2.8%. All four turret housings pass. The largest distance from any of the 44 light points to its lens surface is 0.2077, within the 0.5919 allowance.

Sculta 0.4.7 ran with `--strict --scene`. Six further exports were byte-identical. The GLB SHA-256 is `bbac81c5440eb97e0b3ae006712d938a3b5bb17b0885d99d3ce008a4ce0ce998`. All 195 shared or individual meshes have finite positions, normals and UVs. The largest primitive has 358 vertices. The scene contains 1,380 mesh nodes.

[Lint](lint.txt) reports `LINT: 2328 finding(s)`. All are `PART_INTERSECTION` between separate parts, permitted by E4. These are seated components such as bezels on the apron, ribs crossing their backplates, bolts passing through armour and spars entering the hull. The contact graph connects all nodes. No other lint categories remain.

[Checker stdout](checker.txt) · [stderr](checker.stderr.txt) · [JSON](check.json) · [Source](ss27.sculta) · [Scene](ss27.glb)

<details>
<summary>Full checker results</summary>

```text
REMODEL-CHECK ss27.glb vs ss27.glb: 61 checks, 0 FAIL, 0 WARN
REMODEL-CHECK  PASS B2 size                  span change X -2.35% Y -0.03% Z +0.12% (limit 3%)
REMODEL-CHECK  PASS C2 convex hulls          outside: remodel 51.1% of verts (max 2.8885 units) vs native 54.4% (max 2.7633); verts beyond native+tol: 0 (worst by 0.0000)
REMODEL-CHECK  PASS C3 radius                max vertex radius 29.5396 vs collision R 29.5942 (native max 30.6818)
REMODEL-CHECK  PASS C4 silhouette            worst view: covers 98.1% of native (>=95), adds 2.8% (<=5); front 98/1, back 98/1, left 100/2, right 100/2, top 99/3, bottom 99/3, iso 98/0, iso_rear 98/0
REMODEL-CHECK  PASS D2 HP_Turret_0           turret pivot: nearest geometry 0.0535 (housing expected within 0.8878)
REMODEL-CHECK  PASS D2 HP_Turret_1           turret pivot: nearest geometry 0.0659 (housing expected within 0.8878)
REMODEL-CHECK  PASS D2 HP_Turret_2           turret pivot: nearest geometry 0.0653 (housing expected within 0.8878)
REMODEL-CHECK  PASS D2 HP_Turret_3           turret pivot: nearest geometry 0.0653 (housing expected within 0.8878)
REMODEL-CHECK  PASS L2 Light_0               attached: navlens within 0.5919: 0.2077
REMODEL-CHECK  PASS L2 Light_1               attached: navlens within 0.5919: 0.0899
REMODEL-CHECK  PASS L2 Light_2               attached: navlens within 0.5919: 0.0899
REMODEL-CHECK  PASS L2 Light_3               attached: navlens within 0.5919: 0.0899
REMODEL-CHECK  PASS L2 Light_4               attached: navlens within 0.5919: 0.0899
REMODEL-CHECK  PASS L2 Light_5               attached: navlens within 0.5919: 0.0899
REMODEL-CHECK  PASS L2 Light_6               attached: navlens within 0.5919: 0.1586
REMODEL-CHECK  PASS L2 Light_7               attached: navlens within 0.5919: 0.0112
REMODEL-CHECK  PASS L2 Light_8               attached: navlens within 0.5919: 0.0112
REMODEL-CHECK  PASS L2 Light_9               attached: navlens within 0.5919: 0.0112
REMODEL-CHECK  PASS L2 Light_10              attached: navlens within 0.5919: 0.0112
REMODEL-CHECK  PASS L2 Light_11              attached: navlens within 0.5919: 0.0112
REMODEL-CHECK  PASS L2 Light_12              attached: navlens within 0.5919: 0.1586
REMODEL-CHECK  PASS L2 Light_13              attached: navlens within 0.5919: 0.0112
REMODEL-CHECK  PASS L2 Light_14              attached: navlens within 0.5919: 0.0112
REMODEL-CHECK  PASS L2 Light_15              attached: navlens within 0.5919: 0.0112
REMODEL-CHECK  PASS L2 Light_16              attached: navlens within 0.5919: 0.0112
REMODEL-CHECK  PASS L2 Light_17              attached: navlens within 0.5919: 0.0112
REMODEL-CHECK  PASS L2 Light_18              attached: navlens within 0.5919: 0.0007
REMODEL-CHECK  PASS L2 Light_19              attached: navlens within 0.5919: 0.0402
REMODEL-CHECK  PASS L2 Light_20              attached: navlens within 0.5919: 0.0021
REMODEL-CHECK  PASS L2 Light_21              attached: navlens within 0.5919: 0.0295
REMODEL-CHECK  PASS L2 Light_22              attached: navlens within 0.5919: 0.0296
REMODEL-CHECK  PASS L2 Light_23              attached: navlens within 0.5919: 0.0846
REMODEL-CHECK  PASS L2 Light_24              attached: navlens within 0.5919: 0.0402
REMODEL-CHECK  PASS L2 Light_25              attached: navlens within 0.5919: 0.0112
REMODEL-CHECK  PASS L2 Light_26              attached: navlens within 0.5919: 0.0112
REMODEL-CHECK  PASS L2 Light_27              attached: navlens within 0.5919: 0.0112
REMODEL-CHECK  PASS L2 Light_28              attached: navlens within 0.5919: 0.0112
REMODEL-CHECK  PASS L2 Light_29              attached: navlens within 0.5919: 0.0112
REMODEL-CHECK  PASS L2 Light_30              attached: navlens within 0.5919: 0.1586
REMODEL-CHECK  PASS L2 Light_31              attached: navlens within 0.5919: 0.2077
REMODEL-CHECK  PASS L2 Light_32              attached: navlens within 0.5919: 0.0899
REMODEL-CHECK  PASS L2 Light_33              attached: navlens within 0.5919: 0.0899
REMODEL-CHECK  PASS L2 Light_34              attached: navlens within 0.5919: 0.0899
REMODEL-CHECK  PASS L2 Light_35              attached: navlens within 0.5919: 0.0899
REMODEL-CHECK  PASS L2 Light_36              attached: navlens within 0.5919: 0.0899
REMODEL-CHECK  PASS L2 Light_37              attached: navlens within 0.5919: 0.1586
REMODEL-CHECK  PASS L2 Light_38              attached: navlens within 0.5919: 0.0112
REMODEL-CHECK  PASS L2 Light_39              attached: navlens within 0.5919: 0.0112
REMODEL-CHECK  PASS L2 Light_40              attached: navlens within 0.5919: 0.0112
REMODEL-CHECK  PASS L2 Light_41              attached: navlens within 0.5919: 0.0112
REMODEL-CHECK  PASS L2 Light_42              attached: navlens within 0.5919: 0.0112
REMODEL-CHECK  PASS L2 Light_43              attached: navlens within 0.5919: 0.0007
REMODEL-CHECK  PASS G4 colour level          area-weighted brightness 0.414 vs native 0.456 (allowed 0.289-0.577); saturation 0.208 vs native 0.258 (max 0.378)
REMODEL-CHECK  PASS E2 hygiene               finite: True; degenerate triangles: 0 of 151854
REMODEL-CHECK  PASS F1 budget                151854 triangles, class station (100000-200000)
REMODEL-CHECK  PASS D5d bay 1                triangles inside bay box: 0
REMODEL-CHECK  PASS D5e approach 1           corridor 22.5 long, radius 3.41: blocked rays remodel 10 vs native 10 of 97 (first block 0.416 vs 0.373)
REMODEL-CHECK  PASS D5d bay 2                triangles inside bay box: 0
REMODEL-CHECK  PASS D5e approach 2           corridor 22.9 long, radius 3.41: blocked rays remodel 12 vs native 12 of 97 (first block 0.122 vs 0.087)
REMODEL-CHECK  PASS D5b launch1              launch corridor 3.38 long, radius 2.97, dir (0.0, 1.0, -0.0): blocked rays remodel 0 vs native 0 of 97
REMODEL-CHECK  PASS D5b launch2              launch corridor 3.38 long, radius 2.97, dir (0.0, -1.0, 0.0): blocked rays remodel 0 vs native 0 of 97
```

</details>

## How it maps to the original

- The script constructs profiles in raw MDL coordinates. Its final +90° X rotation maps each point to Sculta (x, −z, y). The GLB conversion restores (x, y, z). Paired parts turn around the nose axis, preserving the opposite hangar slopes and launch directions. The rear cassettes repeat at 120°. The turrets and mast lights use their individual asymmetric positions.
- The outboard corners taper inward because the original extends past R = 29.5942. The broadest part of each lower edge stays near the centre of the hangar. The resulting X span is 2.35% smaller. Y and Z spans change by −0.03% and +0.12%.
- Each hangar is a hollow passage between independent roof, sill and jamb parts. Green entry and red departure stripes follow the texture. As on the original, the launch points sit outboard of the mouths. The red sills face the launch points, leaving their full forward corridors empty. No doors cross the paths.
- The 36 green and eight white lenses use non-emissive `navlens`. Blinking stays with the game. The middle green tracks sit at |X| = 19.36 instead of 19.534 to keep the housing clear of an approach ray. The last row sits on the sloping sill at |Y| = 5.81. The original light records remain fixed. Red is painted on the launch rim. There are no red blink records, engines or cockpit on this station.
- H3 interpretations follow the supplied maps. The blue, cross-braced squares on `ss27insidebmp` became framed rear panels. The numbered patches became three illuminated lane numbers and the paired green spots became overhead indicators. The thin cyan edge and bright drum details became inset light strips and small windows. The four pointed turret markers became bearing rings with visible trunnions. The red shield, alternating cross and globe on `ss27bmp` became simplified reliefs on the fins. Painted wear is approximated by cooler and warmer replacement plates, dark joints and fasteners.
- The sampled full-map RGB means were approximately (95, 104, 101) and (98, 105, 104) on a 0–255 scale. The checker uses the area-weighted material samples above. These views show palette colours before any downstream grime or AO bake.

The comparisons use cropped, supplied textured views on the left and orthographic Blender renders of the export on the right, with matched scale and approximate camera angles. Lighting differs. The separate Sculta views use the tool's own axis conventions.

[Iso](compare_iso.png) · [Rear iso](compare_iso_rear.png) · [Top](compare_top.png) · [Right](compare_right.png) · [Sculta quad](renders/quad.png)

## Problems

- In an early transform test, the checker reported `span change X -2.35% Y -38.56% Z -0.50% (limit 3%)`. Baking the basis change into each prototype before instancing fixed the compound rotations.
- `ERR: line 189: inst(): scale components must be positive (usage: inst(proto, at=[(x,y,z),...], rot=[(rx,ry,rz),...], scale=, group=, name=))` was addressed by reflecting a separate prototype with `scale(-1,1,1)` instead of passing negative instance scales.
- `ERR: line 267: station(): total macro calls exceed limit (2048)` led to inlining the linear station dimensions. `[WARN|CONTACT_CHECK_INCOMPLETE] scene: contact check reached its pair budget (4096 of 4179 candidate pairs checked, 83 skipped)` was resolved by making each cross-braced cassette face from four larger blue plates. Wider rail sections and adjusted fixture seats resolved `EXTREME_ASPECT` and `GRAZING_GAP`.
- A plating pass reported `worst view: covers 98.0% of native (>=95), adds 6.7% (<=5)`. I recessed the roof, belly, threshold bands and cassette ends. Narrowing the pivot covers and sinking the edge strips cleared C2. I also checked the hull tolerance on all outside vertices in a separate diagnostic run.
- Blender printed `DeprecationWarning: 'Material.use_nodes' is expected to be removed in Blender 6.0` from the checker. It completed on Blender 5.3.1. An interrupted checker invocation was rerun to completion. The separate comparison render process logged `pa_write() failed while trying to wake up the mainloop: Operation not permitted` during shutdown and exited with 143 after saving the four PNGs. I opened and inspected all four.
- The workspace mounts `.git` read-only. The commits are in [ss27.bundle](ss27.bundle), built in a temporary clone. The working files are also present here.

## Next

Inspect docking, simultaneous departures and native blink timing in the game viewer when integrating the pack. The offline checker covers geometry and clearance. Live gameplay and the converter's LOD and material bake stages were outside this scratch workspace.
