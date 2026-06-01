# 05_TABLE_AND_CAPTION_RESIDUE_SCAN.md — Table and Caption Analysis

## Table 1: `table1_task_role_claim_boundary.tex`

**Status:** All-placeholder. No CAND/old-route residues in current text.

**Current state:**
- Caption: `\placeholder{Task-role and claim-boundary policy.}`
- Label: `tab:task-role-claim-boundary`
- All cells are `\placeholder{}`

**Target (from figure/table plan):** Table 1 — Task-role evidence map
- Columns: Task, Label / target, Evidence role, Main use, Boundary

**Action needed:** Fill placeholder content from framework plan Table 1 spec. No term cleanup needed — just content population.

**Severity:** LOW (placeholder only, no forbidden terms in current text)

---

## Table 2: `table2_cand_shortlist.tex`

**Status:** CAND-labeled placeholder. **Multiple residues.**

**Current state:**
- Caption: `\placeholder{CAND validation-priority shortlist.}`
- Label: `\label{tab:cand-shortlist}`
- Column headers: `Candidate & Nominal composition & Manuscript role & Validation use`
- All data cells: `\placeholder{}`

**Residues found:**
1. Filename: `table2_cand_shortlist.tex` — "cand" in name
2. Caption text: "CAND validation-priority shortlist" — forbidden term CAND
3. Label: `tab:cand-shortlist` — "cand" in label
4. Column header: "Candidate" — old-route column name

**Target (from figure/table plan):** Table 2 — Role-defined validation compositions
- Columns: VC ID, nominal at.% composition, validation role, evidence-line support, precipitation-readiness tag, chemistry-plausibility note, applicability-domain flag, validation objective

**Recommended replacement caption:** "Role-defined validation compositions."

**Recommended replacement label:** `\label{tab:vc-shortlist}`

**Recommended filename change:** Rename to `table2_vc_shortlist.tex` (requires updating `\input` in main_elsevier.tex)

**Severity:** HIGH

---

## Caption scan in section files

| File | Caption text | Issue |
|---|---|---|
| `02_collaborative_screening_framework.before_draft.tex` line 9 | `\placeholder{Caption for the multi-objective collaborative screening framework.}` | All-placeholder — no residue |
| `02_collaborative_screening_framework.tex` | No figure/table content | Only section title present |

No other caption-bearing files found in active sections.

---

## Figure reference scan

No `\ref{}` to old-route figures found in active section files. The `.before_draft.tex` references `fig:collaborative-screening-framework` which is a clean label.

---

## Summary

- Table 1: Placeholder only, no forbidden terms — LOW priority
- Table 2: 4 residues (filename, caption, label, column header) — HIGH priority
- Figure captions: No forbidden terms found in active files
