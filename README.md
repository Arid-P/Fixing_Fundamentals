# Milestones — CS Fundamentals Path

Guided path to close the gap between "can solve LeetCode / DSA" and "can actually
build and ship a full-stack app." Separate from `Python/`, `Leetcode/`, `SQL/`
(reference/practice archive) and `Projects/` (finished, real things).

Each milestone lives in its own numbered folder, has its own `.venv`, and ends
with one real "build" — not a toy example.

---

## Progress Log (`D40` — Ordered `M00–M04` Only)

**Scope Split (`D40`):** `Milestones/` holds strictly the ordered, dated **`M00–M04`** build ladder (`Journey_Docs/02`). Testing (`03_Testing_Pytest/` → `PI1`) and `PI2–PI4` moved into **`~/Programing-Workspace/CS_Pillars/`** ([CS-Pillars](https://github.com/Arid-P/CS-Pillars), `Journey_Docs/08`).

| ID | Milestone | Disk Folder | Status | Started | Notes |
|---|---|---|---|---|---|
| `M00` | Environment & Tooling (`uv`) | `00_Environment_UV/` | ✅ Done (`14/14`) | | `~3.25 h` actual / `8 h` baseline (`100%` chunk rule) |
| `M01` | JSON + Git Merge Conflicts | `01_JSON_Environments_Git/` | ✅ Done (`24/24`) | | `M%` (ordered) |
| `M02` | APIs & HTTP (`gh_report`) | `02_APIs_HTTP/` | ✅ Done (`20/21`) | 2026-10-28 | Finished 2026-11-24; 6 edge behaviors deferred to `CS_Pillars/PI1` (`M%`) |
| `M03` | FastAPI + SQLAlchemy Backend | `04_FastAPI_SQLAlchemy_Backend/` | 🔒 **BLOCKED** | | Blocked until `CS_Pillars/PI1` Smoke Core completes (`PI1.06`+`08`) |
| `M04` | Frontend Basics + Deployment | `05_Frontend_Deployment/` | 🔒 **BLOCKED** | | Blocked until `M03` completes (ordered + dated `M%`) |

> **Rule Summary (`D40`):** `M00–M04` run strictly in order with target windows. `PI1–PI4` live in `CS_Pillars/`, are mutually independent/unordered/date-free, and only **`PI1` Smoke Core** gates `M03`.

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
