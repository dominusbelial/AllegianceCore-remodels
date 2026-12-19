## Result

**Scout 410 · fig13 — 28,328 triangles · 24 checks passed · 0 FAIL · 0 WARN**

The worst silhouette coverage was 97.6% and the largest addition was 4.3%. The eye volume is clear. Two of the 81 view rays hit trim at the lower windshield and nose lamp. The remaining 79 were clear.

Sculta 0.4.7 evaluated the complete scene in strict mode. All 490 parts are watertight and have UVs. The exported UVs passed a finite-value check. A separate triangle check detected no overlapping coplanar faces between parts. The 464 interior triangles account for 1.64% of the total.

[Lint output](lint.txt) contains 913 `PART_INTERSECTION` findings and no other findings. The contacts join separately named fittings, plates, frames, fasteners and machinery to the shell or their adjoining parts. All parts connect to the hull through these contacts. E4 allows these intersections.

Two exports matched byte for byte, including one with the Sculta preview enabled. The GLB SHA-256 is `6f5e0a33a246e9540139a165aea5af0a0a9a0aa200b70afa3a3cabc55e93b533`.

```sh
~/.local/bin/sculta eval --strict --scene --out work/fig13.glb --render work/renders/sculta_iso.png --view iso --size 1400 work/fig13.sculta
~/.local/bin/sculta lint work/fig13.sculta
```

The supplied Blender checker produced [the complete log](check.txt) and [JSON](check.json).

```text
REMODEL-CHECK fig13.glb vs fig13.glb: 24 checks, 0 FAIL, 0 WARN
REMODEL-CHECK  PASS B2 size                  span change X -0.75% Y +0.09% Z +0.20% (limit 3%)
REMODEL-CHECK  PASS C2 convex hulls          outside: remodel 13.0% of verts (max 0.1576 units) vs native 20.2% (max 0.1387); verts beyond native+tol: 0 (worst by 0.0000)
REMODEL-CHECK  PASS C1 shield ellipsoid      outside: remodel 0.0% of verts (max -0.0003 norm) vs native 0.7% (max 0.0000); verts beyond native+tol: 0 (worst by 0.0000)
REMODEL-CHECK  PASS C3 radius                max vertex radius 2.0304 vs collision R 2.0316 (native max 2.0316)
REMODEL-CHECK  PASS C4 silhouette            worst view: covers 97.6% of native (>=95), adds 4.3% (<=5); front 99/4, back 99/4, left 99/4, right 99/4, top 98/1, bottom 98/1, iso 98/2, iso_rear 98/2
REMODEL-CHECK  PASS D1 HP_Weapon_0           muzzle: nearest geometry 0.0089 (<= 0.0406); clear along fire direction (0.0, 0.0, 1.0) for 0.102: yes
REMODEL-CHECK  PASS D4 HP_Cockpit_0          nearest canopy glass 0.0662 (<= 0.3047)
REMODEL-CHECK  PASS D1 HP_Weapon_1           muzzle: nearest geometry 0.0016 (<= 0.0406); clear along fire direction (0.0, 0.0, 1.0) for 0.102: yes
REMODEL-CHECK  PASS D3d lthrust              exit open to rear: yes; nearest geometry 0.0818 (<= 0.1625)
REMODEL-CHECK  PASS D3b lthrust              exhaust mask within 0.1625: 0.0886
REMODEL-CHECK  PASS D3f lthrust              static glow near nozzle: none
REMODEL-CHECK  PASS D3d rthrust              exit open to rear: yes; nearest geometry 0.0736 (<= 0.1625)
REMODEL-CHECK  PASS D3b rthrust              exhaust mask within 0.1625: 0.0796
REMODEL-CHECK  PASS D3f rthrust              static glow near nozzle: none
REMODEL-CHECK  PASS D7 rsmoke                smoke/rocket point open to rear: yes
REMODEL-CHECK  PASS D7 lsmoke                smoke/rocket point open to rear: yes
REMODEL-CHECK  PASS D6 trail                 trail point clear behind: yes
REMODEL-CHECK  PASS L2 Light_0               attached: navlens within 0.0406: 0.0126
REMODEL-CHECK  PASS L2 Light_1               attached: navlens within 0.0406: 0.0165
REMODEL-CHECK  PASS L2 Light_2               attached: navlens within 0.0406: 0.0139
REMODEL-CHECK  PASS E2 hygiene               finite: True; degenerate triangles: 0 of 28328
REMODEL-CHECK  PASS F1 budget                28328 triangles, class fighter/scout (20000-40000)
REMODEL-CHECK  PASS H5b cockpit volume       solid (non-glass/cockpit) vertices within 0.122 of the eye: 0
REMODEL-CHECK  PASS H5c cockpit view         forward 45-degree cone: 2 of 81 rays blocked by solid geometry (<= 15%)
```

