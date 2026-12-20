# Remodel pack rules (DRAFT, updated 2026-12-18)

Status: draft under discussion with Domingo. Open items are marked **OPEN**.
Measured basis: `fit.py` / `ell.py` (cvh + ellipsoid fit) on fig30, fig22, wc_icbmb, ss01.

## A. Where the art lives

- **A1 Separate repo.** All remodel art (Sculta sources, briefs, checks, comparison sheets, built output) lives in
  its own repo. Nothing goes into AllegianceCore, AllegianceCore-hd or the Artwork folder.
- **A2 Behind a feature flag.** The client loads it only when the flag is on and a pack path is set, the same way as
  the HD pack. Native art stays the default. Server, bots and collision never read it.
- **A0 Drop-in replacement. Decided 2026-12-19 (Domingo: "everything has to fit and replace the existing mesh").**
  Every remodel replaces one native file of the same name, for every kind (ships, stations, missiles, probes,
  pickups, asteroids): same stem, same frame and scale, same points, native collision. The game picks it up by
  name with no other change; the in-game size still comes from the core radius, so a remodel that fits the native
  box (B2, C2-C4) is drawn exactly as big as the original everywhere that model is used.
  **Texture stems (found 2026-12-19):** a baked remodel gets a new UV layout, so it must NOT overwrite a native
  texture that other, not-remodelled models also use (stations use the asteroid textures bgrnd03/51/52/53/55; acs02,
  acs41, utl01, utl02, mis05/06 are shared too). The converter checks every texture stem against the Artwork corpus
  and gives a shared one a remodel-own stem `<model>rx`; the shared original stays native.
- **A3 Collision stays native.** Every `.cvh` comes from the original art, unchanged. A remodel changes visuals only.
- **A4 Licence. Decided 2026-12-18: MIT.** The source art is MIT ("Copyright (c) 2017 FreeAllegiance",
  Artwork/LICENSE). The repo is MIT, and its NOTICE keeps the FreeAllegiance Artwork notice next to our own copyright.
  No Meshy or other non-MIT content in the pack. Sculta (GPL) is a tool only, never vendored. Caveat noted:
  AI-made output may have thin copyright protection; that doesn't block the MIT label.

## B. Frame and scale

- **B1 Native frame.** Raw `.mdl` space: +Z nose, +Y up, same X sign as native, CW-front winding in the `.mdl`.
  Game space = mdl rotated 180° about Y (render flip, thinggeo.cpp:1501-1503). `.cvh` hull vertices and frame
  positions are x-negated on load, frame forwards y/z-negated (HitTest.cpp:796-800); net effect: raw cvh hull
  = mdl with Z negated (measured). Every check applies these exact transforms.
