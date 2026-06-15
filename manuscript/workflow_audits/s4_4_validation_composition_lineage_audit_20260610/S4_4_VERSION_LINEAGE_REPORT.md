# S4.4 Validation Composition Version Lineage Report
## 2026-06-10

### 1. Files and directories searched

- `manuscript/latex/sections/01_introduction.tex`
- `manuscript/latex/sections/03_materials_methods.tex` (S3.4)
- `manuscript/latex/sections/04_results_discussion.tex` (S4.4 placeholder)
- `manuscript/latex/planning/final_manuscript_framework_vc_mainline.md`
- `manuscript/latex/figures/fig1/fig1_framework.tex`
- `manuscript/latex/tables/table2_vc_shortlist.tex`
- `manuscript/PROJECT_HANDOFF_LOG.md`
- `reports/derived_rep_cand_v1/11_REP_CAND_FULL_RANKING.csv`
- `reports/derived_rep_cand_v1/12_REP_CAND_SHORTLIST.csv`
- `reports/derived_rep_cand_v1/09_REFERENCE_PROFILE_SCALARIZATION.csv`
- `reports/derived_rep_cand_v1/08_PARETO_FRONT_ASSIGNMENT.csv`
- `manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/`
- `manuscript/workflow_audits/_rep_cand_v1_1_mainline_readiness/`
- `manuscript/workflow_audits/_rep_cand_v1_2_l12_strike_generalization_fallback/`
- `manuscript/workflow_audits/_ml_workflow_fact_extraction_v1/`
- `manuscript/workflow_audits/s4_3_t5_applicability_domain_completion_20260610/`
- `manuscript/material_pool_repository/snapshot_20260608/`

### 2. All candidate/VC/REP source files found

| File | Type | Timestamp | Contains |
|---|---|---|---|
| `final_manuscript_framework_vc_mainline.md` | Planning | 2026-05 | **7 VC** with compositions and roles |
| `03_materials_methods.tex` (S3.4) | Manuscript | 2026-06 | **VC-1 to VC-6, VC-S1** |
| `01_introduction.tex` | Manuscript | 2026-05 | "validation compositions" (generic) |
| `fig1_framework.tex` | Fig.1 wrapper | 2026-05 | "role-defined validation compositions" |
| `12_REP_CAND_SHORTLIST.csv` | REP-CAND audit | ~2026-06 | **10 REP** (REP_01–REP_10) |
| `11_REP_CAND_FULL_RANKING.csv` | REP-CAND audit | ~2026-06 | 75,885 candidates with T1-T5 + OOD |
| `03_FINAL_MANUSCRIPT_CANDIDATE_TABLE.csv` | REP readiness | ~2026-06 | REP with L1₂ readiness tags |
| `S4_3_T5_VC_DOMAIN_TABLE.csv` | T5 audit | 2026-06-10 | 10 REP with T5/OOD — derived from REP-CAND |

### 3. Version lineage table

| Evidence source | 7 VC? | 10 REP? | Mainline relevance |
|---|---|---|---|
| Framework planning document | **YES** — explicit VC-1..VC-S1 table | No | **DEFINES manuscript mainline** |
| Methods 3.4 (S3.4) | **YES** — line 162 explicitly names VC-1..VC-S1 and 7 roles | No | **BINDING manuscript text** |
| Introduction | "validation compositions" (generic) | No | Consistent with 7 VC |
| Fig.1 wrapper | "role-defined validation compositions" (generic) | No | Consistent with 7 VC |
| Table 2 (VC shortlist) | Placeholder only | No | To be filled |
| S4.4 placeholder | Placeholder only | No | To be written |
| Experimental planning (S3.5) | VC-2/3/4 → L1₂; VC-1/5/6 → transferability | No | Consistent with 7 VC |
| REP-CAND shortlist (12_REP_CAND_SHORTLIST) | Indirectly — all 7 VC are subsets | **YES** | Derived representative set for T5 audit |
| T5 VC domain table | Indirectly — same 7 VC compositions | **YES** — uses REP naming | T5 audit artifact from same REP-CAND source |
| 03_FINAL_MANUSCRIPT_CANDIDATE_TABLE | Indirectly | **YES** — REP naming | Readiness audit, not manuscript text |
| PROJECT_HANDOFF_LOG | "7 role-defined validation compositions" | REP-CAND mentioned as "derived" | 7 VC are protected |

