# 06_CLEANUP_ORDER_AND_PATCH_PLAN.md — Ordered Cleanup Plan

## Principle

Structural items before body text. Active files before archives. User-confirmed changes before automatic patches.

---

## Phase 1: Section titles (structural frame) — 12 edits across 3 files

### Step 1.1: Section 2 title
**File:** `manuscript/latex/sections/02_collaborative_screening_framework.tex` line 1
**Change:** `\section{多目标协同筛选框架}` → `\section{Multi-objective collaborative screening framework}`
**Type:** AUTO (title map match confirmed)
**Rationale:** Establishes English title consistent with VC title map. Chinese draft can be retained as comment if needed.

### Step 1.2: Section 3 subsection titles (4 edits)
**File:** `manuscript/latex/sections/03_materials_methods.tex`
| Line | Current | Target |
|---|---|---|
| 4 | `Data foundation and task-role design` | `Data foundation and task-role definition` |
| 8 | `Feature-optimized multi-task ML implementation` | `Feature-optimized surrogate modelling` |
| 12 | `Candidate-space construction and prioritization protocol` | `Validation-composition prioritization` |
| 16 | `Laser cladding and characterization` | `Laser-cladding validation and characterization` |
**Type:** AUTO (title map match confirmed) — except line 12 which removes "candidate-space" wording (USER CONFIRM recommended)

### Step 1.3: Section 4 subsection titles (7 edits)
**File:** `manuscript/latex/sections/04_results_discussion.tex`
| Line | Current | Target |
|---|---|---|
| 4 | `Data adequacy and task-role support` | `Data readiness for task-role screening` |
| 8 | `Feature-optimized model performance` | `Screening performance of feature-optimized models` |
| 12 | `Descriptor interpretation and applicability evidence` | `Descriptor interpretation and applicability domain` |
| 16 | `Applicability-aware CAND discovery` | `Selection of validation compositions` |
| 20 | `Actual composition and phase constitution validation` | `Composition transfer and phase constitution` |
| 24 | `Mechanical response and strength--toughness validation` | `Mechanical response and crack resistance` |
| 28 | `Mechanism-informed design rule` | `Mechanistic interpretation and transferability criteria` |
**Type:** Line 16 is CRITICAL (forbidden term) — requires USER CONFIRM. Others AUTO.

---

## Phase 2: Table 2 replacement — 1 file, multiple edits

### Step 2.1: Rename file (optional but recommended)
**File:** `manuscript/latex/tables/table2_cand_shortlist.tex` → `table2_vc_shortlist.tex`
**Type:** USER CONFIRM (requires updating `\input` in main_elsevier.tex line 170)

### Step 2.2: Replace caption
**Change:** `\caption{\placeholder{CAND validation-priority shortlist.}}` → `\caption{Role-defined validation compositions.}`
**Type:** AUTO

### Step 2.3: Replace label
**Change:** `\label{tab:cand-shortlist}` → `\label{tab:vc-shortlist}`
**Type:** AUTO

### Step 2.4: Replace column headers
**Change:** `Candidate & Nominal composition & Manuscript role & Validation use` → `VC ID & Nominal at.\% composition & Validation role & Evidence-line support`
**Type:** AUTO

### Step 2.5: Replace data placeholder
**Change:** `\placeholder{CAND ID}` → `\placeholder{VC ID}`
**Type:** AUTO

---

## Phase 3: Macro cleanup — 1 file, 2 edits

### Step 3.1: Replace `\cand` macro
**File:** `manuscript/latex/styles/journal_macros.tex` line 3
**Change:** `\newcommand{\cand}{CAND}` → `\newcommand{\vc}{VC}`
**Type:** USER CONFIRM (need to verify no active file uses `\cand{}` before changing)

### Step 3.2: Tidy `\phasecompat` macro
**File:** `manuscript/latex/styles/journal_macros.tex` line 7
**Change:** `\newcommand{\phasecompat}{phase-compatibility filter}` → `\newcommand{\phasecompat}{phase compatibility}`
**Type:** AUTO (removes "filter" — planning language)

---

## Phase 4: Main file `\input` updates — 1 file, 1 edit

### Step 4.1: Update table2 input (if filename changed)
**File:** `manuscript/latex/main_elsevier.tex` line 170
**Change:** `\input{tables/table2_cand_shortlist}` → `\input{tables/table2_vc_shortlist}`
**Type:** CONDITIONAL on Step 2.1

---

## Phase 5: Update handoff log

### Step 5.1: Add cleanup completion bullet
**File:** `manuscript/PROJECT_HANDOFF_LOG.md`
**Change:** Add recent action log bullet
**Type:** AUTO

---

## Items explicitly NOT cleaned in this phase

1. `02_collaborative_screening_framework.before_draft.tex` — archived draft, not active
2. `00_full_manuscript_logic_plan.tex` — planning file, not manuscript prose
3. `02_collaborative_screening_framework.before_chinese.tex` — duplicate of active file
4. Introduction (`01_introduction.tex`) — confirmed clean

---

## Summary of edits

| Phase | Files | Edits | Risk |
|---|---|---|---|
| Phase 1: Section titles | 3 | 12 | Low (structural only) |
| Phase 2: Table 2 | 1+1 | 5 | Medium (involves file rename) |
| Phase 3: Macros | 1 | 2 | Medium (macro may be used elsewhere) |
| Phase 4: Main file | 1 | 1 | Low (conditional) |
| Phase 5: Handoff log | 1 | 1 | Low |
| **Total** | **6-7** | **21** | |