- **B2 Size.** Bounding box within 3 % of native on every axis.
  **Amended 2026-12-19 (found by astra on fig11):** native data can place a required point outside the native mesh
  (fig11's missile mount sits 0.19 below it; D1/L2 then force geometry there). The UPPER limit per axis also covers
  the span of weapon mounts and attached light records (minus their 2 % R tolerance) + 0.5 %; the lower limit stays
  native - 3 %. Only models with such points get a wider limit.

## C. Collision fit (measured against the real native collision)

- **C1 Shield ellipsoid (ships).** With shields up, ships collide as the `ellipseEquation` ellipsoid and hits draw the
  shield flare on it (shieldIGC.h:143, shieldIGC.cpp:171). The model stays inside it wherever native does:
  max normalized extent ≤ native + 0.02, and no vertex outside where the native mesh is inside.
- **C2 Convex hulls (ships shields down, all stations).** A vertex may be outside the union of the `.cvh` hulls only
  where native is too: allowed overhang = native overhang at that spot + 1 % of the collision radius R.
- **C3 Radius.** Every vertex inside the collision radius R (broad phase, radar).
- **C4 Silhouette.** From 8 views, the remodel covers ≥ 95 % of the native silhouette and adds ≤ 5 %
  (no visible parts where nothing collides, no invisible collision where something used to be).

## D. Mounts, effect points and engines

Principle: **everything is per model, from its own data.** Models differ a lot (0–8 thrust points, 0–82 lights,
0–2 trail points, any colour set); no template layout.

- **D1 Weapons.** A visible gun or launcher ends at each weapon mount / `wepemt` point (muzzle within 2 % of R),
  pointing along the mount's forward vector.
  **Amended 2026-12-19 (wc_icint, wc_icadv, wc_icfig):** some native weapon mounts float off the native mesh and
  outside its collision hulls, so "muzzle within 2 % R" and C2 conflicted. The muzzle limit is now
  max(2 % R, native mesh distance to the mount + 0.5 % R): no worse than native, like floating lights (L2).
- **D2 Turrets.** Turret housing with its gun pivot on the mount (within 1 % of R).
- **D3 Engines.**
  - **D3a Native FX stay.** Glow sprite (`thrust` points), afterburner fire/smoke (`smoke`/`rocket` points) and the
    trail are drawn by the engine exactly as native.
  - **D3b Throttle-driven nozzle.** Each nozzle interior uses the `exhaust` material (neutral white, never coloured). Flag-gated: its emission scales
    with the ship's existing glow value (P365 port of `UpdateGlow`) using native's brightness curve 1−(1−v)³.
    Near-dark at idle, full at full throttle, max on afterburner.
  - **D3c Colour. Decided 2026-12-18.** The native engine glow sprite keeps its native colour (dark → red →
    yellow-white with throttle, `UpdateGlow`, thinggeo.cpp:440-460). The modelled nozzle glows in that same colour:
    the model carries no engine hue, only a neutral white `exhaust` mask (greyscale emission). At runtime
    (flag-gated) the shader computes exhaust emission = mask × the ship's current glow RGB × glow brightness, from
    the same per-ship value the port already computes for the sprite (P365, `NativeScene.GlowView` →
    `EngineGlowView.Rgb`). Nozzle and sprite can never drift apart. Per-case colour: optional per-ship (or
    per-faction) `exhaustTint` in the pack manifest next to `materialTuning`; default = native colour.
    Existing remodels: the converter reclassifies `glow` triangles within the nozzle radius of a `thrust` point as
    `exhaust`; all other glow stays static.
  - **D3d Fit.** Every `thrust` point at a nozzle's exit plane, open to the rear; nozzle mouth roughly the size of
    the native glow sprite (`GlowSizeFactor` × radius). One nozzle per thrust point (fig22 has four).
  - **D3e Throttle sweep check** per ship in the inspector: 0 / 50 / 100 % / afterburner, with screenshots.
  - **D3f** No static emissive engine glow in the mesh.
- **D4 Cockpit.** Canopy at the cockpit mount.
- **D5 Docking and launch (stations, carriers).** Native: undock places the ship at the next `launch<N>` point
  (× station scale), pushes it out along that point's direction by its radius + exit speed × 0.5 (0.85 if two
  launches within 0.1 s) and launches it along it (stationIGC.cpp:344-366; port Server.Docking.cs:1475-1508). No
  launch points = spawn just outside the station radius. Docking: autopilot approaches point A of the nearest
  `garage<N>A–E` slot (`capgarage` on carriers) along its direction (common.cpp:1533-1545, `DoApproach`); docking
  registers when the ship crosses the bay planes (shipIGC.cpp:4386-4415).
  - **D5a** A visible launch door or tube mouth at each launch point, facing its launch direction.
  - **D5b** Clear launch corridor: no geometry from the launch point out to (largest ship radius + exit speed ×
    0.85) along the direction, and no new geometry hiding a floating runway light. Corridor from the red row (L7).
    **Resolved 2026-12-18 from code:** native flips every frame on load (`_Utility/HitTest.cpp:796-800`:
    position.x = −x; forward.y = −y, forward.z = −z; port `HullLandingBay.Transform`). In model space the launch
    direction then points OUT of the red tube (faohbstac launch1 → mdl (10,0,−4), direction +X, at the mouth of
    the red row x 5→9). Ships appear at the tube mouth and fly outward. No live test needed.
  - **D5c** Stations without launch points need no doors.
  - **D5d** Bays open: no geometry inside the box spanned by each slot's A–E points (shrunk 0.5).
  - **D5e Approach corridor. Resolved 2026-12-18 from code** (`Igc/common.cpp:1157-1320`, `Waypoint::DoApproach`).
    The autopilot picks the bay whose approach line is closest, flies to the **goal point** on that line where it
    meets the sphere of radius R_app = ship radius + station radius + 10 around the station centre, lines up
    (within √36 = 6 units of the line by rest position, √40 ≈ 6.3 by current offset), pivots to face point A
    (`cosMin` 0.999², turn rate < 0.01, 0.10 in Experimental), then charges straight in along the line to A with
    station avoidance off (`ppmodelSkip = target`). Corridor = cylinder along the line from A out to the goal
    point (where |A + dir·t| = R_app), radius = largest docking ship's radius + 6.3. All in game units; divide by
    the station scale (radius / cvh radius) for model units. The checker computes it per bay with the largest
    hull that can dock there, and reports any triangle inside. Collision stays native, so a violation is visual
    (ships clipping through new hull), not physical.
    **Measured on the Garrison** (largest docking ship radius assumed 25 game units): corridor 59.5 model units
    long, radius 6.8. That is wider than the native bay mouth (about 6 units tall), so native itself blocks 17 of
    97 sample rays; astra's remodel blocks 24. Rule is therefore **no worse than native**: blocked rays ≤ native's
    count (same sampling), with no new blocker closer to A than native's.
  - **D5f** A visible bay mouth at point A facing the approach; bay interior detail free if D5d holds.
  - **D5g** Approach lights like runway lights: attached ones get fixtures, floating ones stay floating and unhidden.
  - **D5h** Viewer check: autopilot dock and undock on the remodel (first test: `faohbstac` + Garrison remodel).
