# S4.4 Validation Set Decision: USE_7_VC_MAINLINE
## 2026-06-10

### Decision: USE_7_VC_MAINLINE

The manuscript shall continue using 7 validation compositions (VC-1 to VC-6 and VC-S1) as the primary validation set for S4.4 and all downstream sections.

### Evidence Summary

1. **Methods 3.4 (03_materials_methods.tex, line 162)** explicitly commits to 7 VC with named roles.
2. **Framework planning document** (`final_manuscript_framework_vc_mainline.md`) defines the authoritative 7-VC table.
3. **All experimental planning** (S3.5) references 7-VC role groupings (L1₂-targeted vs. transferability).
4. **No manuscript section** uses REP_01–REP_10 naming.
5. **10 REP are a superset** of 7 VC (7 VC + 3 reserves), derived from the REP-CAND collaborative screening audit package.
6. **No "10 REP replaces 7 VC"** record exists anywhere in the project.

### 10 REP Status

The 10 REP (REP_01–REP_10) from `reports/derived_rep_cand_v1/` are classified as:
- **Derived representative set** for T5 applicability-domain audit purposes
- **NOT** a mainline replacement
- The 3 extra candidates (REP_08/09/10, = reserve) can be referenced in S4.4 text or SI as additional context

### Impact on Manuscript

No changes required. The manuscript already uses 7 VC consistently:
- Methods 3.4: VC-1 to VC-S1 ✓
- Framework planning: 7 VC table ✓
- S4.4 placeholder: Ready for 7-VC content ✓

### VC Data Availability

All 7 VC are fully traceable:
- Compositions: confirmed from framework planning document + Methods 3.4
- Candidate IDs: mapped to CAND_* IDs in 11_REP_CAND_FULL_RANKING.csv
- T1-T5 scores: extracted read-only from existing ranking table
- OOD status: extracted read-only (2 near_domain, 5 out_of_domain)
- Pareto ranks: extracted read-only (5 rank 0, 2 rank 1)
- Profiles: extracted read-only

### Status: DECIDED — USE_7_VC_MAINLINE