## How it maps to the original

The source sketches sections in raw model space. A final +90° X rotation takes (x, y, z) to (x, −z, y) in Sculta. GLB export takes this back to (x, y, z), leaving the nose along +Z, up along +Y and the red fin on +X. The sidecar and collision geometry are unchanged. The shape follows the wide aft shoulder, pinched keel, stepped underside and thin outriggers. The negative-X fin is 0.060 closer to the centreline and its foil has a different height and sweep. The negative-X pod sits slightly farther aft.

I interpreted the texture’s front circles as compressor hubs and the dark gaps under the spine as vents between armoured steps. The six pale shoulder slits use static `glow`. The red, white and green fixtures use unlit-by-default `navlens` colours for the game blink. The yellow and black cuffs, belly stripes and stylised fin insignia are separate `marking` plates based on the texture. All three aft apertures have neutral white `exhaust` masks, including the one at `trail`. The two smoke paths and the trail path are clear. The rod ends in a flared gun muzzle. The belly hardpoint has a short forward-facing missile shoe.

I used a closed, smoked `glass` shell for the large windshield and extended the lower pane to clear the sightline. The cockpit eye remains at (0, 0.115, 0.777). The three moving parts have named GLB pivots. Other parts use the origin.

| Node | Pivot in raw model units (X, Y, Z) |
| --- | --- |
| `stick` | (0.054, −0.137, 0.886) |
| `throttle` | (−0.129, −0.129, 0.805) |
| `seat` | (0, 0.033, 0.650) |

The comparison sheets pair the supplied textured views with orthographic Blender renders at matching scale and closely matched angles. The new studio lighting makes the plates brighter. See [forward quarter](compare_iso.png), [rear quarter](compare_iso_rear.png), [top](compare_top.png) and [right](compare_right.png).

## Problems

**Thrust-plane fit.** At the two exact thrust coordinates, the checker’s convex-hull distances are 0.0573 and 0.0471. The nearest native surfaces are inside the hull and C2 permits only 0.0203 extra. Extending the physical rims to those planes failed C2. I kept the thrust coordinates unchanged and placed the outer retainer lips at Z −1.405 and −1.415, about 0.043 and 0.034 forward of the respective FX planes. The axes line up to within 0.001. D3d passes its open-path and proximity checks. Exact coplanarity remains the geometric compromise.

The initial strict build gave these checker errors.

```text
REMODEL-CHECK  FAIL C2 convex hulls          outside: remodel 38.1% of verts (max 0.1690 units) vs native 20.2% (max 0.1387); verts beyond native+tol: 629 (worst by 0.0412)
REMODEL-CHECK  FAIL C3 radius                max vertex radius 2.0492 vs collision R 2.0316 (native max 2.0316)
REMODEL-CHECK  FAIL C4 silhouette            worst view: covers 97.3% of native (>=95), adds 5.3% (<=5); front 99/3, back 99/3, left 97/5, right 97/5, top 99/1, bottom 99/1, iso 99/2, iso_rear 99/3
REMODEL-CHECK  FAIL F1 budget                4712 triangles, class fighter/scout (20000-40000)
```

I fitted the rear steps to the native profile, shortened the fin cap, moved the lens inward and reduced the height of the raised plates. The final triangle count includes the turbine blades, heat shields, fasteners, cockpit and armour. The checker found no remaining violations.

An early lint diagnostic was `[WARN|FLOATING_SHELL] stators: 36 disconnected shells in one part (overlap/union or split into named parts)`. I split the blades, radiator petals and repeated assemblies into named solids and thickened narrow rings. This also removed the aspect and thin-wall findings.

Git returned `fatal: Unable to create '<workspace:fig13>/.git/index.lock': Read-only file system`. I used a temporary copy of the Git metadata for incremental commits and packaged them in [fig13.bundle](fig13.bundle). The compiled [GLB](fig13.glb) is delivered alongside the bundle as specified by the workspace ignore rule.

## Next

In the game inspector, check the thrust sprites against the recessed lips at idle, half throttle, full throttle and afterburner. Check blink timing, smoke, the centre trail and the pilot view with the canopy hidden. These runtime effects are outside the static Blender checker.