- **D6 Trail.** Native single trail kept (one per ship, first point named exactly `trail`, half-width = radius ×
  0.25, team colour × 0.5, only while moving: thinggeo.cpp:921-950, 1179). The remodel keeps the `trail` point
  behind the exhaust cluster with nothing solid in front of it. **Decided 2026-12-18:** per-engine trails only as a
  later flag-gated option (same total width as native, merge into the single trail at distance, team colour,
  default off, judged by eye and 200v200 frame time). No "thicker trail per engine".
  **Updated 2026-12-19 (after flying the fig13 Scout):** brought forward as port task P1154: the port's trail anchor
  moves from the ship centre to the native `trail` point (parity fix), and `visuals.trail.perEngine` (default off,
  turned on by the pack) draws one ribbon per `thrust` point for ships with 2–4 of them (half-width
  min(0.25R/n, 0.45 × nearest lateral spacing)); 0–1 or >4 keep the native single trail. Checker addition (D6b):
  every nozzle with an `exhaust` mask has a matching `thrust` point (fig13 passes).
- **D7 All native effect points fixed.** Every sidecar point (`thrust`, `smoke`, `rocket`, `trail`, `wepemt`,
  `garage`, `launch`, `turwepemt`, …) stays where it is; geometry is built around it.
- **D8 Checker covers every point**, with its distance to the matching feature.
- **D9 FX check in the viewer:** afterburner, damage smoke/fire and trail on the new hull (damage FX start at
  hit position × 0.33, thinggeo.cpp:1358-1378, so they follow native size and silhouette, not the mesh).

## L. Lighting

Survey of all 260 models: 23 ships and 11 stations have no lights; up to 82 per model; colour sets vary (red+green+
white, red+green, red only, blue only, green+white, …); all 3 457 records share one blink timing (period 1.25,
phase 0, ramp-up 0.1, hold 0, ramp-down 0.05); red is on the port side only ~72 % of the time on ships.

- **L1 Native nav lights stay native:** position, colour and blink timing unchanged; the engine draws the blink.
- **L2 Fixtures by kind.** The checker classifies every light record by its distance to the *native* mesh:
  **attached** (≤ 5 % R): a small housing + lens (`navlens`) on the surface, facing out, not buried or occluded;
  **floating** (runway/approach lights, e.g. `rainop` green pairs to ~2×R, `faohbstac` red rows to the launch
  exits; 23 models have some): stay floating, no geometry built out to them, none hiding them;
  **broken data** (`dgsup`, `ss105`: all 41 lights at the origin): kept native, flagged in the report, ignored by
  the remodel. 0 records = no blinking fixtures.
