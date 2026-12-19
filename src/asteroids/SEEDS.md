# Asteroid generator settings (deterministic)

Built with `tools/asteroid-gen/gen_rock.py` from the native `ref/<stem>.glb` + sidecar:

| Model | Resource | Seed |
|---|---|---|
| bgrnd03 | plain / buildable | 7 |
| bgrnd05 | plain / buildable | 14 |
| bgrnd51 | uranium | 21 |
| bgrnd52 | silicon | 28 |
| bgrnd53 | carbon | 35 |
| bgrnd55 | helium | 42 |
| bgrnd56 | helium | 49 |

Common flags: `--amp 0.032 --craters 12 --tris 4000` (1024² baked texture, matte roughness 0.95).
`gen_rubble.py` (Bennu-style rubble pile) is kept for reference; it did not work within the
silhouette rule and budget (see RULES.md P6).
