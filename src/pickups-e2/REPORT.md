## Result

All 87 checks passed across 12 models using the Blender commands in BRIEF.md. The worst silhouette coverage was 96.7% on the prize. The largest addition was 3.4% on the ammo carrier. No axis changed in span by more than 1.04%.

| Model | Triangles | FAIL/WARN | Lint |
|---|---:|---:|---|
| [acs29](compare_acs29.png) | 1,464 | 0/0 | 115 intersections |
| [acs36](compare_acs36.png) | 1,972 | 0/0 | 87 intersections |
| [acs38](compare_acs38.png) | 1,748 | 0/0 | 69 intersections |
| [solarinv](compare_solarinv.png) | 1,612 | 0/0 | 177 intersections |
| [acs48](compare_acs48.png) | 1,948 | 0/0 | 83 intersections |
| [dn_ptaftcrs](compare_dn_ptaftcrs.png) | 1,948 | 0/0 | 83 intersections |
| dn_ptafthpr | 1,948 | 0/0 | 83 intersections |
| dn_ptafthvy | 1,948 | 0/0 | 83 intersections |
| dn_ptaftion | 1,948 | 0/0 | 83 intersections |
| dn_ptaftlgt | 1,948 | 0/0 | 83 intersections |
| dn_ptaftrev | 1,948 | 0/0 | 83 intersections |
| [acs14](compare_acs14.png) | 1,476 | 0/0 | 79 intersections |

Sculta 0.4.7 rebuilt all 12 GLBs byte for byte with `--strict --scene`. Each `check_STEM.txt` contains the full checker output and each `check_STEM.json` contains its measured results. The 1400 px Sculta previews are in [renders](renders/). The comparison sheets pair supplied texture views with Cycles renders, each fitted to its frame. Lighting differs, so use G4 for measured colour and C4 for measured coverage.

## How it maps to the original

The scripts draw in native XYZ, then rotate +90° around X to give Sculta (X, −Z, Y). Export restores native +Z forward and +Y up. The three small models use thousandths of a native unit. Every part has a zero pivot and UV unwrap. The checks used the original sidecars. No native collision, light or point data changed.

- **Ammo** keeps the trapezoidal spine and two tapered magazines. The pale horizontal divisions, dark vents, green indicators and turquoise readouts follow the texture. The two end squares are red `navlens` fixtures within 0.0008 of each blink record.
- **Fuel** keeps the larger center tank, offset outer tanks and four-way header. The cyan, green and dark zones approximate the texture gradient. Silver bands and studs interpret the seams and bright specks. The red centers in the end fittings are static.
- **Cloak** has a plain outer globe over a violet textured mesh. I treated the outer layer as silver shield segments, with violet visible at their joints and through the forward optic. The opposite end retains the three blue needles.
- **Solar Inverter** uses the supplied 12-triangle GLB and sidecar as the reference, despite the older UI classification in section P. The texture supplies the six-by-four blue cell array and brown backing. I inferred the retaining rails, fasteners and rear service panels.
- **[Afterburner and boosters](compare_variants.png)** retain the transverse drum, pointed end caps, flared hexagonal opening and unequal contacts. I interpreted the dark center of the flare as an idle bell. There is no thrust record, so the lining is dark metal and the tiny red and green lamps sit outside it. All seven supplied acs48bmp PNGs are byte-identical. The parameterized `drive(m,paint)` uses the same palette for all six dn_ptaft exports from `dn_ptaftcrs.sculta`. The standard acs48 source uses the same design. All seven GLBs have the same SHA-256.
- **Prize** uses one design for all rewards. The six dark circles became countersunk sockets, the two ribbed strips became lid grilles and the rear inset became a handle. Amber locators carry no prize code. The internal `wepemt` stays at the origin. A sleeve opens there toward −Z and a through-bore also clears the checker's +Z fallback for this MDL-only point. D1 measured 0.0573 against a 0.0717 limit.

## Problems

**Solar radius exception.** The native plate extends beyond the stated radius. Even a full disk of radius 3.7812 covers at most 84.1% of the native rectangle in front view, short of C4's 95%. I followed the brief's checker, which uses the larger of the native vertex radius and collision radius. The remodel stays within the native hull and adds 0.0% silhouette. Its C3 result is `max vertex radius 5.1911 vs collision R 3.7812 (native max 5.3041)`. It exceeds the literal radius in the prose.

**Lint.** Every final finding is `[WARN|PART_INTERSECTION]` between separate parts, allowed by E4. Plates, lenses, bands, sockets and fasteners overlap their supports for attachment. I checked cross-part triangles for coplanar area overlap and found none. All UVs were finite and all parts had positive signed volume. No checker WARN remains.

**Resolved build and fit errors.** I renamed a helper that collided with a built-in, closed the revolution profiles explicitly, widened the spacing between the prize bore and socket row, lowered the roof ribs and ammo panels, and combined each prize socket and rim into a single turned part. Thicker backing, segmented conductors and seated studs cleared the thin-wall, aspect and gap findings. These were the blocking diagnostics during iteration.

```text
ERR: line 15: cannot redefine built-in 'shell'
WARN: line 41: The open revolve profile never reaches r=0, so both ends were joined to the axis. For a hollow ring, end the profile on its first point (1.236, -1.49).
ERR: line 26: invariant violation on 'face': self-intersecting surface on result (faces of one shell pass through each other) near (-0.127, -1.677, 0.120); reduce bevel/shell/solidify thickness or widen overlap/clearance (auto-rolled back)
REMODEL-CHECK  FAIL C2 convex hulls          outside: remodel 22.0% of verts (max 0.0018 units) vs native 30.4% (max 0.0000); verts beyond native+tol: 192 (worst by 0.0002)
REMODEL-CHECK  FAIL C2 convex hulls          outside: remodel 10.1% of verts (max 0.0400 units) vs native 33.3% (max 0.0000); verts beyond native+tol: 30 (worst by 0.0041)
REMODEL-CHECK  FAIL F1 budget                1796 triangles, class prize (500-1500)
```

Blender 5.3.1 printed `DeprecationWarning: 'Material.use_nodes' is expected to be removed in Blender 6.0` from the checker. G4 still measured all 12 models. A separate Cycles render process printed `pa_write() failed while trying to wake up the mainloop: Operation not permitted` on shutdown after saving the PNGs. The images opened successfully and were reviewed. Checker runs completed separately.

## Next

Run [verify.sh](verify.sh) to rebuild in a temporary directory, compare the GLB bytes, lint and repeat the checker against the saved results. The read-only workspace Git metadata required the commit bundle [batch.bundle](batch.bundle), based on `91e0baa`. The next integration review is a radius-five spin in the game inspector, especially the cloak seams, blinking ammo fixtures and prize visibility. In-game review and automatic LOD generation belong to the downstream pack pipeline and were not run here.