- **L3 Lens colour = that record's colour** (incl. blue/white). No convention enforced, nothing "corrected".
  The checker verifies each lens against its own record.
- **L4 Lens synced to the blink** (flag-gated): lens emission follows the record's blink curve and colour; off
  between blinks. Never static `glow` at a nav-light position.
- **L5 OPEN: extra lights** where native has none: dark lens, static, or pack-added blink records (visual only).
- **L6 Painted lights** (windows, rim dots, landing lights, emblem glow) become static `glow` geometry where that
  model's own texture shows them.
- **L7 Colour = role. Decided 2026-12-18.** "Land on green, come out of red." Survey of all stations (lights within
  25 % R of a frame, cvh→mdl Z flip applied): launch points 321 red / 23 green / 19 white / 6 blue (87 % red);
  bay entrances 624 green / 17 red / 16 white / 1 blue (95 % green). The checker uses colour + proximity to tag
  approach (green) and runway (red) lights; the remodel keeps every colour as native. Corridor line = the light
  row; corridor runs from the door outward. Stations without lights at a frame: door + frame direction define it.

## E. Mesh hygiene

- **E1** At most 65 535 vertices per mesh chunk (16-bit indices); the importer splits into chunks.
- **E2** No degenerate or zero-area triangles, no NaN/inf, outward normals, finite UVs.
- **E3** No coincident overlapping faces (z-fighting at game distance). Overlapping separate parts are fine
  (lint `PART_INTERSECTION`).
- **E4** Sculta lint clean except `PART_INTERSECTION`; strict eval; no `FLOATING_SHELL` on attached parts.

## F. Budget and LOD

- **F1 Triangle budget per class. Decided 2026-12-18** (adjustable later). Native is ~500-700 triangles for
  almost every model (median: S 512, M 520, L 570, XL 553, stations 697). Full-detail model:
  fighters/interceptors/scouts (length < 20) 20–40K; bombers/gunships/miners (20–40) 30–60K; corvettes/
  constructors (40–100) 50–90K; cruisers/carriers (100+) 80–150K; stations 100–200K; props (missiles, mines,
  probes) 1–5K. Reference: Garrison remodel 114,626 (glow 43K, metal 35K, trim 17K, hull 16K, glass 3K), ~8 ms
  per frame alone in the viewer.
- **F2 LOD chain (mandatory).** Generated automatically: LOD1 ~25 %, LOD2 ~6 %, lowest ≈ native size
  (500–1 000), switching at native `lodPixelRadii`. Budget changes later only regenerate LODs / re-decimate.
- **F3 Performance gate: 200v200. Decided 2026-12-18.** "If it turns into a slideshow it's no good."
  - **Test:** standard 200v200 (2 full matches, unattended); a client in the thick of it, pack on vs off, same map,
    seed and camera route if possible. Measured with the client's `[frameprof]` 5 s windows: median, p95, worst
    window.
  - **Machines:** UM690 (iGPU, the low end that matters) and the workstation.
  - **Pass:** worst-window p95 < 33 ms (30 fps) on the UM690 and < 16.7 ms (60 fps) on the workstation, and pack-on
    ≤ 10 % worse than pack-off on median and p95.
  - **On fail, fix in order:** LOD switch distances → draw calls (merge chunks) → budgets.
  - **Civ setup:** pilot = the pilot civ mirrored (all 400 ships remodelled, worst case for triangles). From the
    second civ on: a mixed run between remodelled civs (more distinct models/textures at once, less reuse), and
    each later civ against the heaviest existing one. Model variety is not the gate's job: every model is
    reviewed in the inspector (I3) and seen in action in the showcase (covers more hull types than bot matches).
  - **When:** after the pilot, after each civ, and before any default-on.
- **F4 Draw calls.** ≤ 6 chunks per full-detail model (role chunks + 65K-vertex splits); lower LODs one chunk.

## G. Materials and textures

- **G1 Fixed material set.** `hull`, `trim`, `metal`, `glass`, `glow` (static only: lights painted in the texture,
  windows, decoration; never engines or nav lights), `exhaust` (D3b), `navlens` (L2); named exactly; colours from
  the original texture's palette.
