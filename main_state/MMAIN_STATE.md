# MMAIN_STATE — Rolling Planner State (Phase 1: `M00–M04`)

**Last updated:** 2026-12-25  
**Planner charter:** `Journey_Docs/PLANNER_CHARTER.md`  
**Docs status:** `D40` (`2026-12-25`) — `Milestones/` holds strictly ordered `M00–M04` (`02`); former `EM1–EM4` moved into separate Phase 4 repo `CS_Pillars/` (`08`, `PI1–PI4`).

---

## 1. Current Pointer

- **Phase 1 (`D40` Structure — Ordered Dated `M00–M04` in `Milestones/`):**
  - **Folder Map:** `00_Environment_UV/`, `01_JSON_Environments_Git/`, `02_APIs_HTTP/`, `04_FastAPI_SQLAlchemy_Backend/` (`M03`), `05_Frontend_Deployment/` (`M04`). *(Former `03_Testing_Pytest/` migrated to `CS_Pillars/PI1_Testing_Pytest/`, rolling state now tracked in `CS_Pillars/main_state/PMAIN_STATE.md`.)*
  - **`M00` (`00_Environment_UV`):** Done (`14/14` `[x]`, `~3.25 h` actual / `8 h` baseline).
  - **`M01` (`01_JSON_Environments_Git`):** Done (`24/24` `[x]`, `~10 h` baseline).
  - **`M02` (`02_APIs_HTTP`):** Done (`20/21` `[x]`, `M02.21` skipped, `~22–24.5 h` actual / `12 h` baseline; 6 edge behaviors deferred to `CS_Pillars/PI1`).
  - **`M03` (`04_FastAPI_SQLAlchemy_Backend`) — 🔒 BLOCKED (`~28 h` est, dated `M`):** Blocked only by `CS_Pillars/PI1` Smoke Core (`PI1.06`/`PI1.08`).
  - **`M04` (`05_Frontend_Deployment`) — 🔒 BLOCKED (`~28 h` est, dated `M`):** Blocked until `M03` completes.
- **Governance Rule (`D37`–`D40`):** `M00–M04` run strictly in order on target dates; completed chunks earn `100%` of planned baseline weight. `CS_Pillars/` (`PI1–PI4`) is tracked in `CS_Pillars/main_state/PMAIN_STATE.md`.
- **Phase 2 (CBSE CS):** **✅ CLOSED (`2026-12-25`, D34)** (`80/80` theory `[x]` + C12 `p01`–`p08` & `p10` verified; SQL routed to `PI2`).
- **Phase 3 (C++/Electronics):** `CPP-01,02,03,05,06,07` `[x]` (`6.0 h`); `CPP-04` `[~]`; `3.1` (`CPP_PATH`) on explicit hold pending learner go-ahead.
- **Vision (`~/school_project`):** Separate lane (outside Phase 1/4 & CBSE 083). `Required Atoms`: `M00`–`M01` ✅, `PI1` pure/mock basics ✅, `PI1.05` (`tmp_path`) + `PI1.07` (fake clock/mock) `[ ]`, `NumPy` (`05`/`PI3.05`) `[ ]`, `OpenCV + MediaPipe` `[ ]`.

---

## 2. Phase 1 Atoms Snapshot

- **`M00` (`M00.01`–`M00.14`):** `14/14 [x]` (`M%`)
- **`M01` (`M01.01`–`M01.24`):** `24/24 [x]` (`M%`)
- **`M02` (`M02.01`–`M02.21`):** `20/21 [x]`, `M02.21 [ ]` optional skipped (`M%`)
- **`M03` (`M03.01`–`M03.25`, `04_FastAPI...`):** `0/25 [ ]` — **BLOCKED** (by `CS_Pillars/PI1` Smoke Core)
- **`M04` (`M04.01`–`M04.27`, `05_Frontend...`):** `0/27 [ ]` — **BLOCKED** (by `M03`)

---

## 3. Open Items & Known Backlog

- **`M03` Unlock Gate:** Complete `PI1` Smoke Core (`test_cache.py` + `test_main.py`, `~1.5 h`) in `CS_Pillars/PI1_Testing_Pytest/`.
- **Other Pending Items:** `CPP-04` fixes (`p12`, `p02`, `p09`), confirm Flask folder depth before `M03`, HTML/CSS/JS diagnostic at `M04` start.

---

## 4. Decisions Log

- **Logged in `07_PROGRESS_LOG.md`:** D01–D15, D18–D40 (D16–D17 unused).
  - **D34 (2026-12-25):** Close Phase 2 (`80/80` theory verified); route SQL depth to `PI2` & NCERT CS/IP to `PI3`.
  - **D35–D39 (2026-12-25):** Split `M`/`EM`, establish unordered/date-free governance + 100% chunk weight rule, finalize `PI2`/`PI3`/`PI4` (`DSA`), and lock Mode D (`Option 1.1`).
  - **D40 (2026-12-25):** Promote Extra Milestones to **Phase 4 · CS Pillars (`CS_Pillars/`, repo `CS-Pillars`, IDs `PI1–PI4`)**, migrate `03_Testing_Pytest/` out of `Milestones/` into `CS_Pillars/PI1_Testing_Pytest/`, and enforce `<Pillar>/metadata/` vs `<Pillar>/notes/` split.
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
| `30` (migrated) | `PI1` (`pytest`) | `../CS_Pillars/PI1_Testing_Pytest/metadata/SESSION_STATE.md` | Moved to `CS_Pillars/` (`D40`) |
