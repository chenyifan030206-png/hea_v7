# Quality check report

Date: 2026-07-20

## Set integrity

- `reports/candidate_grid.csv`: 75,885 rows and 75,885 unique candidate IDs.
- Frozen v2 score table at `dilution_level=0`: 75,885 rows.
- REP full ranking: 75,885 rows.
- Candidate ID sets agree exactly across all three sources.
- Active-text combined-window intersection: 29,111 rows.
- Separate virtual-alloy Pool A/B/C output: 14,726 rows.
- Virtual-pool overlap with frozen broad grid: 14,726 rows.
- Virtual-pool overlap with the 29,111 intersection: 14,725 rows; the one exception is the equiatomic configured baseline.

## Required outputs

- `CONSTRAINT_PROVENANCE_MATRIX.csv`: 20 rows; all required columns present.
- `SEVEN_VC_CONSTRAINT_STATUS.csv`: 7 rows; all seven VCs present.
- `SPACE_RELATIONSHIP_SUMMARY.csv`: set and overlap counts recorded.
- `S3_4_SOURCE_AUDIT_INVENTORY.csv`: 27 located candidate-space/S3.4/feedback-sensitivity files scanned in full text.
- `EXPERIMENTAL_ELIGIBILITY_MASK.csv`: absent by design because classification is B, not C.
- `WORDING_REPAIR_PROPOSAL.md`: present; active LaTeX remains unmodified.

## VC checks

- All seven VCs are members of the frozen 75,885-row space.
- VC-2, VC-3, VC-4, and VC-S1 pass the full diagnostic 29,111 window.
- VC-1 and VC-5 fail only the narrow Ni lower bound.
- VC-6 fails only the narrow Ni/(Al+Ti) upper bound.

## Integrity

- Protected hash rows compared before and after: 11.
- SHA-256 mismatches: 0.
- Active `03_materials_methods.tex` SHA-256 remained `91d47ed2f6dbed28e377e10d05e823ea7b6811f8ef12458110cd72be302aa1ae`.
- No model, candidate, score, rank, profile, VC, figure, experimental, or LaTeX artifact was modified.
- No build was run because this task made no LaTeX change.