- **G2 UVs on every part.**
- **G4 Colour level. Added 2026-12-19** (Domingo OK'd a colour rule after the Scout and missiles read brighter than
  native). The checker compares area-weighted brightness and saturation of the solid surface (glass, glow,
  exhaust, navlens, cockpit excluded) with the native texture sampled the same way: brightness within
  native × 0.7 − 0.03 … native × 1.2 + 0.03, saturation ≤ native + 0.12. Calibration: fig13 0.43 vs 0.45 and mis12
  0.31 vs 0.28 pass (they *look* brighter because big areas are one flat colour while native is broken up by
  texture grime); mis400 0.38 vs 0.18, ss01 0.27 vs 0.15 and the mis05 family 0.31 vs ≤ 0.30 fail. Guidance in the
  briefs: take colours from the native texture's actual pixels (not the idea of the colour), break large areas into
  plates with slightly varied shades and darker seams; wear and grime come with the pbr/baked tiers (G3).
- **G3 Delivery format: staged. Decided 2026-12-18.** Per-model `tier` in the pack manifest, flag unchanged:
  1. **palette**: colour atlas only (works today, fallback).
  2. **pbr** (pilot default): base colour palette + constant metallic/roughness per material + emission masks
     (static `glow`, separate `exhaust` and `navlens`), flat normal map. Generated automatically by the converter
     in seconds per model (BC encoder + manifest steps from the gist-fighter test). Static PBR works today via the
     HD-pack path; dynamic exhaust/navlens emission needs the flag-gated port P-task.
  **Update 2026-12-19 (PBR test, Domingo: "looks awesome" in a skirmish):** the gain is in material types + the
  port's lighting, not more geometry. Working pipeline: per-role contrast table (paint mostly dielectric: hull
  0.15/0.55, trim 0.25/0.50; bare metal 1.0/0.22; glass 0/0.05; glow emissive) + baked AO multiplied into the
  colour (Blender bake ~6 s/model, 1024² maps, smart-UV layout), packed as a schema-3 HD pack. Asteroids: matte
  roughness by resource + grain normal from luminance. Scripts: scratchpad pbr/bake_maps.py, build_pbr_pack.py
  (to become the durable converter).
  3. **baked** (later, per model): non-overlapping UV atlas, AO, edge wear, decals; minutes of bake per model.

## H. Style and fidelity

- **H1 Same ship.** Same silhouette, proportions, part layout and asymmetry as native; added detail only.
- **H2 Faction style sheet.** One per faction (palette, plating, markings, greeble vocabulary), pasted into every
  brief of that faction.
- **H3 Guesses documented.** Where the low-poly original is ambiguous, follow its texture and say so in the report.
- **H4 Markings. Decided 2026-12-18: plates for now.** Only markings the native texture shows (teeth, skulls,
  emblems, stripes); nothing invented. Modelled as shallow raised/inset plates in their own material, ≥ 0.2 % R off
  the surface (no z-fighting), counted in the budget. At tier 3 they may become texture decals.
- **H5 Cockpit base. Decided 2026-12-18** (cockpits will come later; leave a good base):
  - **H5a** Eye point = native `HP_Cockpit`, unchanged.
  - **H5b** Reserved cockpit volume around the eye point, sized per class; no hull structure or greebles in it.
  - **H5c** Clear forward view from the eye at native FOV, blocked only by thin canopy frame struts; the checker
    ray-casts the view cone and reports blockers.
  - **H5d** Canopy is a separate closed `glass` part exported as its own `canopy` chunk.
  - **H5e** Any interior (seat, console, stick) in a separate `cockpit` chunk, ≤ ~2 % of budget, never merged into
    the hull, shown only once cockpits exist.
  - **H5f** Named pivot nodes for stick, throttle and seat.
  - **H5g** Viewer screenshot from `HP_Cockpit` looking forward with the canopy hidden.
- **H6 Parts by role.** The converter keeps chunks by role (`hull`, `canopy`, `cockpit`, `exhaust`, `navlens`)
  instead of anonymous merged chunks, each still ≤ 65 535 vertices.

## I. Process and review

- **I1 Briefs generated per model** from its sidecar (mounts, every effect point, light table) and texture, plus
  the faction style sheet; one model per run, fixed report headings (Result / How it maps to the original /
  Problems / Next).
