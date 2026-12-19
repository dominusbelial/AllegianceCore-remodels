## Result

All 43 checks passed using the six Blender commands in the brief. Each full-detail GLB rebuilt byte-for-byte from its matching Sculta file with `eval --strict --scene`. Each lint count below consists entirely of the permitted `PART_INTERSECTION` finding.

| Model | Triangles | FAIL/WARN | Lint |
|---|---:|---:|---:|
| [wep90 · SkyRip](compare_wep90.png) | 1,804 | 0/0 | 129 intersections |
| [wep400 · Striker](compare_wep400.png) | 1,708 | 0/0 | 139 intersections |
| [wep401 · Gauss Gun](compare_wep401.png) | 1,860 | 0/0 | 119 intersections |
| [wep402 · Mini-Dis](compare_wep402.png) | 1,972 | 0/0 | 126 intersections |
| [wep403 · Pulse Laser](compare_wep403.png) | 1,912 | 0/0 | 155 intersections |
| [wep405 · Rocket Targeting](compare_wep405.png) | 2,000 | 0/0 | 122 intersections |

[All six comparisons](compare_variants.png) · [Sculta renders](renders/). Each `check_STEM.json` has a matching `.txt` console log. Worst silhouette coverage was 95.9%, largest added area was 4.3% and largest span change was 2.42%. All parts have finite UVs and positive signed volume. The separate parts form a connected assembly for each weapon.

## How it maps to the original

The scripts draw in native coordinates. Rotating +90° around X places (x, y, z) at (x, −z, y) in Sculta. Its GLB conversion returns (x, y, z), keeping the original origin and scale. All part pivots are at the origin. Native sidecars and collision data remain unchanged. Only wep401 has a weapon point. Its mouth is on the +Z axis through (0, 0.0788, 0.649). D1 found geometry 0.0061 from the point against a limit of 0.0130 and a clear forward ray. No models have thrust, trail, smoke or rocket points.

The palette uses sampled native texture colours. G4 brightness below is remodel / native. Saturation stayed below native on all six. Where the geometry left details ambiguous, the texture guided these interpretations.

- **SkyRip · 0.282 / 0.283** — The crosswise octagonal drum carries green inserts. The warm top, amber neck, slanted cooling slots and cyan readout follow the texture. The shorter lower cylinder reads as a return line. Only the main tube has a muzzle brake and bore.
- **Striker · 0.284 / 0.285** — The original barrel runs along +X over a long lower shoe. The three round spots become dark port inserts. The aqua flag, swept lines, yellow tabs and rear window follow the side print.
- **Gauss Gun · 0.515 / 0.515** — Yellow rectangles become individual coil covers around the tapered octagonal action. The narrow waist widens into a double cone with a dark open bore. The red latch and green indicators follow the rear texture.
- **Mini-Dis · 0.293 / 0.304** — The narrow stepped tail meets a ridged casing. Red side banks broaden toward the muzzle. Eight staggered cross-drillings open through both walls of the barrel jacket onto a darker inner sleeve.
- **Pulse Laser · 0.292 / 0.293** — The raised green tab and four green rectangles on each side read as tinted glass. The cooler wraps the original cylindrical bulge. The slender guide ends in a hollow collar with a recessed optical face.
- **Rocket Targeting · 0.398 / 0.399** — The stacked rectangular housing carries a circular inspection cover. The texture maps green reticles onto the transverse end caps, interpreted as paired sights. The raised X-M follows the front stencil.

The comparison sheets use the native and delivered GLBs with a shared orthographic camera, framing and lights per pair. Native clockwise faces were reversed and shaded flat in the temporary Blender render scene to show the texture outward. The files under `ref/` were untouched. Each sheet includes both obliques, the broad side and the top. The broad side of wep400 is its native front. Long top views are turned horizontally to fit.

## Problems

The brief's absolute radius limit conflicts with native dimensions on three models. The supplied C3 test uses the larger of R and the native maximum, with a 1.0001 multiplier. I retained the native reach. The following values are from the final checker output.

| Model | R | Native maximum | Remodel maximum |
|---|---:|---:|---:|
| wep400 | 2.4405 | 2.6410 | 2.6345 |
| wep401 | 0.6490 | 0.6555 | 0.6555 |
| wep403 | 4.7007 | 6.1607 | 6.1501 |

Earlier checker failures and the changes that resolved them follow.

- **wep90** — `3284 triangles, class pickup (500-2000)`. Simplified concentric end plates and cylinder profiles.
- **wep400** — `span change X -0.24% Y -0.08% Z +6.45% (limit 3%)`. Seated the raised plates deeper in the sidewalls.
- **wep402** — `2220 triangles, class pickup (500-2000)` and `outside: remodel 9.6% of verts (max 2.3025 units) vs native 6.8% (max 2.4063); verts beyond native+tol: 36 (worst by 0.0150)`. Reduced the port and sleeve segment counts and lowered the ridge vents.
- **wep403** — `outside: remodel 37.9% of verts (max 1.1783 units) vs native 51.5% (max 1.1889); verts beyond native+tol: 14 (worst by 0.0371)`. Narrowed the connector and pulled the lower rear plate corners forward.
- **wep405** — `2496 triangles, class pickup (500-2000)` and `worst view: covers 93.2% of native (>=95), adds 0.7% (<=5); front 98/1, back 98/1, left 98/0, right 98/0, top 99/1, bottom 99/1, iso 93/0, iso_rear 93/0`. Reduced ring segmentation, squared the case shoulders and restored the width of the top block.

Sculta draft errors were `ERR: line 24: | mirror(): expected string`, `ERR: line 51: unknown identifier 'i'`, `ERR: line 19: cannot redefine built-in 'shell'` and `ERR: line 40: loft(): expected list of (a, b) pairs`. The scripts use individually named reflected copies, explicit indices, a forging helper and flat lists of section points. Solid revolve profiles explicitly reach the axis. Splitting disconnected pieces resolved `FLOATING_SHELL`. Deepening the Striker track and widening the laser rails resolved `EXTREME_ASPECT`. Remaining `PART_INTERSECTION` warnings are intentional overlaps at seats, panels, liners and other attached parts. A separate triangle check found no overlapping coplanar faces with matching normals.

Blender printed `DeprecationWarning: 'Material.use_nodes' is expected to be removed in Blender 6.0` from the supplied checker. Both texture and base-colour sampling completed on Blender 5.3.1. There were no checker WARN results.

Git reported `fatal: Unable to create '<workspace:pickups-w4>/.git/index.lock': Read-only file system`. Another batch used the same temporary helper path. I replayed only the W4 commits in an isolated clone of the original checkout. They are delivered in `batch.bundle` based on `d3d2331`.

## Next

Review the [batch sheet](compare_variants.png) for the draft equipment style, especially the relative prominence of the coloured inserts at treasure size. The pack converter's automatic LOD generation and an in-game spin review remain downstream integration steps. This workspace validation covers the six full-detail replacements.
