## Result

All 46 checks passed using the six Blender commands in BRIEF.md. The [batch sheet](compare_variants.png) shows all six pickups. Each model link opens a comparison from four directions.

| Model | Triangles | FAIL/WARN | Lint |
|---|---:|---:|---|
| [acs42](compare_acs42.png) | 1,968 | 0/0 | 137 PART_INTERSECTION only |
| [acs56](compare_acs56.png) | 1,852 | 0/0 | 126 PART_INTERSECTION only |
| [acs57](compare_acs57.png) | 1,876 | 0/0 | 123 PART_INTERSECTION only |
| [acs30](compare_acs30.png) | 1,964 | 0/0 | 207 PART_INTERSECTION only |
| [acs34](compare_acs34.png) | 1,988 | 0/0 | 182 PART_INTERSECTION only |
| [acs39](compare_acs39.png) | 1,980 | 0/0 | 200 PART_INTERSECTION only |

Minimum silhouette coverage was 95.4% across all models and views. Maximum added area was 4.4%. The largest span change was +2.92% on the SkyCap's X axis. Every strict Sculta scene export rebuilt byte for byte. The final checker output is in `check_STEM.txt` and `check_STEM.json`.

## How it maps to the original

The scripts describe cross-sections in thousandths of a native unit. Each part's finishing helper maps native (X,Y,Z) to Sculta (X,−Z,Y), scales by 0.001, unwraps the surface and sets a common origin. GLB export restores +Y up and +Z nose. Native collision, light data, weapon points and game scaling stay external and unchanged. Each stem has a distinct mesh. All tiers listed under that stem share it.

| Model | Interpretation of the native mesh and texture | Solid brightness, remodel / native |
|---|---|---|
| acs42 | Three hexagonal collars around one tapered barrel. The brown ribbing becomes copper windings, the blue slats become cooling vents and the orange details become inspection windows. | 0.132 / 0.133 |
| acs56 | Two square blocks step down in size along the short barrel. Each side has two cyan lenses below the sloping shoulder. The dark trapezoid on the ramp becomes an access cover. | 0.205 / 0.206 |
| acs57 | One long tapered square barrel, a broad copper winding and one large lens per cheek. The blue patch on the rear slope becomes an instrument behind tinted glass. | 0.195 / 0.196 |
| acs30 | The thin green wedge becomes a circuit board. The bronze cylinder retains its red band and small face decal. The texture's 0:05 readout is upright on both sides. A red, non-emissive `navlens` sits in the nose bezel, 0.0008 from Light_0, leaving the blink to the engine. | 0.320 / 0.320 |
| acs34 | The octagonal body retains the stepped foot, open handle, four raised blocks, lid trefoil and opposite red and amber stripes. The painted traces become terminal bars and the underside dots become emitter contacts. | 0.274 / 0.276 |
| acs39 | The long housing retains its two unequal green contacts and larger rear module. The red nose patch becomes a recessed emitter assembly. Raised caution stripes, red and green keys, level bars and a grille follow the texture. | 0.292 / 0.305 |

Each cannon has a dark metal bore opening at the sidecar's weapon point. The nearest lip distances are 0.0086, 0.0076 and 0.0143 respectively, with all three firing paths clear. The tiny cyan readouts on acs42 and acs56 use three strokes to suggest the painted digits. These and the shield circuit paths are simplified for the triangle budget.

## Problems

There are no outstanding checker errors or warnings. Sculta reports `parts volumetrically interpenetrate (add clearance or boolean-union)` for the separate pieces seated into each other. E4 allows these contacts. They come from attached panels, layered lenses, bands, cooling ribs and mounting hardware. A separate check of the exported triangles found no coplanar face overlaps between parts. No approximate booleans were used.

Selected exact diagnostics from development and the fixes follow.

- acs42 reported `outside: remodel 37.3% of verts (max 0.0077 units) vs native 38.2% (max 0.0000); verts beyond native+tol: 30 (worst by 0.0025)`. Recessing the rear instrument housing and cheek details fixed C2.
- acs56 reported `2384 triangles, class pickup (500-2000)` and acs57 reported `2256 triangles, class pickup (500-2000)`. Fewer rings, lens facets and barrel ribs kept the bores and silhouette within budget. Lowering the acs57 instrument mount also fixed `span change X +2.60% Y +3.02% Z -0.04% (limit 3%)`.
- acs30 reported `worst view: covers 97.7% of native (>=95), adds 9.0% (<=5); front 98/0, back 98/0, left 100/0, right 100/0, top 100/9, bottom 100/9, iso 98/0, iso_rear 98/0`. Returning the cell to eight flats and seating the display against the taper reduced added area to 1.6%.
- acs34 reported `span change X +0.14% Y +0.02% Z +3.40% (limit 3%)`. The gauge layers now sit closer to the drum. On acs39, `portFoot: extreme aspect ratio (79.1:1 > 45.0:1)` and the corresponding starboard finding were resolved by thickening and recessing the rails.
- Blender printed `DeprecationWarning: 'Material.use_nodes' is expected to be removed in Blender 6.0` from the supplied checker. Blender 5.3.1 completed G4 for every model. No checker edits were needed.

The native GLBs' custom normals made some faces almost black in Cycles. For the comparison sheets only, the native column uses the original textures and flat geometric normals under the same studio lights as the remodel. Each view is framed to fit. The checker used the original files throughout. The separate PNGs in `renders/` are Sculta's 1400-pixel iso previews.

The workspace Git directory was read-only. The commits were made against the supplied base in a temporary Git directory and packaged in `batch.bundle`, including the normally ignored GLBs.

## Next

Review the six pickups at the game's fixed treasure radius of 5 during random spin. Check the red blink on acs30 and the visibility of the cyan barrel strips in the game inspector. Runtime rendering, automatic LOD generation and match performance remain integration checks outside this scratch workspace.
