# Constraint classification report

## Classification

**B. manuscript-method wording defect**

## Evidence

1. `scripts/23_generate_candidates.py` delegates to `src/hea_v7/candidate_space.py`, which reads `configs/candidate_space.yaml` and generates a broad 1 at.% grid plus three configured baselines.
2. `reports/candidate_grid.csv`, the `dilution_level=0` slice of the frozen v2 score table, and the REP full ranking each contain the same 75,885 candidate IDs.
3. Their observed composition ranges agree with the broad generator, including baseline exceptions.
4. `configs/virtual_alloy_constraints.yaml` belongs to a separate Pool A/B/C generator. Its actual output is `reports/virtual_alloy_pool.csv` with 14,726 rows.
5. The 29,111 count is reproduced only by applying the active S3.4 combined element and ratio window to the already frozen 75,885 rows. No source generator or approved experimental gate produces a 29,111-row artifact.
6. The narrow combined window would exclude VC-1, VC-5, and VC-6 even though all seven VCs are confirmed members of the frozen space and ranking artifacts.

## Rejected classifications

- **A rejected:** the generation implementation and all frozen candidate artifacts agree; no implementation defect was found.
- **C rejected:** no approved experimental-eligibility policy defines the 29,111 rows. Treating it as such would introduce a new gate retrospectively.
- **D rejected:** the source path, row counts, overlaps, and VC consequences are reproducible from existing files.

## Mainline consequence

No frozen candidate rerun is required if S3.4 is repaired to describe the actual broad generator. If the project owner instead decides that the narrow window must define the computational mainline, that would require explicit approval for a protected candidate/Pareto/profile rerun and cannot be performed as a wording repair.

## Feedback-route consequence

VC-5 and VC-6 may continue as the fixed experimental anchors because the 29,111 rows are not a valid hard eligibility mask. AL-CAL1 remains blocked pending user approval of the wording repair and an explicit future feedback-route eligibility policy, in addition to its existing scenario-disagreement and experimental-readiness gates.

