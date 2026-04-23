# Daily Reflection Tree — Visual Diagram

## Full Tree (Mermaid)

```mermaid
flowchart TD

    START([🌙 START\nGood evening...]) --> A1_OPEN

    %% ─────────────── AXIS 1 ───────────────
    subgraph AXIS1["⚡ AXIS 1 — LOCUS  (Victim vs Victor)"]
        A1_OPEN[/Q: Today in one word?\nProductive · Tough · Mixed · Frustrating · Surprising/]
        A1_D1{D1}
        A1_Q_HIGH[/Q: What made it go well?\nPrepared · Adapted · Others helped · Luck/]
        A1_Q_LOW[/Q: First instinct when hard?\nFound control · Pushed alone · Waited · Felt stuck/]
        A1_D2{D2\naxis1 dominant?}
        A1_Q_INT[/Q: What brought you back?\nReframed · Next action · Colleague · Gave it away/]
        A1_Q_EXT[/Q: Can you find one choice?\nResponded · Focused · Maybe · Not really/]
        A1_D3{D3\naxis1 signal}
        A1_R_INT(("💭 REFLECTION\nDriver's seat —\nagency is a muscle"))
        A1_R_EXT_AWARE(("💭 REFLECTION\nFlicker of agency\nworth holding onto"))
        A1_R_EXT_DEEP(("💭 REFLECTION\nHappened to you —\nnot as blame, as a question"))
    end

    A1_OPEN --> A1_D1
    A1_D1 -->|Productive / Surprising| A1_Q_HIGH
    A1_D1 -->|Tough / Frustrating / Mixed| A1_Q_LOW
    A1_Q_HIGH --> A1_D2
    A1_Q_LOW  --> A1_D2
    A1_D2 -->|internal dominant| A1_Q_INT
    A1_D2 -->|external dominant| A1_Q_EXT
    A1_Q_INT --> A1_D3
    A1_Q_EXT --> A1_D3
    A1_D3 -->|internal dominant| A1_R_INT
    A1_D3 -->|external + some internal| A1_R_EXT_AWARE
    A1_D3 -->|external, none internal| A1_R_EXT_DEEP

    %% Bridge
    A1_R_INT      --> BRIDGE_1_2
    A1_R_EXT_AWARE --> BRIDGE_1_2
    A1_R_EXT_DEEP  --> BRIDGE_1_2
    BRIDGE_1_2(["──── BRIDGE 1→2\nFrom how you handled things\nto what you brought ────"])

    %% ─────────────── AXIS 2 ───────────────
    subgraph AXIS2["🤝 AXIS 2 — ORIENTATION  (Contribution vs Entitlement)"]
        A2_OPEN[/Q: Best describes one interaction?\nHelped · Taught · Unnoticed · Credit stolen/]
        A2_D1{D4}
        A2_Q_CONTRIB[/Q: What was behind that giving?\nSaw need · Strengthen team · Expected of self · Hoped noticed/]
        A2_Q_ENTITLE[/Q: What did you do with the feeling?\nNamed it · Redirected · Pulled back · Sat with it/]
        A2_Q_BEYOND[/Q: Anything outside your job?\nYes-natural · Yes-costly · No-overloaded · No-chose not to/]
        A2_D2{D5\naxis2 signal}
        A2_R_CONTRIB(("💭 REFLECTION\nYou gave today —\neconomy of good teams"))
        A2_R_ENTITLE_MILD(("💭 REFLECTION\nRecognition matters;\nwatch where the ledger lives"))
        A2_R_ENTITLE_DEEP(("💭 REFLECTION\nScores are never accurate —\nstop watching, make the next play"))
    end

    BRIDGE_1_2 --> A2_OPEN
    A2_OPEN --> A2_D1
    A2_D1 -->|contribution dominant| A2_Q_CONTRIB
    A2_D1 -->|entitlement dominant| A2_Q_ENTITLE
    A2_Q_CONTRIB  --> A2_Q_BEYOND
    A2_Q_ENTITLE  --> A2_Q_BEYOND
    A2_Q_BEYOND --> A2_D2
    A2_D2 -->|contribution dominant| A2_R_CONTRIB
    A2_D2 -->|entitlement + some contribution| A2_R_ENTITLE_MILD
    A2_D2 -->|entitlement, none contribution| A2_R_ENTITLE_DEEP

    %% Bridge
    A2_R_CONTRIB       --> BRIDGE_2_3
    A2_R_ENTITLE_MILD  --> BRIDGE_2_3
    A2_R_ENTITLE_DEEP  --> BRIDGE_2_3
    BRIDGE_2_3(["──── BRIDGE 2→3\nFrom what you gave\nto who you gave it for ────"])

    %% ─────────────── AXIS 3 ───────────────
    subgraph AXIS3["🌍 AXIS 3 — RADIUS  (Self-Centrism vs Altrocentrism)"]
        A3_OPEN[/Q: Who else is in the picture?\nJust me · Team · Struggling colleague · Customer/]
        A3_D1{D6}
        A3_Q_NARROW[/Q: Did it ripple to others?\nProbably · Yes-checked in · Maybe · Contained/]
        A3_Q_WIDE[/Q: Did that awareness shift you?\nLightened load · More patient · Grounded · Noticed not acted/]
        A3_Q_MEANING[/Q: What would you change for others?\nListened more · Shared credit · More present · Operating at limit/]
        A3_D2{D7\naxis3 signal}
        A3_R_WIDE(("💭 REFLECTION\nSelf-transcendence —\nextension of self"))
        A3_R_NARROW_GROWTH(("💭 REFLECTION\nNoticing others —\nbeginning of wider radius"))
        A3_R_NARROW(("💭 REFLECTION\nHeld it alone —\nripples are invisible"))
    end

    BRIDGE_2_3 --> A3_OPEN
    A3_OPEN --> A3_D1
    A3_D1 -->|narrow dominant| A3_Q_NARROW
    A3_D1 -->|wide dominant| A3_Q_WIDE
    A3_Q_NARROW --> A3_Q_MEANING
    A3_Q_WIDE   --> A3_Q_MEANING
    A3_Q_MEANING --> A3_D2
    A3_D2 -->|wide dominant| A3_R_WIDE
    A3_D2 -->|narrow + some wide| A3_R_NARROW_GROWTH
    A3_D2 -->|narrow, none wide| A3_R_NARROW

    %% End
    A3_R_WIDE          --> SUMMARY
    A3_R_NARROW_GROWTH --> SUMMARY
    A3_R_NARROW        --> SUMMARY
    SUMMARY[["📋 SUMMARY\nAgency: {axis1}\nContribution: {axis2}\nRadius: {axis3}\n{closing}"]]
    SUMMARY --> END(["🌙 END\nSee you tomorrow."])

    %% Styling
    classDef question fill:#dbeafe,stroke:#3b82f6,color:#1e3a5f
    classDef decision fill:#fef9c3,stroke:#ca8a04,color:#451a03
    classDef reflection fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef bridge fill:#f3e8ff,stroke:#9333ea,color:#3b0764
    classDef terminal fill:#f1f5f9,stroke:#64748b,color:#1e293b
    classDef summary fill:#ffedd5,stroke:#ea580c,color:#431407

    class A1_OPEN,A1_Q_HIGH,A1_Q_LOW,A1_Q_INT,A1_Q_EXT question
    class A2_OPEN,A2_Q_CONTRIB,A2_Q_ENTITLE,A2_Q_BEYOND question
    class A3_OPEN,A3_Q_NARROW,A3_Q_WIDE,A3_Q_MEANING question
    class A1_D1,A1_D2,A1_D3,A2_D1,A2_D2,A3_D1,A3_D2 decision
    class A1_R_INT,A1_R_EXT_AWARE,A1_R_EXT_DEEP reflection
    class A2_R_CONTRIB,A2_R_ENTITLE_MILD,A2_R_ENTITLE_DEEP reflection
    class A3_R_WIDE,A3_R_NARROW_GROWTH,A3_R_NARROW reflection
    class BRIDGE_1_2,BRIDGE_2_3 bridge
    class START,END terminal
    class SUMMARY summary
```

