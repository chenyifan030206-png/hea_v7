# Artifact protection check

## Created files
- `00_LINEAGE_CLOSURE_README.md`
- `01_SCORING_CONFIG_AUDIT.md`
- `02_CANDIDATE_SPACE_CONFIG_AUDIT.md`
- `03_BUILD_SCRIPT_FORMULA_TRACE.md`
- `04_SCORE_COLUMN_FORMULA_MAP.csv`
- `05_WEIGHT_TO_FINAL_SCORE_TRACE.csv`
- `06_LEGACY_DILUTION_C0_ALSI10MG_RISK_AUDIT.md`
- `07_CANDIDATE_SCORE_REPRODUCIBILITY_CHECK.md`
- `08_SAFE_METHODS_3_3_WORDING.md`
- `09_REMAINING_FORMULA_GAPS.md`
- `SOURCE_TRACE_MAP.csv`
- `run_lineage_closure_audit.py`

## Protected paths
- `dataset/` read-only / not modified by this audit
- `data/releases/` read-only / not modified by this audit
- `data/features/` read-only / not modified by this audit
- `reports/feature_optimized_mainline_final_innovation_seal/` read-only / not modified by this audit
- `reports/feature_optimized_mainline_v2_refreeze_completion/` read-only / not modified by this audit
- `models/` read-only / not modified by this audit
- `manuscript/latex/sections/` read-only / not modified by this audit

## Confirmation
- 未修改 dataset/data/features。
- 未修改 final innovation seal candidate artifacts。
- 未修改 v2 refreeze candidate artifacts。
- 未修改 model files。
- 未修改 manuscript sections。
- 未重跑 candidate screening，未改变 CAND ranking，未生成 figures。