### 4. Evidence for 7 VC mainline

**Strong evidence:**

1. **Methods 3.4 explicitly defines 7 VC** (line 162 of `03_materials_methods.tex`):
   "最终验证集由 Pareto rank、profile-wise response 和 applicability-boundary evidence 共同确定，包括 VC-1 至 VC-6 以及 VC-S1。"

2. **Framework planning document** (`final_manuscript_framework_vc_mainline.md`, line 179-185) contains the definitive VC table with compositions and roles.

3. **PROJECT_HANDOFF_LOG** marks VC compositions as protected (registry R045).

4. **All experimental planning** (S3.5 laser-cladding) references VC-2/VC-3/VC-4 → L1₂-targeted and VC-1/VC-5/VC-6 → transferability validation.

5. **No existing manuscript section** uses REP naming (REP_01..REP_10).

### 5. Evidence for 10 REP mainline

**Weak/indirect evidence only:**

1. The 10 REP exist in `reports/derived_rep_cand_v1/` — a DERIVED audit package (note the `derived` prefix).
2. The T5 applicability domain source package (2026-06-10) used REP naming for convenience during T5 audit — this was an audit table, not a mainline manuscript commitment.
3. The 10 REP include all 7 VC as a subset (mapping below) plus 3 reserve candidates.
4. **No record exists stating "10 REP replaces 7 VC".**
5. **No manuscript section text** has been changed to use REP naming.
6. **No figure caption** uses REP naming.

### 6. 7-VC to 10-REP mapping

| VC ID | Composition | REP ID | REP Role | Candidate ID |
|---|---|---|---|---|
| VC-1 | Fe25Co19Ni23Cr23Al4Ti6 | REP_01 | REP-primary | CAND_46825 |
| VC-2 | Fe18Co15Ni29Cr24Al7Ti7 | REP_07 | REP-current-confirmation | CAND_00002 |
| VC-3 | Fe22Co15Ni35Cr18Al5Ti5 | REP_05 | REP-boundary | CAND_25895 |
| VC-4 | Fe22Co21Ni32Cr16Al4Ti5 | REP_04 | REP-phase-safe | CAND_28842 |
| VC-5 | Fe24Co20Ni23Cr23Al4Ti6 | REP_02 | REP-near-neighbor | CAND_41073 |
| VC-6 | Fe20Co16Ni34Cr24Al4Ti2 | REP_03 | REP-ductility-safe | CAND_13154 |
| VC-S1 | Fe19Co16Ni28Cr23Al6Ti8 | REP_06 | REP-center | CAND_06516 |
| (extra) | Fe19Co16Ni33Cr20Al4Ti8 | REP_08 | REP-reserve | CAND_06636 |
| (extra) | Fe25Co17Ni27Cr18Al5Ti8 | REP_09 | REP-reserve | CAND_45850 |
| (extra) | Fe21Co19Ni27Cr24Al4Ti5 | REP_10 | REP-reserve | CAND_20891 |

The 10 REP are the 7 VC plus 3 reserve candidates. REP naming was used in derived T5 audits. The manuscript mainline uses VC naming.

### 7. Final recommendation: USE_7_VC_MAINLINE

**Justification:**
- Methods 3.4 text explicitly commits to 7 VC
- Framework planning document defines 7 VC as the manuscript mainline
- All 10 REP are already in the candidate ranking table (75,885 rows) — the 7 VC subset can be directly extracted
- REP_08/09/10 are reserve candidates that can be mentioned in SI or discussed as boundary exploration in S4.4 text
- No evidence of a formal mainline replacement
- 10 REP were generated as a T5 applicability-domain audit artifact

### 8. Action items for S4.4 text

When writing S4.4, the manuscript should:
1. Use VC-1 to VC-6 and VC-S1 as primary validation compositions
2. Reference the REP rankings as internal verification only — do not replace VC naming
3. Optionally mention that 3 reserve candidates (REP_08/09/10) were evaluated but VC-1..VC-S1 are the mainline validation set
4. Ensure Table 3 uses VC naming consistent with Methods 3.4

### Status: LINEAGE RESOLVED → USE_7_VC_MAINLINE