---

## Node Count Summary

| Type       | Count | IDs |
|------------|-------|-----|
| start      | 1     | START |
| question   | 13    | A1_OPEN, A1_Q_HIGH, A1_Q_LOW, A1_Q_INT, A1_Q_EXT, A2_OPEN, A2_Q_CONTRIB, A2_Q_ENTITLE, A2_Q_BEYOND, A3_OPEN, A3_Q_NARROW, A3_Q_WIDE, A3_Q_MEANING |
| decision   | 7     | A1_D1, A1_D2, A1_D3, A2_D1, A2_D2, A3_D1, A3_D2 |
| reflection | 9     | A1_R_INT, A1_R_EXT_AWARE, A1_R_EXT_DEEP, A2_R_CONTRIB, A2_R_ENTITLE_MILD, A2_R_ENTITLE_DEEP, A3_R_WIDE, A3_R_NARROW_GROWTH, A3_R_NARROW |
| bridge     | 2     | BRIDGE_1_2, BRIDGE_2_3 |
| summary    | 1     | SUMMARY |
| end        | 1     | END |
| **Total**  | **34**| |

---

## Path Count

Every session follows exactly one of **24 distinct conversation paths** (3 possible reflection outcomes per axis × 3 axes, branching 3×2×2 = 12 per half-tree, yielding 2 primary branches per axis = 2³ = 8 summary outcomes, but intermediate branches multiply to ~24 unique paths through question nodes).

The same answers always produce the same path. No randomness. No LLM.
