## Result

All 50 checks passed using the six Blender commands in `BRIEF.md`. All eight muzzle positions passed D1, including clear fire paths. Every strict Sculta scene export rebuilt byte-for-byte. All parts have origin pivots, finite UVs and watertight geometry.

| Model | Triangles | FAIL/WARN | Lint |
|---|---:|---:|---|
| [wep01](compare_wep01.png) | 1,972 | 0/0 | 149 PART_INTERSECTION only |
| [wep02](compare_wep02.png) | 1,984 | 0/0 | 134 PART_INTERSECTION only |
| [wep03](compare_wep03.png) | 1,836 | 0/0 | 160 PART_INTERSECTION only |
| [wep04](compare_wep04.png) | 1,856 | 0/0 | 133 PART_INTERSECTION only |
| [wep05](compare_wep05.png) | 1,972 | 0/0 | 134 PART_INTERSECTION only |
| [wep06](compare_wep06.png) | 1,800 | 0/0 | 226 PART_INTERSECTION only |

[Compare all six pickups](compare_variants.png). Each model has a strict Sculta ISO preview in `renders/`, a four-view comparison and the full checker output in `check_STEM.txt` and `check_STEM.json`. The lowest eight-view coverage was 95.5% on wep05. The largest added area was 3.9% on wep03 and wep05. The largest span change was +2.81% on wep01's X axis.

## How it maps to the original

Each script uses thousandths of the raw native unit. Rotating +90° around X and scaling by 0.001 puts the geometry at Sculta coordinates (x, −z, y) in native units. The GLB exporter restores (x, y, z), with +Y up and +Z toward the muzzle. The sidecar frame points back along the barrel. The checker tests the exit path toward +Z. The engine retains the original points, collision and pickup scaling. None of these models has a thrust point.

The six native meshes are distinct. Wep02 through wep05 share a receiver construction with different longitudinal positions. Each file contains its own helpers so it builds independently. The texture samples guided the sRGB palettes. Dark seams, separate plates and raised strips replace painted details. Recessed metal liners sit inside the muzzle openings. The following interpretations resolve details that the low-poly geometry leaves ambiguous.

| Model | Native features and interpretation | G4 brightness, new / native | G4 saturation, new / native |
|---|---|---|---|
| wep01 | The narrow lower strip forms a return brace under the long hexagonal barrel. The broad brake has raised bands. The side disks read as trunnions, with three cyan slots and green indicators. | .235 / .237 | .075 / .129 |
| wep02 | Two copper-toned jackets meet one olive shroud. The front squares hold separate recessed outlets. The paired copper lines on the lower panels became exposed feeds. | .204 / .205 | .195 / .349 |
| wep03 | The Gat Gun has one native firing point and one square barrel. The tapered shroud keeps that single outlet. Cyan patches became glass, and the red stripes, rear bars and framed center mark became raised plates. | .205 / .251 | .175 / .429 |
| wep04 | The open cage has two lateral arms and one upper arm around a brass conductor. Gold lines became terminal contacts. The cyan slots and amber dot read as small static indicators. | .196 / .200 | .209 / .309 |
| wep05 | Both silver tubes have independent square brakes and bores. The side disk became a stepped trunnion above two cyan strips. A split rear switch follows the texture. | .277 / .306 | .065 / .193 |
| wep06 | The blue stripes became radiator fins on the octagonal housing and narrowing neck. The long tapered barrel ends in a double cone with a yellow check band. Red rear markings and green lights follow the texture. | .349 / .378 | .283 / .308 |

## Problems

There are no remaining checker warnings or failures. Sculta reports `parts volumetrically interpenetrate (add clearance or boolean-union)` for the intentional seating of collars, panels, lamps and other separate solids. E4 allows these contacts. An independent check found each model's parts connected through these intersections and no overlapping coplanar faces with matching normals.

Earlier diagnostics and fixes included the following.

- `ERR: line 8: cannot redefine built-in 'section'` prompted the helper rename to `octagon`.
- On wep01, `finite: True; degenerate triangles: 2 of 2018` came from two coincident corners on the rear loft. Separating the corners and reducing collar segments fixed E2 and the budget.
- On wep02, `2304 triangles, class pickup (500-2000)` and `worst view: covers 94.1% of native (>=95), adds 2.3% (<=5)` led to simpler clamps and tighter bevels. The housing now fills the original diagonal views.
- On wep03, `[WARN|EXTREME_ASPECT] redRimL: extreme aspect ratio (70.3:1 > 45.0:1)` and `[WARN|GRAZING_GAP] joint<->stripe1L: unintended micro-gap (min_dist=0.00007); seat flush with on()/align() or widen clearance` were resolved on both sides by thickening the buried strip sections and shortening their run. The first tail markings added 8.0% in front view. The final lofted strips follow both slopes of the taper.
- On wep05, `2076 triangles, class pickup (500-2000)` was resolved with eight-sided outlets. Insetting the side hardware on wep03 and wep05 brought the outer vertices within C2 tolerance.
- Blender logs `DeprecationWarning: 'Material.use_nodes' is expected to be removed in Blender 6.0` from the checker. Blender 5.3.1 completed G4 for both meshes in every pair. No checker changes were needed.
- Imported native normals left dark patches under studio lighting. The comparison sheets use flat face normals on temporary native previews with matched orthographic cameras and lights. All checks used the untouched reference GLBs. The controlled lighting can make metal highlights appear brighter than the G4 base colours.
- The workspace Git metadata was read-only. Commits were made with a temporary Git directory. `batch.bundle` contains the changes from `ed39ed67d2a09dca6666c6c5b3d220d8127c5df0`, including all six GLBs.

## Next

Review the [lineup](compare_variants.png) at pickup size, especially the red and cyan accents on wep03 and the separation of the two silver barrels on wep05. The next integration step is the in-game inspector and spin check at radius 5, with automatic LOD generation in the pack pipeline. No game repository was changed or in-game session run.
