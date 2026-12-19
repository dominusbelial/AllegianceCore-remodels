## Result

All 15 models passed all 160 checks in the brief. The worst of the eight views per model covered at least 97.2% of the native silhouette. The largest addition was 4.2%. Every full-detail GLB rebuilt byte-for-byte under strict Sculta scene export.

[Compare all 15 palettes](compare_variants.png). Each model links to its GLB, each score to the Blender output, and each lint count to the named pairs of intersecting parts. The JSON beside each checker log contains the measurements. PI means the E4 allowance for separate parts that overlap.

| Model | Triangles | FAIL/WARN | Lint |
|---|---:|---:|---|
| [mis01](mis01.glb) | 1484 | [0/0](check_mis01.txt) | [99 PI only](lint_mis01.txt) |
| [mis02](mis02.glb) | 1484 | [0/0](check_mis02.txt) | [71 PI only](lint_mis02.txt) |
| [mis03](mis03.glb) | 1484 | [0/0](check_mis03.txt) | [99 PI only](lint_mis03.txt) |
| [mis05](mis05.glb) | 1476 | [0/0](check_mis05.txt) | [93 PI only](lint_mis05.txt) |
| [mis06](mis06.glb) | 1484 | [0/0](check_mis06.txt) | [99 PI only](lint_mis06.txt) |
| [mis07](mis07.glb) | 1476 | [0/0](check_mis07.txt) | [93 PI only](lint_mis07.txt) |
| [mis08](mis08.glb) | 1476 | [0/0](check_mis08.txt) | [93 PI only](lint_mis08.txt) |
| [mis09](mis09.glb) | 1476 | [0/0](check_mis09.txt) | [93 PI only](lint_mis09.txt) |
| [mis10](mis10.glb) | 1476 | [0/0](check_mis10.txt) | [93 PI only](lint_mis10.txt) |
| [mis11](mis11.glb) | 1476 | [0/0](check_mis11.txt) | [93 PI only](lint_mis11.txt) |
| [mis12](mis12.glb) | 1304 | [0/0](check_mis12.txt) | [94 PI only](lint_mis12.txt) |
| [mis13](mis13.glb) | 1268 | [0/0](check_mis13.txt) | [86 PI only](lint_mis13.txt) |
| [mis14](mis14.glb) | 1268 | [0/0](check_mis14.txt) | [86 PI only](lint_mis14.txt) |
| [mis15](mis15.glb) | 1476 | [0/0](check_mis15.txt) | [93 PI only](lint_mis15.txt) |
| [artifact](artifact.glb) | 1312 | [0/0](check_artifact.txt) | [108 PI only](lint_artifact.txt) |

## How it maps to the original

The scripts use native XYZ stations, with +Z at the nose and +Y up. Rotating each part 90° about X puts it at (x, −z, y) in Sculta. GLB export returns it to (x, y, z). Each part has a zero pivot and unwrapped UVs. B2, C2–C4 and the engine checks use each model’s own reference and sidecar. The native hulls, lights and effect points remain unchanged.

- [mis01](compare_mis01.png) and [mis05](compare_mis05.png) keep the six case flats, four swept tail blades and four small forward canards. Their shared dimensions come from the native stations. The painted fin borders became raised inset panels, and I interpreted the small nose point as a smoked seeker behind a retaining ring. The EMP family has a second row of check panels. The Dumbfire family has two fin plates and additional bands.
- The long texture strip runs from the tail to the nose. I used its paint colours and represented painted highlights with material roughness. Shared geometry requires common band stations, so minor stripes are grouped or painted in the surrounding case colour. The EMP, Killer Swarm and Seeker use teal/red, violet checks and gold/black. The other seven schemes are charcoal/red with yellow checks, green/yellow, silver/black, teal/gold, white/red checks, blue with gold tabs and pale red with repeated red bands. No lettering or emblems were added.
- [mis02](compare_mis02.png) retains the octagonal belly, flattened front, narrow stem and four flared blades. I interpreted the dark centre of the blue nose as a small window. Three rows of light and dark squares follow the changing radius across the belly. The olive shoulder and tail come from the green portions of the native texture.
- [mis12](compare_mis12.png) and [mis13](compare_mis13.png) use the full-detail reference, including the slightly unequal wing tips, low tailplanes and single upright fin. I treated the dark end of the dorsal wedge as an intake with a grille. The red cruise model has twin dorsal checks, a yellow collar and a white cap. Orange mis13 has a white band and pale nose. Silver mis14 has a bronze nose, blue collar and diagonal warning panel.
- [artifact](compare_artifact.png) has 28 tips in seven rings. The four shard profiles come from the positions of the tips and adjoining valleys. I interpreted the violet and white flecks as reflective glass with clipped ridges, colour gradients and a dark core. It has no engine or static glow.
- All 14 powered models have one open metal bell and a white, non-emissive exhaust liner and back plate. The orange engine paint on the references is left to runtime effects. The original thrust, trail and rocket axes remain clear behind the models.

