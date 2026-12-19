## Result

All 62 Blender checks passed across the eight GLBs. The lowest coverage in the eight-view tests was 96.4% on the heavy combat drone. The largest addition was 3.0% on Laser Blossom. The largest span change was +1.28% on the heavy drone’s X axis. All vertex radii are inside the stated collision radii.

| Model | Triangles | FAIL/WARN | Lint |
|---|---:|---:|---|
| dn_ptlasbls | 3,856 | 0/0 | 178 intersections only |
| heavyexp | 2,640 | 0/0 | 134 intersections only |
| proxexpl | 2,640 | 0/0 | 134 intersections only |
| acs03 | 2,384 | 0/0 | 135 intersections only |
| acs04 | 3,072 | 0/0 | 203 intersections only |
| dn_ptminemp | 1,496 | 0/0 | 77 intersections only |
| dn_ptminpak | 1,496 | 0/0 | 77 intersections only |
| dn_ptminprx | 1,496 | 0/0 | 77 intersections only |

Every strict scene export rebuilt byte-for-byte. [Verification results](verify.txt) include the hashes. The extra checks cover finite vertex attributes including UVs, positive signed volume per mesh primitive, duplicate triangles and connectivity through overlapping parts. Each stem has its own build, lint and checker transcripts and checker JSON.

## How it maps to the original

Sculta coordinates are (X, −Z, Y) for native (X, Y, Z). The exporter maps that back to the native frame. All parts have origin pivots and unwrapped UVs. The asymmetric rear cap, ventral masts, guns and D1 measurements confirm the frame. Native points, hulls, sidecars and reference files are unchanged. None of the eight models has attached light or engine records. The painted lights use static emission.

- [Laser Blossom](compare_dn_ptlasbls.png) retains all 37 hexagonal tubes in the original latitude rows. I read the orange streaks as energy in the bores and the large red patch as a rear reflector. The end rims stop at 1.990 from the centre along each tube axis. This brings the maximum vertex radius down from 2.0047 to 1.9955, inside R = 1.9980.
- [Heavy plasma generator](compare_heavyexp.png) and [plasma generator](compare_proxexpl.png) have identical native vertex and index data and byte-identical proxexplbmp PNGs. Both use the same offset core, asymmetric vertical lengths, round vertical sockets and broader transverse sockets. I interpreted the pale stripes as panel inserts and the dots as inspection lights. The two requested source names and GLBs reproduce the same build.
- [Heavy combat drone](compare_acs03.png) follows the violet shell, dark fork, offset hanging blade and two stacked lower decks. I interpreted the mottled dark areas as vented armour. The amber emitters sit within 0.0005 units of the two MDL mounts and within 0.0246 of the two additional CVH missile points. The allowed distance is 0.0669.
- [Tower drone](compare_acs04.png) keeps the octagonal dish, hexagonal head, oblique thin vanes, tapered guns and three-sided mast. The vanes have very dark native faces. I treated them as framed antenna panels. The painted roof cross, blue and yellow indicators and blue mast tip informed the hardware. Both gun crowns end at native Z = 8.034. Their recessed emitters lie within 0.0959 of the points against a limit of 0.2708.
- [Mine family](compare_dn_ptminemp.png) shares one source, dn_ptminemp.sculta. Its palette helper takes the mesh, colour and material role. All three acs41bmp files are byte-identical, so the same parameters apply to all three stems. The eight panels on each face carry the native trefoil, dark slot and red catch. I interpreted the amber and turquoise discs as opposite fuse lenses. The three GLBs are byte-identical.
- [All variants](compare_variants.png) shows the eight exports fitted individually to their frames. The paired sheets use the supplied native images and Blender studio renders of the GLBs. Lighting differs between columns. The checker measures colour from the assets themselves. The plain stem PNGs in renders are the Sculta previews.

## Problems

The raw MDL weapon vectors disagree with the visible barrels. The heavy drone’s wepmnt vectors point along −Z and the tower’s wepemt vectors point along +X. The checker uses +Z for MDL-only weapon points and also resolves both heavy drone CVH missile frames to +Z. I preserved the native barrel geometry facing +Z and the original point coordinates. All six forward clearance rays pass. The raw MDL vector directions remain a runtime review item.

The following diagnostics occurred during construction. All final checks pass.

| Diagnostic text | Resolution |
|---|---|
| `ERR: line 12: expected ')', got '['` | Replaced list indexing with named colour tuples passed directly to the mine palette helper. |
| `ERR: line 65: cannot redefine built-in 'section'` | Renamed the heavy drone pod helper to pod_section. |
| `verts beyond native+tol: 26 (worst by 0.0012)` | Lowered the mine fuse lens shoulders. |
| `verts beyond native+tol: 80 (worst by 0.0556)` | Reduced tower roof relief and moved the raised bead inward. |
| `span change X +3.57% Y -0.13% Z +0.24% (limit 3%)` and `verts beyond native+tol: 514 (worst by 0.1267)` | Recessed the heavy drone side grilles, rear hub, shutters and fork. |
| `paper-thin geometry (wall_proxy=0.0034 < 0.0050)` and `extreme aspect ratio (206.9:1 > 200.0:1)` | Deepened the tower deck into the bowl. |
| `extreme aspect ratio (46.7:1 > 45.0:1)` | Increased the section of the vane spars. |
| `unintended micro-gap (min_dist=0.00101); seat flush with on()/align() or widen clearance` | Extended both tower braces into the mast. |
| `unintended micro-gap (min_dist=0.00129); seat flush with on()/align() or widen clearance` | Seated the drone pivot cap deeper. |

The only final lint warning is `PART_INTERSECTION` with `parts volumetrically interpenetrate (add clearance or boolean-union)`. The lint files identify every pair. These are deliberate overlaps between separate solids such as plates and backing shells, bezels and lenses, sleeves and barrels, or braces and supports. E4 allows them. There are no floating shell, wall, aspect or gap warnings.

Blender printed `DeprecationWarning: 'Material.use_nodes' is expected to be removed in Blender 6.0` in the supplied checker. Blender 5.3.1 completed the material measurements. The background renderer also printed `pa_write() failed while trying to wake up the mainloop: Operation not permitted` after saving images. The images were checked separately.

The workspace Git directory was read-only. I used a writable Git directory under /tmp and packaged the commits in work/batch.bundle.

## Next

Review the two drones’ live firing direction and the visibility of the thin tower vanes in the game inspector. Runtime firing, automatic LOD generation and performance testing belong to integration and were not run here.

From the batch root, run `work/build.sh` to export and check all stems, `python3 work/verify.py` to verify rebuilds, and `work/compare.sh` to regenerate the comparison sheets.