- **I2 Standard checker** (C1–C4, D, E, budget) run by the modeller and rerun by Claude; the GLB must rebuild
  byte-identical from the source.
- **I3 Comparison sheet** (iso, iso_rear, top, side) plus a check in the in-game viewer (inspector).
- **I4 Approval.** **OPEN:** Domingo approves each model, or a sample per batch.
- **I5 Order. Updated 2026-12-19:** props first (section P: missiles, pickups, probes, asteroids), then pilot one
  full faction of ships and stations, judged in a real match, then scale up by visibility.
- **I6 Pipeline fixes first.** mdl-to-glb texture export bug (`ss300`) fixed and the conversion steps made a durable
  tool before the sweep.

## P. Props and small objects (missiles, probes, pickups, asteroids). Drafted 2026-12-19

Domingo 2026-12-19: do everything except ships and stations FIRST. Inventory from the core tables + Artwork
(scratchpad `props-list.txt`; identical meshes found by hashing each `.mdl` with its own name stripped):

| Group | Files | Unique meshes | Profile |
|---|---|---|---|
| Missiles | 20 | 11 (mis01/03/06; mis05/07-11/15; mis13/14 share meshes) | P3 |
| Probes | 9 | 9 | P4 |
| Expendable packs | 5 | 3 (dn_ptminemp/pak/prx share one) | P4 |
| Part pickups (weapons, shields, afterburners, cloaks, packs) | 40 | 35 (6 dn_ptaft* share one) | P5 |
| Prizes: cash and every powerup (hull, shield, energy, fuel, ammo) | 1 (`acs14`, hard-coded) | 1 | P5b |
| Asteroids | 10 | 9 (bgrnd52/53 share one) | P6 |
| Drones | 5 | 5 (drgcrr, fig11, fig16, utl401, utl402) | ship rules, ship batch (P7) |
| Kept native | 3 projectiles, aleph_sphere, debris | | P8 |
| Not 3D models | 9 `inv*` + solarinv: HUD inventory-line UI scripts (text MDL, `use "inventorypart"`) | | out of scope |

So this phase is **68 unique meshes** (85 files). `artifact` is counted with the missiles (three missile types use
it) and is also the artifact treasure model (treasureIGC.cpp:143). Flags are a sprite (`biosflag` decal).

- **P1 Dedupe first.** One remodel per unique mesh. Files that share a mesh and differ only by texture get the
  same remodel with their own palette, taken from their native texture (so mis05 and mis07 still read as different
  missiles).
- **P2 Which ship rules apply.** All of A (repo, flag, native collision, MIT), B1/B2, C2/C3/C4, D7 (every native
  point fixed), E, F2 (LOD chain), G, H1/H3, I. NOT: C1 shields, D4/H5 cockpit, D5 docking, D6 trail (native draws
  the trail only for ships: `SetTrailColor` is called only from shipIGC.cpp:149 / trekigc.cpp:4419). Collision is
  native: every one of these has a `.cvh`, used as a hull scaled to the object's radius (HitTest.cpp:827-855,
  modelIGC.cpp:112; radius from the core: missileigc.cpp:72, probeigc.cpp:118, asteroidigc.cpp:39).
- **P3 Missiles. Batch done 2026-12-19:** 20 files / 11 meshes (missiles-a 5ef063c, missiles-b b0bf0a0), all 0 FAIL, verified rebuild + checker; Domingo: "looks good" (batch B reviewed in Blender, native beside new). Open: colours brighter than native (style/PBR).
- **P3 Missiles.**
  - Native: 78-252 triangles, points `thrust` / `trail` / `smoke` at the tail (e.g. mis01 all at z −5.76).
  - The nozzle keeps the D3 exhaust rule: a neutral `exhaust` mask on the `thrust` point, nothing solid behind it
    so the smoke particles leave cleanly.
  - Budget **300-1,500 triangles** (salvos put dozens on screen at once in 200v200), LOD chain down to native size.
  - Read at a glance: big shapes (body, fins, warhead band, seeker), no fine greeble that turns to noise when small.
  - Style: one shared munitions style sheet, not per faction (missiles are not faction-specific in the core).
