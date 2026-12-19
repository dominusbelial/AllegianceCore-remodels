# Remodel pipeline (ships, stations, props)

Status 2026-12-19. Rules: `RULES-draft.md`. Tools: `tools/` (checker, brief generators, style sheets, notes).

```mermaid
flowchart TD
    %% ---------- decisions
    D([Domingo: rulings, style review, approval]):::human
    R[RULES-draft.md<br/>A0 drop-in replacement · collision · effect points<br/>lights · budgets · materials · section P props]:::doc
    D -->|decides rules| R

    %% ---------- preparation (Claude)
    subgraph PREP [1 · Prepare - Claude]
        E[mdl-to-glb export<br/>native .mdl → ref glb + sidecar]
        V[Blender reference renders<br/>8 views, textured + clay]
        G[Brief generator<br/>gen.py ships/stations · gen_props.py batches<br/>+ style sheet + notes]
        W[Workspace git repo<br/>BRIEF.md · RULES.md · ref/]
        E --> V --> G --> W
    end
    R --> G

    %% ---------- delegation: modelling
    subgraph ASTRA [2 · Model - delegated to astra]
        X[codex exec gpt-6.3-astra<br/>Bash background job, track the codex PID]:::deleg
        S[Sculta script<br/>eval · lint · renders]
        K{remodel-check<br/>0 FAIL?}
        O[Deliverables<br/>.sculta · .glb · compare sheets<br/>REPORT.md · git bundle]
        X --> S --> K
        K -->|FAIL: iterate| S
        K -->|PASS| O
    end
    W --> X

    %% ---------- verification (Claude)
    subgraph VERIFY [3 · Verify - Claude]
        B[Rebuild from source<br/>byte-identical GLB]
        C[Rerun checker + lint<br/>independently]
        M[Look at compare sheets<br/>vs native views]
        I[Import bundle<br/>ff-merge workspace]
        B --> C --> M --> I
    end
    O --> B
    C -->|fails| X

    %% ---------- in-game proof
    subgraph GAME [4 · In game - Claude]
        P[Convert<br/>palette atlas · winding · mdl-to-glb import<br/>art overlay, native collision kept]
        Q[Inspector<br/>angle shots · FX demo pairs native vs new]
        T[Skirmish dev-stack<br/>fly it, dock, get shot]
        P --> Q --> T
    end
    I --> P

    %% ---------- review
    T --> D
    D -->|changes| X
    D -->|approved| PACK

    %% ---------- port changes (delegated)
    subgraph PORT [Port changes - delegated via DelegationHub]
        F[Gap found in game<br/>e.g. P1154 per-engine trails]
        BR[Brief → rust-port-inputs/briefs<br/>copy to lane-ops, sha256 verified]
        H[DelegationHub queue<br/>hermes lane auto-dispatch]:::deleg
        GT[Light gate + report<br/>Claude reviews diff + screenshots]
        PU[Merge → push<br/>only with Domingo's OK per push]:::human
        F --> BR --> H --> GT --> PU
    end
    T -. finds .-> F
    PU -. client supports it .-> Q

    %% ---------- shipping
    PACK[Remodel pack repo<br/>own repo, MIT, behind a flag]:::doc
    PERF{200v200 gate<br/>pack on vs off<br/>UM690 p95 < 33 ms}
    PACK --> PERF
    PERF -->|slideshow: LOD, draw calls, budgets| X
    PERF -->|ok| REL([Next faction / family]):::human

    classDef human fill:#2d4a22,stroke:#8fd16a,color:#fff
    classDef deleg fill:#4a2d5c,stroke:#c38fe0,color:#fff
    classDef doc fill:#22384a,stroke:#6ab0d1,color:#fff
```

Legend: green = Domingo, purple = delegated (astra / hermes lane), blue = documents/repos, plain = Claude.
