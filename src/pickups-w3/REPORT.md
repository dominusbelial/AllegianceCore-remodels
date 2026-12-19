## Result

| Model | Triangles | FAIL/WARN | Lint |
|---|---:|---:|---|
| [wep16](compare_wep16.png) | 1,880 | 0/0 | 91 intersections only |
| [wep17](compare_wep17.png) | 1,916 | 0/0 | 118 intersections only |
| [wep18](compare_wep18.png) | 1,988 | 0/0 | 101 intersections only |
| [wep19](compare_wep19.png) | 1,984 | 0/0 | 111 intersections only |
| [wep91](compare_wep91.png) | 1,964 | 0/0 | 154 intersections only |
| [wep92](compare_wep92.png) | 1,658 | 0/0 | 72 intersections only |

All 52 checks passed using the six Blender commands in the brief. Every GLB rebuilt byte-for-byte with Sculta 0.4.7 and `eval --strict --scene`. See [the lineup](compare_variants.png), the 1,400 px Sculta views in `renders/`, and each model's `check_wep*.txt` and `.json`. The comparison sheets use the same camera, lighting and scale within each native/remodel pair. The lineup fits each model to its own tile.

## How it maps to the original

Each script draws in raw native axes. The last transform maps (X,Y,Z) to Sculta (X,−Z,Y), so GLB export restores +Z nose, +Y up and the original X sign. The first four scripts use 1,000 drawing units per native unit. The others use native dimensions directly. Every part inherits an origin pivot and unwrapped UVs. Native collision, mounting data and runtime scale are unchanged. No model has thrust or navigation light records.

| Model | Lowest coverage | Most added | G4 brightness, native → new | Texture interpretation and mechanical layout |
|---|---:|---:|---|---|
| wep16 | 95.7% | 2.9% | 0.247 → 0.195 | Six liners end at Z 0.59834 inside extended sleeves. The red fan reads as segmented heat vents, with amber windows, a yellow indicator and a red rear switch on the olive receiver. |
| wep17 | 98.5% | 4.1% | 0.225 → 0.187 | Four braces converge on the uneven blue cross. A hollow guide projects from the emitter at Z 0.373. Gold lines become ribs and the orange grid becomes contacts on a clipped rear plug. |
| wep18 | 97.9% | 3.1% | 0.381 → 0.311 | The emitter sits at the origin inside the case. Its liner feeds an open channel through a diamond flare between blue electrodes. Silver bars become cooling fins, with a blue top window and green rear indicators. |
| wep19 | 96.6% | 1.6% | 0.192 → 0.183 | Two recessed metal bores reach Z 0.6668. The staggered dark jacket spots are shallow inserts. Cyan slots, green switches and amber lamps follow the atlas. |
| wep91 | 95.7% | 3.8% | 0.348 → 0.289 | The transverse drum carries amber optics, with green vents, violet cover and a lower recoil buffer beneath the bored brake. No weapon point is supplied. |
| wep92 | 98.2% | 0.7% | 0.368 → 0.379 | The long pentagonal tube has a real bore. The shorter member reads as a recoil rod. Dished axle cups, angled vents and yellow indicators follow the blue-steel texture. No weapon point is supplied. |

## Problems

- The raw `wep19` forward vectors disagree. The checker reports `clear along fire direction (0.0, 0.0, 1.0) for 0.034: yes` for both. Both barrels follow the visible twin tips. Each bore also extends inward beyond the clearance distance. No point was changed.
- Early fit errors included `verts beyond native+tol: 314 (worst by 0.0075)` on wep17 and `span change X -0.75% Y +3.08% Z +0.17% (limit 3%)` on wep18. I shortened the ribs, inset the rear connector and lowered the blue window. Smaller bevels and fewer repeated fittings resolved budget overruns, including `2628 triangles, class pickup (500-2000)` on wep91.
- Final lint contains only `[WARN|PART_INTERSECTION]` with `parts volumetrically interpenetrate (add clearance or boolean-union)`. Collars seat over barrels, braces enter sockets and panels overlap their supports. E4 allows those contacts. Separating the Mini-Gun collar, Nanite electrode roots and Galv spine eliminated coincident faces found in a separate triangle scan.
- Blender prints `DeprecationWarning: 'Material.use_nodes' is expected to be removed in Blender 6.0` in the checker logs. Blender 5.3.1 completed G4 for all six. For comparison renders only, I reversed the native triangle winding in memory to agree with the supplied normals. The original reference files remain unchanged. Blender also printed `pa_write() failed while trying to wake up the mainloop: Operation not permitted` after saving the comparison views. I checked the saved images.
- The workspace Git metadata is read-only. A shared temporary helper sent three W3 commits to the W4 scratch history. I reversed just those file additions there and committed the models in W3. The W3 bundle contains only this batch's changes relative to `37d972a`.

## Next

Review the six pickups spinning at radius 5 in the game inspector, especially the recessed emitters and the static light intensity. The in-game review, automatic LOD generation and performance tests belong to pack integration and were not run in this scratch workspace.
