# 08_CLEANUP_PATCH_STATE_CHECK.md — Cleanup Patch v1 State Verification

## Check results

| Item | Expected | Actual | Status |
|---|---|---|---|
| `main_elsevier.tex` inputs `tables/table2_vc_shortlist` | line 170 | `\input{tables/table2_vc_shortlist}` | PASS |
| `table2_vc_shortlist.tex` exists | yes | EXISTS | PASS |
| `table2_cand_shortlist.tex` exists | no | DELETED | PASS |
| `04_results_discussion.tex` contains `Selection of validation compositions` | line 16 | `\subsection{Selection of validation compositions}` | PASS |
| All 12 section titles match VC title map | match | 12/12 match | PASS |
| `journal_macros.tex` uses `\vc` not `\cand` | `\vc` | `\newcommand{\vc}{VC}` | PASS |
| Active files have zero forbidden terms | 0 hits | 0 hits (verified in patch v1) | PASS |
| `01_introduction.tex` exists and unmodified | unchanged | Exists, unchanged since installation | PASS |
| `references.bib` unmodified | unchanged | Not touched since missing-ref repair | PASS |

## Verdict: Cleanup Patch v1 state is intact and verified.
