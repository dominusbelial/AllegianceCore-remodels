## Result

**Carrier [SR] · drgcrr · 109,326 triangles · 53 PASS · 0 FAIL · 0 WARN.** The native full-detail mesh has 805 triangles. The remodel fits the 80,000–150,000 carrier budget.

| Measurement | Final result |
|---|---|
| Span change X / Y / Z | +0.60% / +0.68% / +0.46% |
| Eight silhouettes | Minimum coverage 98.1%, maximum addition 2.2% |
| Radius | 11.6556 of 11.6617 |
| Convex hull and shield | Zero vertices beyond either local tolerance |
| Brightness / saturation | 0.162 / 0.296 versus native 0.163 / 0.437 |
| Cockpit | 0 solid vertices inside the reserve, 1 of 81 cone rays blocked, central ray clear |
| Lights | 29 attached lenses, greatest record-to-lens distance 0.1702 |
| Geometry | 621 parts, 776 vertices in the largest imported mesh, finite UVs, zero degenerate or duplicate triangles |

Sculta 0.4.7 strict scene evaluation succeeded. [Lint](lint.log) returned 2,871 instances of the E4 exception `PART_INTERSECTION` and no other findings. These are intersections of separate parts, including adjacent armour foundations, collars and lamp sockets. A Blender mesh intersection graph connected every part to the main hull. Two strict exports matched byte for byte with SHA-256 `080c85ef7ed5e8783901798124cb733f591696bea2918c630d9b6f0476fec5d6`.

The complete [checker output](check.log) and [machine-readable results](check.json) accompany the [Sculta source](drgcrr.sculta) and [GLB](drgcrr.glb). The summary below comes from the ship profile at length 300.

```text
REMODEL-CHECK drgcrr.glb vs drgcrr.glb: 53 checks, 0 FAIL, 0 WARN
REMODEL-CHECK  PASS B2 size                  span change X +0.60% Y +0.68% Z +0.46% (limit 3%)
REMODEL-CHECK  PASS C2 convex hulls          outside: remodel 56.8% of verts (max 0.5092 units) vs native 43.6% (max 0.4976); verts beyond native+tol: 0 (worst by 0.0000)
REMODEL-CHECK  PASS C1 shield ellipsoid      outside: remodel 1.6% of verts (max 0.3091 norm) vs native 7.8% (max 0.3058); verts beyond native+tol: 0 (worst by 0.0000)
REMODEL-CHECK  PASS C3 radius                max vertex radius 11.6556 vs collision R 11.6617 (native max 11.6617)
REMODEL-CHECK  PASS C4 silhouette            worst view: covers 98.1% of native (>=95), adds 2.2% (<=5); front 100/2, back 100/2, left 99/2, right 99/2, top 100/2, bottom 100/2, iso 98/2, iso_rear 98/2
REMODEL-CHECK  PASS D4 HP_Cockpit_0          nearest canopy glass 0.1515 (<= 1.7493)
REMODEL-CHECK  PASS D3d thrust1              exit open to rear: yes; nearest geometry 0.4846 (<= 0.9329)
REMODEL-CHECK  PASS D3b thrust1              exhaust mask within 0.9329: 0.4846
REMODEL-CHECK  PASS D3f thrust1              static glow near nozzle: none
REMODEL-CHECK  PASS D3d thrust2              exit open to rear: yes; nearest geometry 0.4847 (<= 0.9329)
REMODEL-CHECK  PASS D3b thrust2              exhaust mask within 0.9329: 0.4847
REMODEL-CHECK  PASS D3f thrust2              static glow near nozzle: none
REMODEL-CHECK  PASS D3d thrust3              exit open to rear: yes; nearest geometry 0.5222 (<= 0.9329)
REMODEL-CHECK  PASS D3b thrust3              exhaust mask within 0.9329: 0.5222
REMODEL-CHECK  PASS D3f thrust3              static glow near nozzle: none
REMODEL-CHECK  PASS D3d thrust4              exit open to rear: yes; nearest geometry 0.5224 (<= 0.9329)
REMODEL-CHECK  PASS D3b thrust4              exhaust mask within 0.9329: 0.5224
REMODEL-CHECK  PASS D3f thrust4              static glow near nozzle: none
REMODEL-CHECK  PASS D6 trail                 trail point clear behind: yes
REMODEL-CHECK  PASS G4 colour level          area-weighted brightness 0.162 vs native 0.163 (allowed 0.084-0.226); saturation 0.296 vs native 0.437 (max 0.557)
REMODEL-CHECK  PASS E2 hygiene               finite: True; degenerate triangles: 0 of 109326
REMODEL-CHECK  PASS F1 budget                109326 triangles, class cruiser/carrier (80000-150000)
REMODEL-CHECK  PASS H5b cockpit volume       solid (non-glass/cockpit) vertices within 0.700 of the eye: 0
REMODEL-CHECK  PASS H5c cockpit view         forward 45-degree cone: 1 of 81 rays blocked by solid geometry (<= 15%)
```

## How it maps to the original

