# §4.1 exemplar quantified; §4.2 figure/argument evidence map (2026-11-02)

## Reproducible style comparison
Text counted from PR25 sections/04_results_discussion.tex, excluding subsection headers, labels and figure input.

| Measure | Approved 4.1 | Unedited 4.2 |
|---|---:|---:|
| Body paragraphs | 5 | 7 |
| TeX body characters | 2062 | 4590 |
| Chinese ideographic characters | 1206 | 1204 |
| English-like terms (regex words, incl. TeX keys) | 57 | 247 |
| Citation groups | 4 | 4 |
| Figure references | 5 | 8 |

English-term count is ~4.33 times higher in §4.2 although Chinese character count is almost unchanged. These are editorial diagnostics, **not** journal thresholds or fabricated AI-writing percentages.

§4.1 effective argument: data differences and Figure4 intro → PCP composition overlap/coverage contrast → distribution and class thresholds → multilabel phase and rare-class support → narrow bridge to OOF evaluation. §4.2 should follow a distinct but analogous narrative: Figure5 feature efficiency → Figure6 observed task-level errors → T1-T4 use and realistic limits → Figure7 SHAP question. Avoid six equally long metric reports.

## Figure5: source wrapper and SVG verified
Panel: single-column horizontal stacked bars, FS0 and gain, 0.75–0.95 displayed metric axis; visible changes should be compared as absolute deltas, not misleading bar-length ratios.

| Task | descriptors (all→kept) | primary metric before→after | Δ |
|---|---|---|---:|
| HV regression | 180→50 | R2 0.787→0.811 | +0.024 |
| HV-high | 180→120 | PR-AUC 0.931→0.943 | +0.012 |
| YS-high | 180→135 | PR-AUC 0.833→0.866 | +0.033 |
| UTS-high | 180→137 | PR-AUC 0.827→0.860 | +0.033 |
| EL-good | 180→62 | PR-AUC 0.834→0.852 | +0.018 |
| phase-risk | 179→148 | micro PR-AUC 0.924→0.932 | +0.008 |

These are extracted from currently active §4.2 plus Figure5 SVG annotations. Because R2 and PR-AUC are different metrics, do not rank all six tasks by raw metric size.

## Figure6: original panel SVG annotations actually inspected
a1: HV regression parity and residual, R2=0.811; MAE=59.5 HV; RMSE=92.4 HV; Spearman rho=0.907.
a2: HV-high PR-AUC=0.943; precision=0.903; recall=0.818; TP=130/159 at 0.5 threshold.
b1/b2: UTS-high PR-AUC=0.860; P=0.834; R=0.778. YS-high PR-AUC=0.866; P=0.811; R=0.773.
c: EL-good PR-AUC=0.852; P=0.761; R=0.816; Brier=0.149; false positives 79/308=25.65% of negative records.
d: phase-risk micro PR-AUC=0.932; **macro PR-AUC=0.752**, 0.180 lower. Label PR-AUC: SS .977, FCC .969, BCC .963, IM .818, L12 .720, B2 .666, Laves .578, unknown .406, Sigma .269.

## Proposed paragraph path
1. From §4.1 task distributions to Fig5 and Fig6 evaluation.
2. Fig5 macro pattern, then two major improvements (YS/UTS +.033), HV 180→50, phase 179→148.
3. Figure6(a1,a2): continuous regression, tail error and threshold-classifier complementarity → T1.
4. Figure6(b1,b2): YS/UTS precision-recall tradeoff → T2.
5. Figure6(c): EL false positives, label ambiguity and Brier → independent T3.
6. Figure6(d): micro vs macro and rare labels; cite direct HEA phase-imbalance paper → T4.
7. Bridge to subsequent task-wise descriptor attribution (SHAP), preserving model-vs-mechanism boundary.

## Auditable scientific questions for Codex
- Legacy data-package table 06_FEATURE_OPTIMIZATION_BEFORE_AFTER_PERFORMANCE.csv lists other sealed metrics, e.g. HV after 0.818 and HV-high after 0.949. Figure5/6 active show 0.811/0.943. Determine source/validation/figure version differences without retraining or replacing values.
- Check Figure6 phase-label prevalence panel against actual frozen release dataset and OOF class mapping; SVG label ordering and denominators may differ from Figure4c.
- Confirm Figure5 FS0 and optimized OOF metrics are comparable under same data split/validation protocol, and feature-selection scope is described accurately; do not infer statistical significance solely from positive deltas.
- Figure6 a1 residual sign convention must be checked before attributing high-HV deviations as underprediction.
- External literature does not prove actual high-entropy laser-clad microstructures; no SHAP-as-causality or confidence-as-elongation claim.
