# MMAIN_STATE — Rolling Planner State (Phase 1: `M00–M04` + `EM1–EM4`)

**Last updated:** 2026-12-25  
**Planner charter:** `Journey_Docs/PLANNER_CHARTER.md`  
**Docs status:** `D39` (`2026-12-25`) Phase 1 split (`02` `M00–M04` + `02b` `EM1–EM4`), unordered date-free `EM`s, 100% chunk rule, `EM4` (`DSA`, 31 atoms), and Mode D (`Option 1.1` group notes + atom-by-atom teaching) synced.

---

## 1. Current Pointer

- **Phase 1 (`D37` Structure — Ordered Dated `M00–M04` (`02`) + Unordered Date-Free `EM1–EM4` (`02b`)):**
  - **Folder Map:** Disk folders stay unchanged (`03_Testing_Pytest` $\rightarrow$ `EM1`, `04_FastAPI_SQLAlchemy_Backend` $\rightarrow$ `M03`, `05_Frontend_Deployment` $\rightarrow$ `M04`; upcoming `EM2_Database/`, `EM3_NCERT_CS_IP/`, `EM4_DSA/`).
  - **`M00` (`00_Environment_UV`):** Done (`14/14` `[x]`, `~3.25 h` actual / `8 h` baseline).
  - **`M01` (`01_JSON_Environments_Git`):** Done (`24/24` `[x]`, `~10 h` baseline).
  - **`M02` (`02_APIs_HTTP`):** Done (`20/21` `[x]`, `M02.21` skipped, `~22–24.5 h` actual / `12 h` baseline; 6 edge behaviors deferred to `EM1`).
  - **`M03` (`04_FastAPI_SQLAlchemy_Backend`) — 🔒 BLOCKED (`~28 h` est, dated `M`):** Blocked only by `EM1` Smoke Core (`EM1.06`/`EM1.08`).
  - **`M04` (`05_Frontend_Deployment`) — 🔒 BLOCKED (`~28 h` est, dated `M`):** Blocked until `M03` completes.
  - **`EM1` (`03_Testing_Pytest`) — ⏸️ INCOMPLETE (`D32`/`D37`, date-free):** `5/14` `[x]` (`EM1.01`–`05`), `1` `[~]` (`EM1.07`), `8` `[ ]` (`EM1.06`, `EM1.08`–`14`). Practice `30/30` (`4.0 h`) + `gh_report` Stage 1 (`29 passed, 1 xfailed` in `0.20s`). Needs `M03` Required Smoke Core (`EM1.06`/`EM1.08` `~1.5 h` in `M%`); tail (`EM1.09`–`14`, `~7–9 h`) sits in `E%`.
  - **`EM2` (`EM2_Database/`) — 🔲 SPEC FINAL (`0/26`, unordered & date-free):** `Parts 1–3` (`EM2.01–14`, `~9.5–10.5 h` in `M%`) + `Parts 4–5` (`EM2.15–26`, `~11–13 h` in `E%`). Non-blocking; can run anytime.
  - **`EM3` (`EM3_NCERT_CS_IP/`) — 🔲 SPEC FINAL (`0/12`, unordered & date-free):** `100% E%` (`~12–14 h`, 3 modules covering remaining skipped NCERT CS + IP chapters; SQL excluded). Non-blocking; can run anytime.
  - **`EM4` (`EM4_DSA/`) — 🔲 SPEC FINAL (`0/31`, unordered & date-free):** `Part 1` (`1A` Core DS + `1B` Core Algos & Big-O, `12` atoms, `~10–12 h`) in `M%`; specialized patterns (`Parts 2–7`, `19` atoms, `~23–29 h`) in `E%`. Language-agnostic (Python or C++; concrete Py vs C++ mechanism comparisons required). Non-blocking; can run anytime.
- **Governance & Mode D Rules (`D37`–`D39`):** `M00–M04` run strictly in order on target dates. **`EM1–EM4` are mutually independent, unordered, and completely date-free** (even their `M%` slices). Completing any whole chunk earns `100%` of its planned baseline weight regardless of actual hours logged. For **`EM2–EM4`** (`Mode D`, Option 1.1): AI writes Class-12-style `notes/<group>.md` per `2–4` atom group (exact outputs + contrast tables; no exam traps/story padding), teaches **1 atom at a time** in chat, ends each group with **`2–5` practice tasks + a scaled T/F gate**, and Ari annotates/copy-pastes directly inside `notes/<group>.md` (protected from AI overwrite) alongside a thin `README.md` ledger (`EM1` keeps Ari-written notes).
- **Phase 2 (CBSE CS):** **✅ CLOSED (`2026-12-25`, D34)** (`80/80` theory `[x]` + C12 `p01`–`p08` & `p10` verified; manual files/papers/viva waived; SQL practice re-routed to `EM2`).
- **Phase 3 (C++/Electronics):** `CPP-01,02,03,05,06,07` `[x]` (`6.0 h`); `CPP-04` `[~]`; `3.1` (`CPP_PATH`) on explicit hold pending learner go-ahead.
- **Vision (`~/school_project`):** Separate lane (outside Phase 1 & CBSE 083). `Required Atoms`: `M00`–`M01` ✅, `EM1` pure/mock basics ✅, `EM1.05` (`tmp_path`) + `EM1.07` (fake clock/mock) `[ ]`, `NumPy` (`05`) `[ ]`, `OpenCV + MediaPipe` `[ ]`.

---

