# Milestones — CS Fundamentals Path

Guided path to close the gap between "can solve LeetCode / DSA" and "can actually
build and ship a full-stack app." Separate from `Python/`, `Leetcode/`, `SQL/`
(reference/practice archive) and `Projects/` (finished, real things).

Each milestone lives in its own numbered folder, has its own `.venv`, and ends
with one real "build" — not a toy example.

---

## Progress Log (`D37` — Ordered `M00–M04` + Unordered Date-Free `EM1–EM4`)

**Track Split:** Detailed specs live in `Journey_Docs/02` (`M00–M04`) and `Journey_Docs/02b` (`EM1–EM4`).

| ID | Milestone | Disk Folder | Status | Started | Notes |
|---|---|---|---|---|---|
| `M00` | Environment & Tooling (`uv`) | `00_Environment_UV/` | ✅ Done (`14/14`) | | `~3.25 h` actual / `8 h` baseline (`100%` chunk rule) |
| `M01` | JSON + Git Merge Conflicts | `01_JSON_Environments_Git/` | ✅ Done (`24/24`) | | `M%` (ordered) |
| `M02` | APIs & HTTP (`gh_report`) | `02_APIs_HTTP/` | ✅ Done (`20/21`) | 2026-10-28 | Finished 2026-11-24; 6 edge behaviors deferred to `EM1` (`M%`) |
| `M03` | FastAPI + SQLAlchemy Backend | `04_FastAPI_SQLAlchemy_Backend/` | 🔒 **BLOCKED** | | Blocked until `EM1` Smoke Core completes (ordered + dated `M%`) |
| `M04` | Frontend Basics + Deployment | `05_Frontend_Deployment/` | 🔒 **BLOCKED** | | Blocked until `M03` completes (ordered + dated `M%`) |
| `EM1` | Testing with `pytest` | `03_Testing_Pytest/` | ⏸️ **INCOMPLETE** (`5/14 [x], 1 [~]`) | 2026-12-05 | Unordered & date-free; Smoke Core (`~1.5 h` `M%`) gates `M03`; tail in `E%` |
| `EM2` | Database (SQL → DB Design → PG → Adv SQL) | `EM2_Database/` *(not created)* | 🔲 **Spec Final** (`0/26`) | | Unordered & date-free (non-blocking); `Parts 1–3` in `M%`, `Parts 4–5` in `E%` |
| `EM3` | Skipped NCERT CS + IP Completion | `EM3_NCERT_CS_IP/` *(not created)* | 🔲 **Spec Final** (`0/12`) | | Unordered & date-free (non-blocking; `100% E%`, ~12–14 h) |
| `EM4` | Data Structures & Algorithms (`DSA`) | `EM4_DSA/` *(not created)* | 🔲 **Spec Final** (`0/31`) | | Unordered & date-free (non-blocking); `Part 1A+1B` `M%`, `Parts 2–7` `E%` (Python/C++) |

> **Governance Rules (`D37`):** `M00–M04` run strictly in order with target windows. `EM1–EM4` are **mutually independent, unordered, and completely date-free** (even their compulsory `M%` slices). Completing any whole chunk credits `100%` of its planned baseline weight regardless of actual hours logged.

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
