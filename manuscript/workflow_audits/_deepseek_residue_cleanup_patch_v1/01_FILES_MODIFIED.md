# 01_FILES_MODIFIED.md — Files Modified in Patch v1

## Files modified (7)

### 1. `manuscript/latex/sections/03_materials_methods.tex`
**4 subsection title edits:**

| Line | Before | After |
|---|---|---|
| 4 | `Data foundation and task-role design` | `Data foundation and task-role definition` |
| 8 | `Feature-optimized multi-task ML implementation` | `Feature-optimized surrogate modelling` |
| 12 | `Candidate-space construction and prioritization protocol` | `Validation-composition prioritization` |
| 16 | `Laser cladding and characterization` | `Laser-cladding validation and characterization` |

Labels also updated: `subsec:candidate-space-prioritization` → `subsec:validation-composition-prioritization`, etc.

### 2. `manuscript/latex/sections/04_results_discussion.tex`
**7 subsection title edits:**

| Line | Before | After |
|---|---|---|
| 4 | `Data adequacy and task-role support` | `Data readiness for task-role screening` |
| 8 | `Feature-optimized model performance` | `Screening performance of feature-optimized models` |
| 12 | `Descriptor interpretation and applicability evidence` | `Descriptor interpretation and applicability domain` |
| 16 | `Applicability-aware CAND discovery` | `Selection of validation compositions` |
| 20 | `Actual composition and phase constitution validation` | `Composition transfer and phase constitution` |
| 24 | `Mechanical response and strength--toughness validation` | `Mechanical response and crack resistance` |
| 28 | `Mechanism-informed design rule` | `Mechanistic interpretation and transferability criteria` |

All 7 labels also updated.

### 3. `manuscript/latex/tables/table2_vc_shortlist.tex` (NEW)
Renamed from `table2_cand_shortlist.tex`. Caption, label, and column headers cleaned. Placeholder rows only.

### 4. `manuscript/latex/tables/table2_cand_shortlist.tex` (DELETED)
Old file removed after rename.

### 5. `manuscript/latex/styles/journal_macros.tex`
- `\newcommand{\cand}{CAND}` → `\newcommand{\vc}{VC}`
- `\newcommand{\phasecompat}{phase-compatibility filter}` → `\newcommand{\phasecompat}{phase compatibility}`

### 6. `manuscript/latex/main_elsevier.tex`
- Line 170: `\input{tables/table2_cand_shortlist}` → `\input{tables/table2_vc_shortlist}`

### 7. `manuscript/latex/sections/02_collaborative_screening_framework.before_draft.tex`
- Added 4-line warning header at top of file
