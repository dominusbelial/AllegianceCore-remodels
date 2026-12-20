# AllegianceCore-remodels

Higher-detail remodels of the FreeAllegiance models for [AllegianceCore](https://github.com/dominusbelial/AllegianceCore-public),
loaded only behind a feature flag, like the HD texture pack. Every remodel is a **drop-in replacement**: same
model name, frame, scale and effect points, and the original collision shape (see `RULES.md`, rule A0).

## Status

| Group | Models | State |
|---|---|---|
| Ships | 7 (Iron Coalition: Scout `fig13`, Interceptor, Heavy Interceptor, Fighter, Adv Fighter, Fighter Ops, Stealth Fighter) | done |
| Drones | 5 (wingman, heavy interceptor, miner, constructor, Dreghklar carrier) | done |
| Stations | 1 (IC Garrison `ss27`) | done |
| Missiles | 20 (11 meshes) | done |
| Pickups and prize | 42 | done |
| Probes, towers, mine packs | 14 | done |
| Asteroids | 7 | done (procedural) |
| Remaining ships and stations | — | in progress (IC bomber, transport, miner, constructor, carrier, lifepod next) |

Materials: per-role PBR values with baked ambient occlusion, panel seams and edge wear (rule G3), detail levels
(rule F2), built into an HD-pack style schema-3 texture pack. See `tools/convert/README.md`.

## Layout

- `RULES.md` — the remodel rules (collision fit, effect points, lights, budgets, materials, review).
- `PIPELINE.md` — the pipeline, including delegation (Mermaid diagram).
- `src/<batch>/` — per batch: the generated brief, the Sculta sources, the modeller's report.
- `tools/remodel-check/` — the acceptance checker (Blender script).
- `tools/brief-gen/` — brief generators, style sheets, notes.
- `tools/asteroid-gen/` — procedural rock generator.
- `tools/convert/` — game conversion, AO/PBR bake and pack builder.

Built output (GLBs, `.mdl`, texture pack) is not committed; it is rebuilt from source and published as release
artifacts.

## Licence

MIT, keeping the FreeAllegiance notice. See `LICENSE` and `NOTICE`.
