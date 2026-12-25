# MMAIN_STATE — Rolling Planner State (Phase 1: `M00–M04` + `EM1–EM3`)

**Last updated:** 2026-12-25  
**Planner charter:** `Journey_Docs/PLANNER_CHARTER.md`  
**Docs status:** `D35` (`2026-12-25`) Phase 1 Overhaul synced across `Journey_Docs/` and `Milestones/`.

---

## 1. Current Pointer

- **Phase 1 (`D35` Structure — Compulsory `M00–M04` + Extra `EM1–EM3`):**
  - **Folder Map:** Disk folders stay unchanged (`03_Testing_Pytest` $\rightarrow$ `EM1`, `04_FastAPI_SQLAlchemy_Backend` $\rightarrow$ `M03`, `05_Frontend_Deployment` $\rightarrow$ `M04`).
  - **`M00` (`00_Environment_UV`):** Done (`14/14` `[x]`, `~3.25 h` actual vs `8 h` est).
  - **`M01` (`01_JSON_Environments_Git`):** Done (`24/24` `[x]`, `~10 h` est).
  - **`M02` (`02_APIs_HTTP`):** Done (`20/21` `[x]`, `M02.21` skipped, `~22–24.5 h` actual vs `12 h` est; 6 edge behaviors deferred to `EM1`).
  - **`EM1` (`03_Testing_Pytest`) — ⏸️ INCOMPLETE (`D32`/`D35`):** `5/14` `[x]` (`EM1.01`–`05`), `1` `[~]` (`EM1.07`), `8` `[ ]` (`EM1.06`, `EM1.08`–`14`). Practice `30/30` (`4.0 h`) + `gh_report` Stage 1 (`29 passed, 1 xfailed` in `0.20s`). Still needs `M03` Required Smoke Core (`EM1.06`/`EM1.08` `~1.5 h` in `M%`); remaining tail (`EM1.09`–`14`, `~7–9 h`) sits in `E%`.
  - **`EM2` (`SQL` — spec pending) — 🔲 INCOMPLETE.**
  - **`EM3` (`TBD` — spec pending) — 🔲 INCOMPLETE.**
  - **`M03` (`04_FastAPI_SQLAlchemy_Backend`) — 🔒 BLOCKED (`~28 h` est):** Cannot proceed until `EM1`, `EM2`, and `EM3` are defined and completed.
  - **`M04` (`05_Frontend_Deployment`) — 🔒 BLOCKED (`~28 h` est):** Cannot proceed until `M03` and `EM1–EM3` are defined and completed.
- **Blocking Gate (`D35`):** **`EM1`, `EM2`, and `EM3` are incomplete, and nothing in `M03`/`M04` can proceed until `EM1`, `EM2`, and `EM3` are completed.**
- **Phase 2 (CBSE CS):** **✅ CLOSED (`2026-12-25`, D34)** (`80/80` theory `[x]` + C12 `p01`–`p08` & `p10` verified; manual files/papers/viva waived; SQL practice re-routed to `EM2`).
- **Phase 3 (C++/Electronics):** `CPP-01,02,03,05,06,07` `[x]` (`6.0 h`); `CPP-04` `[~]`; `3.1` (`CPP_PATH`) on explicit hold pending learner go-ahead.
- **Vision (`~/school_project`):** Separate lane (outside Phase 1 & CBSE 083). `Required Atoms`: `M00`–`M01` ✅, `EM1` pure/mock basics ✅, `EM1.05` (`tmp_path`) + `EM1.07` (fake clock/mock) `[ ]`, `NumPy` (`05`) `[ ]`, `OpenCV + MediaPipe` `[ ]`.

---

## 2. Phase 1 Atoms Snapshot

- **`M00` (`M00.01`–`M00.14`):** `14/14 [x]` (`M%`)
- **`M01` (`M01.01`–`M01.24`):** `24/24 [x]` (`M%`)
- **`M02` (`M02.01`–`M02.21`):** `20/21 [x]`, `M02.21 [ ]` optional skipped (`M%`)
- **`EM1` (`EM1.01`–`EM1.14`):** `5/14 [x]`, `1 [~]` (`EM1.07`), `8 [ ]` (`EM1.06`, `EM1.08`–`14`) — **INCOMPLETE** (`EM1.06`+`08` in `M%`, tail in `E%`)
- **`EM2` (`SQL`):** **INCOMPLETE** (spec pending; blocks `M03`/`M04`)
- **`EM3` (`TBD`):** **INCOMPLETE** (spec pending; blocks `M03`/`M04`)
- **`M03` (`M03.01`–`M03.25`, `04_FastAPI...`):** `0/25 [ ]` — **BLOCKED**
- **`M04` (`M04.01`–`M04.27`, `05_Frontend...`):** `0/27 [ ]` — **BLOCKED**

---

## 3. Open Items & Known Backlog

- **EM1 Capstone (`gh_report` in `03_Testing_Pytest/src/03_testing_pytest/gh_report/`):**
  - `M%` Smoke Core: `tests/test_cache.py` (`EM1.08`) + `tests/test_main.py` (`EM1.06`) covering the 6 deferred `M02` behaviors.
  - `E%` Optional Tail: 30+ tests (< 5 s), coverage >= 80% on `processing`, `cache`, `utilis`, 3 real red-green bugs, `per_page=100`, 90-day boundary (`89`/`90`/`91`), `test_cli.py`, `test_paths.py`.
- **EM2 (`SQL`) & EM3 (`TBD`):** Spec pending — blocking `M03`/`M04` until defined & completed (`D35`).
- **Other Pending Items:** `CPP-04` fixes (`p12`, `p02`, `p09`), confirm Flask folder depth before `M03`, HTML/CSS/JS diagnostic at `M04` start.

---

## 4. Decisions Log

- **Logged in `07_PROGRESS_LOG.md`:** D01–D15, D18–D29 (D16–D17 unused).
  - **D27 (2026-11-25):** Insert `03_Testing_Pytest` (practice first, `gh_report` capstone); FastAPI+SQLAlchemy -> M04, Frontend+Deployment -> M05.
  - **D28 (2026-11-25):** Main-chat architecture (`MMAIN`, `CMAIN`, teacher chats, `PLANNER_CHARTER.md`, rolling state files).
  - **D29 (2026-11-25):** Copy `gh_report` source into `03_Testing_Pytest` as capstone; `02_APIs_HTTP` keeps original.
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