## 2. Phase 1 Atoms Snapshot

- **`M00` (`M00.01`–`M00.14`):** `14/14 [x]` (`M%`)
- **`M01` (`M01.01`–`M01.24`):** `24/24 [x]` (`M%`)
- **`M02` (`M02.01`–`M02.21`):** `20/21 [x]`, `M02.21 [ ]` optional skipped (`M%`)
- **`EM1` (`EM1.01`–`EM1.14`):** `5/14 [x]`, `1 [~]` (`EM1.07`), `8 [ ]` (`EM1.06`, `EM1.08`–`14`) — **INCOMPLETE** (`EM1.06`+`08` in `M%` gates `M03`, tail in `E%`)
- **`EM2` (`EM2.01`–`EM2.26`, `EM2_Database/`):** `0/26 [ ]` — **SPEC FINAL** (`Parts 1–3` in `M%`, `Parts 4–5` in `E%`; unordered, date-free, non-blocking)
- **`EM3` (`EM3.01`–`EM3.12`, `EM3_NCERT_CS_IP/`):** `0/12 [ ]` — **SPEC FINAL** (`100% E%`; unordered, date-free, non-blocking)
- **`EM4` (`EM4.01`–`EM4.31`, `EM4_DSA/`):** `0/31 [ ]` — **SPEC FINAL** (`Part 1A+1B` in `M%`, `Parts 2–7` in `E%`; Python/C++; unordered, date-free, non-blocking)
- **`M03` (`M03.01`–`M03.25`, `04_FastAPI...`):** `0/25 [ ]` — **BLOCKED** (by `EM1` Smoke Core)
- **`M04` (`M04.01`–`M04.27`, `05_Frontend...`):** `0/27 [ ]` — **BLOCKED** (by `M03`)

---

## 3. Open Items & Known Backlog

- **EM1 Capstone (`gh_report` in `03_Testing_Pytest/src/03_testing_pytest/gh_report/`):**
  - `M%` Smoke Core: `tests/test_cache.py` (`EM1.08`) + `tests/test_main.py` (`EM1.06`) covering the 6 deferred `M02` behaviors.
  - `E%` Optional Tail: 30+ tests (< 5 s), coverage >= 80% on `processing`, `cache`, `utilis`, 3 real red-green bugs, `per_page=100`, 90-day boundary (`89`/`90`/`91`), `test_cli.py`, `test_paths.py`.
- **`EM2` (`EM2_Database/`, 26 atoms) & `EM3` (`EM3_NCERT_CS_IP/`, 12 atoms):** Specs finalized (`D36`/`D37`), unordered & date-free.
- **`EM4` (`EM4_DSA/`, 31 atoms):** Spec finalized (`D38`), language-agnostic (`Python` or `C++`) with mandatory concrete Py vs C++ internals tradeoffs; unordered & date-free.
- **Other Pending Items:** `CPP-04` fixes (`p12`, `p02`, `p09`), confirm Flask folder depth before `M03`, HTML/CSS/JS diagnostic at `M04` start.

---

## 4. Decisions Log

- **Logged in `07_PROGRESS_LOG.md`:** D01–D15, D18–D39 (D16–D17 unused).
  - **D34 (2026-12-25):** Close Phase 2 (`80/80` theory verified); route SQL depth to `EM2`.
  - **D35 (2026-12-25):** Overhaul Phase 1 into `M00–M04` + `EM1–EM3` (`M%` / `E%`).
  - **D36 (2026-12-25):** Split `02` (`M`) & `02b` (`EM`); lock `EM2` (26 atoms, `Parts 1–3` `M%`) and `EM3` (12 atoms, `100% E%`).
  - **D37 (2026-12-25):** `M00–M04` ordered+dated vs `EM1–EM4` unordered+date-free; 100% chunk baseline weight rule; add `EM4` (`DSA`).
  - **D38 (2026-12-25):** Finalize `EM4` (`31` atoms `EM4.01–31`), language-agnostic (`Python` or `C++`) + concrete mechanism-level Py vs C++ tradeoff rule, aligned with `06 §4.2`.
  - **D39 (2026-12-25):** Lock Mode D (`EM2+` Option 1.1: Class-12 group notes without exam/story fluff, atom-by-atom chat teaching, `2–5` tasks + scaled gate per group, dual-note annotation over AI notes) in `02b`, `06`, and `SKILL.md`.
- **Session / Hardening Decisions:** S4 (source `.env` never wiped), S1 (GitHub token rotated `2026-11-24`), Vision lane paused until M03 completes (`2026-11-25`).

---

## 5. What Each Teacher Chat Knows

| Chat ID | Scope | Harvest File | Status |
|---|---|---|---|
| `00` | M00 (`uv`) | `context_harvest/CONTEXT_M00.md` | Harvested |
| `10` | M01 (JSON + Git) | `context_harvest/CONTEXT_M01.md` | Harvested |
| `20` | M02 (M2-1..M2-4) | `context_harvest/CONTEXT_M02_1.md` | Harvested |
| `21` | M02 (M2-5..M2-6) | `context_harvest/CONTEXT_M02_2.md` | Harvested |
| `22` | M02 (M2-7) | `context_harvest/CONTEXT_M02_3.md` | Harvested |
| `23` | M02 (M2-8) | `context_harvest/CONTEXT_M02_4.md` | Harvested |
| `30` (new) | M03 (`pytest`) | `03_Testing_Pytest/SESSION_STATE.md` | Ready for kickoff |
