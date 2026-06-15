# Method Chain Registry

## M1: Data Curation → Task Definition
1. Literature-derived HEA/MPEA records collected
2. Composition parsed to at_frac_* columns
3. Performance labels: HV (continuous), YS/UTS/EL (continuous + threshold binarization)
4. Phase labels: multilabel from phase_evidence_text
5. Six task releases generated at `data/releases/`
6. Evidence-line roles assigned (T1–T5)

## M2: Descriptor Construction
1. 180 active features: composition (50), physical (113), thermo (5), mechanism (6), context (6)
2. Feature group classification by naming convention
3. Task-level feature tables via active_feature_manifest.json

## M3: Feature Subset Optimization (O1–O5)
1. O1: Task-level feature table construction
2. O2: Spearman correlation pruning (τ=0.95)
3. O3: Spearman correlation pruning (τ=0.975)
4. O4: ExtraTrees importance-ranked selection
5. O5: GA-style multi-objective pilot search (EL-good)
6. Script: `scripts/feature_optimized_mainline_v2/run_fullsearch.py`

## M4: Benchmark Model Selection
1. Model pools defined per task type
2. 3-fold CV × 2 seeds, primary metric evaluation
3. Selection score: S = primary_mean − 0.15×σ_seeds + 0.02×(1/N_feat)
4. Script: `run_fullsearch.py`

## M5: Controlled Tuning Sensitivity
1. Fixed selected model family + optimized feature subset
2. Compare baseline config (tuning_candidate=0) vs tuned (tuning_candidate=1)
3. NOT HPO — no randomized search, no Optuna, no Bayesian optimization
4. Script: `04_tuning_results.csv`

## M6: OOF Diagnostics
1. 2-seed × 3-fold cross_val_predict
2. Per-sample OOF predictions saved
3. Metrics computed per task type (regression, binary, multilabel)
4. Script: `recompute_oof_predictions.py` (S4.1 diagnostic-only recomputation)

## M7: Candidate Prioritization
1. Virtual composition library: 75,885 candidates, 1 at.% step, ratio constraints
2. Frozen model predictions on candidates
3. Robust percentile normalization of raw scores
4. Pareto non-dominated sorting (4 objectives: T1–T4)
5. Reference-profile scalarization (5 profiles, 379,425 records)
6. VC selection: 7 role-defined validation compositions

## M8: Evidence-Line Construction
1. T1–T4 enter Pareto sorting
2. T5 retained as boundary evidence
3. Scores normalized before multi-objective comparison
