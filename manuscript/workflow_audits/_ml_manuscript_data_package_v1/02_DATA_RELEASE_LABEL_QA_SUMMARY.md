# Data release 与 label QA 事实摘要

## 已找到的 release / QA 源
- `data/releases/performance_elong_good_cls.csv`
- `data/releases/performance_hv_high_cls.csv`
- `data/releases/performance_hv_regression.csv`
- `data/releases/performance_uts_high_cls.csv`
- `data/releases/performance_ys_high_cls.csv`
- `data/releases/phase_risk_internal.csv`
- `reports/audit/r1_phase_label_audit.csv`
- `reports/classification_threshold_qa.csv`
- `reports/performance_release_qa.csv`
- `reports/phase_label_cooccurrence.csv`
- `reports/phase_label_mapping.csv`
- `reports/phase_label_provenance.csv`
- `reports/release_quality_audit.md`
- `reports/split_balance_qa.csv`
- `reports/split_overlap_qa.csv`

## release QA 摘录
# Release quality audit

Performance QA:
- performance_hv_regression: rows=530, target=HV, exact_duplicates=0, fp1e-3 duplicate groups=66, fp1e-2 duplicate groups=70
- performance_hv_high_cls: rows=530, target=HV, exact_duplicates=0, fp1e-3 duplicate groups=66, fp1e-2 duplicate groups=70
- performance_ys_high_cls: rows=1067, target=YS, exact_duplicates=0, fp1e-3 duplicate groups=142, fp1e-2 duplicate groups=145
- performance_uts_high_cls: rows=538, target=UTS, exact_duplicates=0, fp1e-3 duplicate groups=81, fp1e-2 duplicate groups=83
- performance_elong_good_cls: rows=617, target=Elongation, exact_duplicates=0, fp1e-3 duplicate groups=88, fp1e-2 duplicate groups=88

Classification threshold QA:
- performance_hv_high_cls: threshold=586, positive_ratio=0.300, matches_expected=True
- performance_ys_high_cls: threshold=1170, positive_ratio=0.302, matches_expected=True
- performance_uts_high_cls: threshold=1344, positive_ratio=0.301, matches_expected=True
- performance_elong_good_cls: threshold=27.5, positive_ratio=0.501, matches_expected=True

Phase QA:
- total rows: 4957
- FCC_present: positive=2106, negative=2851, unknown=0
- BCC_present: positive=2465, negative=2492, unknown=0
- SS_present: positive=4090, negative=867, unknown=0
- SS_only: positive=2892, negative=2065, unknown=0
- IM_present: positive=1616, negative=3341, unknown=0
- AM_present: positive=198, negative=4759, unknown=0
- B2_present: positive=448, negative=2069, unknown=2440
- L12_present: positive=176, negative=2167, unknown=2614
- Laves_present: positive=207, negative=2210, unknown=2540
- Sigma_present: positive=64, negative=2245, unknown=2648
- Laves_or_sigma_present: positive=271, negative=2146, unknown=2540
- unknown_phase: positive=251, negative=4706, unknown=0
- unknown/NA handled separately: True
- B2 broad substring suspicious: False
- L12 confused with SS/BCC/FCC suspicious: False
- C14/C15 mapped to Laves only with context: True

Split QA:
- tasks: performance_elong_good_cls, performance_hv_high_cls, performance_hv_regression, performance_uts_high_cls, performance_ys_high_cls, phase_risk_internal
- exact row leakage: False
- DOI/reference and element-family overlap are reported in `reports/split_overlap_qa.csv`.

Guardrails:
- No bridge source file appears in performance releases.
- No NanoIndent source file appears in performance releases.
- No DFT/DISMA/prior source appears as a label source.
- No residual-based outlier deletion was performed.
- No model training has occurred.
- `dataset/` was not modified.


## label / threshold / split 相关文件
- `reports/audit/r1_label_threshold_audit.csv`
- `reports/audit/r1_phase_label_audit.csv`
- `reports/audit/r3_split_separation_audit.csv`
- `reports/bridge_transfer/bridge_label_coverage.csv`
- `reports/bridge_transfer/bridge_label_semantics_audit.csv`
- `reports/classification_threshold_qa.csv`
- `reports/deployment_ood_thresholds.csv`
- `reports/feature_optimized_mainline_v2/06_threshold_sensitivity.csv`
- `reports/phase_label_cooccurrence.csv`
- `reports/phase_label_mapping.csv`
- `reports/phase_label_provenance.csv`
- `reports/split_balance_qa.csv`
- `reports/split_overlap_qa.csv`
- `reports/track_b_split_summary.csv`

## 禁用数据排除状态
- 当前数据包未发现需要将 bridge / NanoIndent / DFT / DISMA / CALPHAD prior-only / trial-only 写入当前 ML 主线的证据。
- 上述内容若在历史或补充 artifact 中出现，只能按 forbidden/legacy 处理，不能作为当前主线 claim。