The Sculta workplane uses (x, −z, y) for a native point (x, y, z). Export restores +Z forward, +Y up and unchanged X. I used the native surface triangles as local frames for overlapping foundations and clipped, bevelled relief plates. The irregular shoulders, fuller positive-X flank, sloped belly, stepped drive lengths and offset bridge follow the original. The comparison sheets show [forward](compare_iso.png), [aft](compare_iso_rear.png), [top](compare_top.png) and [right](compare_right.png) views at matched scale. The left images are the supplied textured references. The right images use Blender studio lighting. [Sculta's ISO render](renders/iso.png) uses its own camera.

I interpreted the triangle pattern on `drgcrrbmp` as individual armour scales, the two needles as antenna masts and the tilted disc as a receiver. Colours come from locally averaged texture pixels with variation between panels and a brightness adjustment for flat paint. I treated the pale bridge marks as window lights and the green wall details on `dregcrrbaybmp` as guide lights. These use static `glow`. The red and green rim bands are raised `marking` panels. Each blinking light has a separate socket and non-emitting `navlens` in the record colour. An outward ray from each lens tip was clear for one model unit.

The four ribbed drive trunks terminate in pressure chambers and flared bells. Each has a white `exhaust` liner and throat. The physical mouths face aft toward negative Z. The supplied thrust and trail vectors point along positive Z, so the axial bores also clear the checker's positive-Z rays. All effect points and collision data remain native.

I visually checked the [green approach](renders/mdl_approach.png) and [red launch](renders/mdl_launch.png) along their axes. The docking ramp slopes down into the hull and the forward tube opens at the bow. The sidecar supplies garage1A–E and one launch point. Its seventh collision frame is the cockpit. A triangle–box intersection test found zero triangles in the A–E box shrunk by 0.5 per side. Its native bounds after shrinking are (−1.259344, 2.516085, −0.868873) through (1.770826, 3.521393, −0.636912).

The ship checker skips D5. I separately cast the station checker's 97-ray pattern with Blender's orthogonal basis, eight rings and a 0.01 start offset, out to 16 model units. I assumed the checker's default docking radius of 25 game units and scaled by 150 / 11.661704. Both central rays were clear. Peripheral rays intersect the native rims. The approach includes the 6.3-unit allowance, and the launch test uses the ship radius alone.

| Corridor | Blocked native | Blocked remodel | Nearest hit native / remodel |
|---|---:|---:|---:|
| Garage 1A | 46/97 | 43/97 | 0.01386 / 0.03006 |
| Launch | 21/97 | 21/97 | 0.02982 / 0.03344 |

The closed `canopy` follows the native bridge face, 0.1515 behind the fixed eye. The [forward eye render](renders/mdl_eye.png) hides the canopy. Interior fittings use 220 triangles in `cockpit`. All export nodes retain the required origin pivot. The named controls have these intended local rotation centres in raw MDL coordinates.

| Part | X | Y | Z |
|---|---:|---:|---:|
| stick | 1.147 | 2.877 | 3.690 |
| throttle | 0.627 | 2.856 | 3.635 |
| seat | 0.911 | 2.751 | 3.551 |

## Problems

The lower thrust points have radii 11.68935 and 11.69507, beyond the 11.661704 hard limit even at their centres. A full outlet at Z −11.652248 would violate C3. I kept the points fixed and placed the lower lips at Z −11.548, about 0.104 forward of those points and within 0.005 of the native aft edge. The upper lips sit at Z −10.368. All four nozzle tests pass.

Earlier construction and validation messages included the following.

- `ERR: line 10: list comprehension: total list comprehension iterations exceed limit (8192)` — I expanded the six profile corners explicitly.
- `ERR: line 10: unmatched ']' in macro 'scute'` — I removed the extra bracket after expanding the profile.
- `max vertex radius 15.4362 vs collision R 11.6617 (native max 11.6617)` — I corrected the local X rotation on the revolved drives.
- `[WARN|CONTACT_CHECK_INCOMPLETE] scene: contact check reached its pair budget (4096 of 4142 candidate pairs checked, 46 skipped)` — I joined neighbouring plates into larger panels. Final lint completes the contact pass.
- `query: uv: charts=52 util=34.5% stretch=1.023 inv=1` — I adjusted the unwrap angle on seven narrow joins. The final GLB has no collapsed UV triangles or inconsistent UV orientation within a part. Geometry and materials stayed identical.
- `DeprecationWarning: 'Material.use_nodes' is expected to be removed in Blender 6.0` appears in the Blender 5.3.1 checker log. The checker read both models' colours successfully. There are no checker WARN results.

I also narrowed the bridge crown and receiver to fit the local collision allowances, moved recessed lenses onto the lip, and added coupling rings at the two upper bell joints. The workspace Git directory was read-only. I made the commits in a temporary Git repository based on the original HEAD and supplied them in `drgcrr.bundle`. The built GLB is present separately under the workspace's existing ignore rule.

## Next

Verify the four throttle states, trail, blink timing and a dock/launch cycle in the game inspector when integrating the pack. This workspace run covered the exported mesh, static renders and geometric corridor checks. It did not run the game or generate the converter's downstream LODs.
