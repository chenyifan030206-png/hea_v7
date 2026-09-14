# Candidate source audit

## Located sources

- Generation entry point: `scripts/23_generate_candidates.py`.
- Implementation: `src/hea_v7/candidate_space.py`.
- Configuration: `configs/candidate_space.yaml`.
- Generated grid: `reports/candidate_grid.csv`.
- Frozen nominal task responses: `reports/feature_optimized_mainline_v2_refreeze_completion/03_v2_candidate_scores.csv`, filtered to `dilution_level=0`.
- T1--T5/Pareto/profile/domain summary: `reports/derived_rep_cand_v1/11_REP_CAND_FULL_RANKING.csv`.

The frozen response and REP tables join one-to-one for 75,885 candidate IDs.

## Verified generation behavior

- Screening-grid step: 1 at.%.
- Actual configured ranges: Fe 18--30, Co 15--28, Ni 20--38, Cr 10--24, Al 3--10, Ti 1--8 at.%.
- Actual ratio/process constraints: Al+Ti 4--14, Al/Ti 0.5--4.0, Ni/(Al+Ti) 2.0--7.0, Cr at least 10, Fe+Co+Ni+Cr at least 82 at.%.
- Three explicit baseline rows are inserted before the constrained grid; they may violate screening constraints.
- Final deduplicated row count: 75,885.

## Constraint conflict

The current manuscript text describes a narrower window: Fe 18--28, Co 15--25, Ni 24--36, Cr 14--24, Al 4--10, Ti 2--8, Al+Ti 6--14, Al/Ti 0.5--4.0, Ni/(Al+Ti) 2.0--5.0, and Fe+Co+Ni+Cr 86--94 at.%. Only 29,111 rows in the frozen 75,885-row grid satisfy all of those narrower conditions.

No candidate artifacts were regenerated or filtered in place. The AL-CAL1 audit therefore reports both a frozen-full-pool diagnostic and a documented-window sensitivity. This mismatch blocks a final AL-CAL1 lock until the project owner confirms which candidate-space definition governs the feedback route.

