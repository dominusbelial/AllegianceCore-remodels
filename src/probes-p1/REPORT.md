## Result

**61 checks passed across six models.** All six Sculta sources rebuilt byte-for-byte with strict scene export. The original Blender checker ran with the commands in BRIEF.md. Each model links to a matched comparison. The JSON and full console output are in `check_<model>.json` and `check_<model>.txt`.

| Model | Triangles | FAIL/WARN | Lint |
|---|---:|---:|---|
| [utl02](compare_utl02.png) | 2,948 | 0/0 | 313 PART_INTERSECTION only |
| [utl04](compare_utl04.png) | 3,720 | 0/0 | 538 PART_INTERSECTION only |
| [utl23](compare_utl23.png) | 2,190 | 0/0 | 140 PART_INTERSECTION only |
| [utl74](compare_utl74.png) | 2,340 | 0/0 | 315 PART_INTERSECTION only |
| [dn_faphshtwr](compare_dn_faphshtwr.png) | 2,332 | 0/0 | 311 PART_INTERSECTION only |
| [acs40](compare_acs40.png) | 1,864 | 0/0 | 170 PART_INTERSECTION only |

The tightest silhouette coverage was 95.5% on utl02. The largest added area was 4.4% on dn_faphshtwr. All 18 attached lights passed L2. A separate check of exported sRGB colours confirmed the record colours, including both violet lenses. Every component has finite UVs and positive signed volume. Each assembly forms one connected set through its part contacts.

## How it maps to the original

Sculta coordinates `(x, y, z)` export as native `(x, z, −y)`. Native +Z is Sculta −Y and native +Y is Sculta +Z. The checker confirmed the frame against all six native bounding boxes, hulls, radii and eight-view silhouettes. No native sidecar, mount or collision data changed. Every part uses an origin pivot and unwrap. Each of these six stems has its own mesh. Shared helpers are repeated in the standalone sources.

The [batch comparison](compare_variants.png) shows each pair at a common scale. Individual sheets use the full-detail native GLB and replacement with matched orthographic cameras and lights for iso, rear iso, top and right. In the temporary Blender comparison scene I reversed the native clockwise faces while preserving their vertex normals for lighting. The Sculta previews in `renders/` use Sculta’s own iso camera.

I sampled the native texture pixels and compared the resulting solid colours with G4. These are palette models. The plates and seams simplify the source textures’ grime and fine patterns.

- **utl02** keeps the swept gold cheeks, overhead crest, lower purple crystal and central lance. I read the texture’s interlocking motifs as raised inlays and its green dots as indicators. The hollow muzzle ends at native Z 0.740 on the weapon axis. The MDL record gives −Z. The checker uses the CVH forward vector +Z, so the aperture faces +Z. D1 measured 0.0157 to the rim with 0.094 clear. The six lenses are red, violet, violet, red, white and white in record order.
- **utl04** retains the octagonal drum, asymmetric four blue wings, two offset hexagons and copper horn. I interpreted the blue grid as solar cells and the orange hexagon centres as static reflectors with luminous cores. The four white edge lamps and red and green drum lamps have separate non-emissive lenses. There is no thrust point.
- **utl23** keeps the pentagonal scanner and rear can, diamond hub and two long aerials. I treated the cyan slits and five amber cells per arm as painted lights. The green end lenses sit on the optical ports. Both green records extend beyond the original faces, so the housings stop within L2 and C2. The aerial tips are red.
- **utl74** keeps the two-degree lean, blue arrays, folded vanes, dark electronics and red tip lights. I read the bright amber texture as a field emitter and gave its long tip static emission.
- **dn_faphshtwr** follows the native broad foil, dorsal and ventral forks, twin fairings and forward needle. The dark areas became recessed panels and cooling slots. The red stripes are raised marking plates. The sidecar has no weapon or light points. Native vertices reach 8.7521 despite R 8.1193. Tapering the outer tips and bringing the aft points inward kept the maximum radius at 8.1153. X and Z spans changed by −2.13% and −2.26%.
- **acs40** keeps the octagonal waist and tapered shoulders. The texture supplied the alternating contacts and grilles, light and dark shoulder plates and yellow trefoils on both caps. The countermeasure and cash box share this mesh.

## Problems

No final checker WARN or FAIL remains. The only Sculta lint message is `[WARN|PART_INTERSECTION]` with `parts volumetrically interpenetrate (add clearance or boolean-union)`. This covers intentional joints between individual panels, supports, grilles, fasteners, housings and lenses under E4. I staggered shared edges and plate depths. A separate check found no remaining overlapping coplanar triangles facing the same way across parts.

The following diagnostics drove the geometry revisions.

- acs40 reported `2120 triangles, class pickup (500-2000)`. Four-sided contact heads cut the count to 1,864. Lowering the hatch tiers also cleared C2.
- utl74 reported `attached: navlens within 0.0765: 0.0938` and `attached: navlens within 0.0765: 0.0928`. Rotating the array around the correct axis brought both to 0.0132. Widening the outer rails cleared `[WARN|THIN_WALL] rail0_0: paper-thin geometry (wall_proxy=0.0044 < 0.0050)` and its symmetric counterparts.
- utl04 reported `max vertex radius 6.4182 vs collision R 6.4169 (native max 6.4169)`. Recessing the wing ends and lamp seats fixed it. The flange and grid offsets also cleared `[WARN|GRAZING_GAP] drum<->ring1: unintended micro-gap (min_dist=0.00100); seat flush with on()/align() or widen clearance` and the corresponding grid gaps.
- utl02 reported `verts beyond native+tol: 50 (worst by 0.0075)`. Narrowing the crest lamp and emitter optics cleared those vertices. Deeper inlays closed the small gaps in the cheek panels.
- dn_faphshtwr reported `worst view: covers 94.6% of native (>=95), adds 7.4% (<=5)`. I adjusted the fork sections, lowered shoulder plates and seated the spine locks. The final worst values are 96.3% and 4.4%.

Blender printed `DeprecationWarning: 'Material.use_nodes' is expected to be removed in Blender 6.0` from the checker’s material code. Colour sampling completed for all six. The workspace mounted `.git` read-only, so the commits are in [batch.bundle](batch.bundle), based on `92551a8`.

## Next

Review the six pairs in the game inspector, especially the short clearance at the station drone muzzle, the tower tips and the brightness of the teleport spike. Check the engine-driven blink against the housings. The comparison renders are static. In-game review, automatic LOD generation and match performance testing remain downstream pack steps.
