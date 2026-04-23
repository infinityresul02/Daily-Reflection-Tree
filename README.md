# Daily Reflection Tree
### DT Fellowship Assignment — Role Simulation

> *An end-of-day reflection tool for employees. Deterministic, auditable, no LLM at runtime.*

---

## What's Here

```
/tree/
  reflection-tree.json    ← Part A: the full tree (36 nodes, 3 axes)
  tree-diagram.md         ← Part A: Mermaid visual diagram

/agent/
  agent.py                ← Part B: Python CLI agent

/transcripts/
  persona-1-transcript.md ← Part B: "The Besieged" (external / entitle / narrow)
  persona-2-transcript.md ← Part B: "The Contributor" (internal / contribution / wide)

write-up.md               ← Part A: Design rationale (≤ 2 pages)
README.md                 ← This file
```

---

## The Tree (Part A)

The tree is in `tree/reflection-tree.json`. It is fully readable as data — every possible conversation path can be traced by following node IDs without running any code.

### Structure at a Glance

| Node type   | Count | Purpose |
|-------------|-------|---------|
| `start`     | 1     | Warm opening, auto-advances |
| `question`  | 13    | Fixed-option questions, employee picks one |
| `decision`  | 7     | Internal routing, invisible to employee |
| `reflection`| 9     | Insight/reframe based on path taken |
| `bridge`    | 2     | Axis transitions (1→2, 2→3) |
| `summary`   | 1     | End-of-session synthesis |
| `end`       | 1     | Closes session |
| **Total**   | **34**| |

### Three Axes, In Sequence

| Axis | Spectrum | Psychology |
|------|----------|-----------|
| **Axis 1: Locus** | Victim ↔ Victor | Rotter (1954) + Dweck (2006) |
| **Axis 2: Orientation** | Entitlement ↔ Contribution | Campbell (2004) + Organ (1988) |
| **Axis 3: Radius** | Self-Centrism ↔ Altrocentrism | Maslow (1969) + Batson (2011) |

### Routing Mechanics

Decision nodes use three condition types:

| Condition type | How it works |
|----------------|-------------|
| `answer` | Match a previous question's answer against a list of values |
| `signal_dominant` | Check which pole has the highest accumulated count on an axis |
| `signal_count` | Check whether a specific pole has at least N counts |

Every decision node has a `default` rule as its last condition — dead ends are impossible.

### Signal Accumulation

Options on question nodes carry optional `signal` tags (e.g. `"axis1:internal"`). As the employee answers, the agent increments counters. Decision nodes read those counters to determine which reflection the employee receives. The same answer always produces the same counter increment; the same counter state always produces the same routing decision. **The system is fully deterministic.**

### Summary Templates

The `SUMMARY` node contains a `summary_templates` object with pre-written text snippets for each axis pole and 8 closing messages (one per `axis1+axis2+axis3` combination, plus a `default`). The agent assembles the summary by string lookup and replacement — no generated text.

### Interpolation

Reflection and question text may contain `{NODE_ID.answer}` placeholders. These are replaced at render time with the employee's earlier answer. Example:

```
"You said "{A1_OPEN.answer}". When things got difficult..."
→ "You said "Frustrating". When things got difficult..."
```

---

## The Agent (Part B)

### Requirements

- Python 3.7+
- No third-party packages

### Running

```bash
# From repo root
python agent/agent.py

# With explicit tree path
python agent/agent.py tree/reflection-tree.json

# Record a session transcript
python agent/agent.py --record
```

The agent will auto-locate `tree/reflection-tree.json` relative to its own directory if no path is given.

### What the Agent Does

1. Loads the JSON tree
2. Initialises a state object (`answers: {}`, `signals: {axis1, axis2, axis3}`)
3. Walks nodes from `START`, calling the correct handler for each node type
4. On `question` nodes: renders the question with options, validates numeric input, applies the option's signal, records the answer
5. On `decision` nodes: evaluates routing rules against current state, silently advances
6. On `reflection`/`bridge`/`summary` nodes: renders text (with interpolation), waits for Enter
7. On `end`: exits cleanly

### Anti-Hallucination Guardrails

The tree is designed with the following structural safeguards against inconsistency:

- **All options are fixed** — no free-text input from the employee means no parsing ambiguity
- **All routing has a `default`** — no path can dead-end even with unexpected state
- **Reflections are pre-written templates** — no text is generated; wrong text is impossible
- **Summary is constructed by lookup** — 8 explicit closing messages cover all axis combinations; the `default` key handles edge cases
- **Interpolation is bounded** — only `{NODE_ID.answer}` is supported; arbitrary state references are not possible

---

## Reading a Path

To trace a conversation path manually through the JSON, start at `"entrypoint": "START"` and follow `next` fields. On `decision` nodes, read the `routing` array top-to-bottom and evaluate each condition. The first condition that matches gives you the next node ID.

Example (Persona 1 path, abridged):

```
START           next → A1_OPEN
A1_OPEN         answer: "Frustrating"   next → A1_D1
A1_D1           condition: answer="Frustrating" in ["Tough","Frustrating","Mixed"] → A1_Q_LOW
A1_Q_LOW        answer: "I waited for someone..."  signal: axis1:external  next → A1_D2
A1_D2           condition: signal_dominant axis1=external → A1_Q_EXT
A1_Q_EXT        answer: "Not really..."  signal: axis1:external  next → A1_D3
A1_D3           axis1.internal=0, no signal_count match → default → A1_R_EXT_DEEP
```

---

## Design Philosophy

**The tree is the product. The LLM was the power tool.**

Claude was used to: research and test the psychological frameworks, draft and critique question options ("would a real person distinguish between B and C?"), roleplay employee personas to pressure-test branching, and iterate on reflection text. The final tree was written and verified by hand — every path traced, every routing rule checked.

The result is a system that gives the same quality every time, because the quality was encoded once — not regenerated on demand.
