# Milestones — CS Fundamentals Path

Guided path to close the gap between "can solve LeetCode / DSA" and "can actually
build and ship a full-stack app." Separate from `Python/`, `Leetcode/`, `SQL/`
(reference/practice archive) and `Projects/` (finished, real things).

Each milestone lives in its own numbered folder, has its own `.venv`, and ends
with one real "build" — not a toy example.

---

## Progress Log (`D35` — `M00–M04` + `EM1–EM3`)

| ID | Milestone | Disk Folder | Status | Started | Notes |
|---|---|---|---|---|---|
| `M00` | Environment & Tooling (`uv`) | `00_Environment_UV/` | ✅ Done (`14/14`) | | `~3.25 h` actual |
| `M01` | JSON + Git Merge Conflicts | `01_JSON_Environments_Git/` | ✅ Done (`24/24`) | | |
| `M02` | APIs & HTTP (`gh_report`) | `02_APIs_HTTP/` | ✅ Done (`20/21`) | 2026-10-28 | Finished 2026-11-24; 6 edge behaviors deferred to `EM1` |
| `EM1` | Testing with `pytest` | `03_Testing_Pytest/` | ⏸️ **INCOMPLETE** (`5/14 [x], 1 [~]`) | 2026-12-05 | Paused 2026-12-22; req Smoke Core (`~1.5 h`) in `M%`, tail in `E%` |
| `EM2` | SQL *(spec pending)* | `EM2_SQL/` *(not created)* | 🔲 **INCOMPLETE** | | Absorbs `p09` / SQL depth; blocks `M03`/`M04` |
| `EM3` | *(spec pending)* | `EM3_.../` *(not created)* | 🔲 **INCOMPLETE** | | Spec pending; blocks `M03`/`M04` |
| `M03` | FastAPI + SQLAlchemy Backend | `04_FastAPI_SQLAlchemy_Backend/` | 🔒 **BLOCKED** | | Blocked until `EM1`, `EM2`, `EM3` complete (`D35`) |
| `M04` | Frontend Basics + Deployment | `05_Frontend_Deployment/` | 🔒 **BLOCKED** | | Blocked until `M03` & `EM1–EM3` complete (`D35`) |

> **Gate Rule (`D35`):** `EM1`, `EM2`, and `EM3` are incomplete, and nothing in `M03`/`M04` can proceed until `EM1`, `EM2`, and `EM3` are defined and completed.

Status key: 🔲 Not started / Incomplete · 🟡 In progress · ⏸️ Paused / Incomplete · 🔒 Blocked · ✅ Done · 🔁 Revisit later

---

## Milestone Folder Structure

```
0X_Milestone_Name/
├── README.md      ← what this milestone covers + what you learned/struggled with
├── data/           ← real data you're practicing on (not toy examples)
├── practice/       ← follow-along scripts while learning
├── build/          ← the actual milestone deliverable
└── .venv/          ← gitignored, fresh per milestone
```

---

## Per-Milestone README Template

Copy this into each `0X_Milestone_Name/README.md`:

```markdown
# Milestone 0X: <name>

## Goal
What this milestone was supposed to fix/teach.

## What I built
Short description of the final `build/` deliverable.

## What actually clicked
Concepts I understand well now.

## What I struggled with
Be honest — this is what gets carried into the next Gemini/Claude prompt.

## Open questions / revisit later
Anything still fuzzy that isn't blocking progress right now.
```

---

## Rules for This Folder

1. Don't skip the `README.md` per milestone — future-you (and future prompts
   to AI) depend on it being accurate, not optimistic.
2. A milestone isn't "done" until the `build/` script actually runs and does
   what it's supposed to — not until you understand the theory.
3. If a milestone reveals a gap from an earlier one, don't go back and edit
   history — log it under "Open questions" and address it as its own thing.