## Problems

There are no final checker warnings or failures. The only lint finding is `[WARN|PART_INTERSECTION]` with the message `parts volumetrically interpenetrate (add clearance or boolean-union)`. These contacts seat case sections, collars, plates, fins, roots, grilles and liners, or join adjacent crystal bases to the core. Every named part belongs to the connected assembly. No approximate boolean was used.

- **mis12 thrust plane.** The native point (0, 0.045463998, −1.6698558) is outside R = 1.6635565. Aligning the lip to that plane would violate C3. I kept the axis and moved the lip forward 0.0104558 units to Z = −1.6594. The maximum vertex radius is 1.6633. D3d reports an open exit and D3b measures 0.0539 to the mask against 0.1331 allowed. The other bells meet their thrust planes.
- **Slender bodies.** The first pass reported `1688 triangles, class missile (300-1500)` and `worst view: covers 97.7% of native (>=95), adds 25.0% (<=5); front 100/25, back 100/25, left 99/11, right 99/11, top 99/1, bottom 99/1, iso 98/0, iso_rear 98/0`. Six-sided sleeves and crowned flats reduced the frontal area. Splitting radial groups into named parts resolved `4 disconnected shells in one part (overlap/union or split into named parts)`. Shortening the hinge fairings resolved `extreme aspect ratio (47.3:1 > 45.0:1)`.
- **Resonator.** The prototype reported `1600 triangles, class missile (300-1500)` and `outside: remodel 22.3% of verts (max 0.0413 units) vs native 24.7% (max 0.0000); verts beyond native+tol: 11 (worst by 0.0005)`. I simplified the bell and shoulder seam and narrowed the nose window.
- **Winged models.** The first mis13 result was `worst view: covers 98.0% of native (>=95), adds 11.2% (<=5); front 100/11, back 100/11, left 100/1, right 100/1, top 99/0, bottom 99/0, iso 98/1, iso_rear 98/1`. I tapered the rails, rudder and tailplanes to reduce the front projection.
- **Tooling.** `ERR: line 11: cannot redefine built-in 'shell'` was resolved by naming the helper `casing`. Blender sometimes printed `pa_write() failed while trying to wake up the mainloop: Operation not permitted` after saving the studio renders. The background script exits after synchronous writes and log flushing. The sheets use the supplied native views except for the cropped mis01 and mis05 top views, which were rendered afresh from the native GLBs. Views are fitted for comparison. Use the checker for scale and silhouette measurements.
- **Delivery.** The original Git metadata is read-only. [batch.bundle](batch.bundle) contains the commits based on `cb602e6`. A concurrent batch also wrote a report and bundle here. Its separate snapshot under `verified/` is untouched. This report and bundle correspond to the files under `work/`.

## Next

From the batch root, run `python3 work/build.py` for strict builds, byte comparisons, lint and the exact checker commands in BRIEF.md. Optional stem arguments limit the run. The script selects the matching palette helper in a temporary copy. Run `python3 work/verify.py` to check family buffer identity, finite attributes, radius, role names, neutral masks and connected parts.

To regenerate the sheets, run `/snap/blender/current/blender -b -noaudio --factory-startup -P work/studio.py -- /tmp/missiles-a-views` followed by `python3 work/sheets.py /tmp/missiles-a-views`.

Review the mis12 plume and the smallest Quickfire paint scheme at game scale. Automatic LOD generation, live effects and the 200v200 performance test belong to the downstream pack and game review. This batch covers the full-detail scene exports.