- **P4 Probes and expendable packs. Batch done 2026-12-19:** 14 models (probes-p1 582bc99, probes-p2 fe3b752), all 0 FAIL, 18 light records with navlens; Domingo: "they look good". Pickups P5/P5b done the same day: 42 models (pickups-w1..w4, e1, e2), Domingo reviewed in Blender.
- **P4 Probes and expendable packs.**
  - Lights follow L1-L3 (e.g. utl02 has 6 light records, utl23 has 4): navlens at attached records, colour = record.
  - Turret probes keep a gun at `wepemt` (D1/D2).
  - Budget **1-4K**. They sit still in space and players fly close to them, so they get more detail than missiles.
- **P5 Part pickups.**
  - Native: dropped parts float as treasure with a random spin (treasureIGC.cpp:181-190) and a fixed radius of 5
    (treasureIGC.cpp:193, "NYI"), so they are seen briefly and small.
  - The part type is recognisable at a glance (gun, shield emitter, afterburner, cloak, pack); `wepemt` stays.
  - Budget **0.5-2K**, one shared "equipment" style sheet.
- **P5b Prizes (cash and powerups).** Native draws every cash and powerup prize with the same 40-triangle model
  `acs14`, hard-coded (treasureIGC.cpp:118, 150-155), random spin like parts; only the radar icon differs (`cashicon`
  vs `iconpu`, the same icon for every powerup kind: hull/shield/energy/fuel/ammo, igc.h:2095-2098). The port does
  the same (TreasureMeshFactory.cs:45, Game1.RadarRoster.cs:658-672).
  - Default remodel: ONE prize model, same look for all kinds (parity). Budget 0.5-1.5K; it should read as "prize
    canister" at a glance and glow (static `glow`) so it is findable.
  - **OPEN (Domingo):** distinct looks per kind (cash / hull / shield / energy / fuel / ammo) behind a flag. Note
    this is not only visual: native players cannot tell a fuel prize from a shield prize until they pick it up, so
    per-kind looks give information native hides. Under the parity rule it needs an explicit ruling and a flag.
- **P6 Asteroids: own pipeline, not Sculta. Look decided 2026-12-19: realistic rock.** Sculta builds hard surfaces; rocks come from a procedural Blender
  generator (noise-displaced, seeded per mesh, documented, rebuilds identically).
  - Fit: inside the native hull (C2 + 1 % R) and silhouette C4, like everything else.
  - Scale: one mesh is used at many sizes (radius per asteroid in the map, asteroidigc.cpp:39), so surface detail
    must hold up from small to huge: tiling/triplanar detail rather than one baked texture.
  - Look by resource, matching the native texture colours (helium, uranium, silicon, carbon).
  - Spin unchanged (asteroidigc.cpp:45). No gameplay points change.
  - Budget **2-8K** with a mandatory LOD chain (sectors are full of rocks); its own 200v200 check in a rock-dense
    sector.
- **P7 Drones go with the ships. Decided 2026-12-19.** The 5 drone-only models are ship-like (miner/constructor/carrier: lights, thrust,
  utl401 has 5 hulls, drgcrr has 29 lights and 7 garage frames), so they use the full ship rules in the ship batch.
- **P8 Kept native for now.** Projectiles, the aleph sphere and debris are effect-driven: better effects (flagged
  visuals) beat a new mesh. Mines and chaff are sprites. Revisit debris later with the asteroid generator.
- **P9 Batching and review.** One astra run per family (5-6 meshes per run, one style sheet). One comparison sheet
  per family for Domingo instead of one per model.
- **P10 Checker "prop" profile.** B2, C2-C4, D1/D2/D3/D7 points, L2, E, F1 (per-group budget above), F2.
  Skips C1, D4, D5, D6, H5. The brief generator gets the same profile switch.
- **P11 Performance.** The 200v200 gate for this phase adds a missile-heavy fight and a rock-dense sector,
  pack on vs off.
- **P12 OPEN questions:** (a) ~~drones~~ decided: ship batch. (b) ~~asteroid look~~ decided: realistic. (c) missiles one shared style, or tinted per faction at runtime like the exhaust? (d) order inside the
  phase (suggest missiles → pickups → probes → asteroids).
