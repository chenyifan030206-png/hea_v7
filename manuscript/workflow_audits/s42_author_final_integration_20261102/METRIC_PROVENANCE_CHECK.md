# Existing-source reconciliation; scientific clearance NOT granted

## Evidence levels
1. Active formal PNGs and captions are unchanged. Text matches their displayed figures; this alone does not validate the evaluation protocol.
2. Existing per-sample OOF CSVs, labels and seeds were read, grouped and checked locally. This audit performs arithmetic/metric verification on existing predictions only: no model load, fitting, SHAP, feature rebuild, new inference or screening.
3. Historical plotting/recompute scripts were READ, never executed or imported. The historical `recompute_oof_predictions.py` contains cross-validation fitting logic; its derived diagnostic outputs cannot automatically be equated to metrics originally stored with the frozen selected models.

## Figure5: mixed evaluation layers
`FIG5A_FEATURE_GAIN_ONLY_V7_SOURCE.csv` supplies six endpoints/counts; `FIG5_PLOTTING_LAYER_METRICS_FULL.csv` identifies FS0 as benchmark and optimized as final_oof. `scripts/plot_fig5a_aligned.py` hardcodes full FS0 values .787160/.931155/.832736/.826692/.834211/.924000 and final endpoints .811363/.943145/.866133/.860434/.852259/.931596. The later stacked/v7 layer rounds FS0 before subtraction (.787/.931/.833/.827/.834/.924). Therefore UTS displayed gain .033 follows its plotting-layer subtraction (.860434-.827=.033434), whereas full-precision endpoint subtraction is .033742, rounding to .034. Not a protected-results mutation; report the rounding distinction.

The phase same-protocol rerun CSV supplies FS0 micro .9241494875/.9237754843, and its paired optimized micro .9251040899/.9245397413, not .931596. Thus the present Fig5 after value is taken from a separate seed-averaged final diagnostic layer. Also the rerun CSV labels feature_count148 for its FS0 entries whereas the plotting layer labels179. A same-protocol paired feature-selection gain is NOT established by the existing stacked graph. AUTHOR_SCIENCE_DECISION_PENDING; preserve approved text and images.

## Legacy sealed / benchmark / final diagnostic values
`_ml_manuscript_data_package_v1/06_FEATURE_OPTIMIZATION_BEFORE_AFTER_PERFORMANCE.csv` and its referenced sealed tables contain HV .8180, HV-high .9495, YS .8954, UTS .8698, EL .8707, phase macro .8585. Existing diagnostic summary separately lists per-seed benchmark mean HV .795508/HV-high .938112/YS .858942/UTS .842728/EL .844708/phase macro .707437. These are distinct provenance layers, not interchangeable approximations.

Existing final prediction CSVs contain two seeds20260509/20260510; averaging predictions/scores by sample and then computing the metric reproduces current Fig6 HV R2 .8113632504, MAE59.51695, RMSE92.37873, Spearman .9069975; HV-high AP .94314534; YS .86613282; UTS .86043367; EL .85225886; phase micro .9315955223. See numeric CSV for counts/threshold metrics. No frozen file was changed.

## Figure6(d): confirmed macro calculation omission
`plot_corrected_two.py` lines205–212 and `plot_per_task_figures_final.py` lines336–343 iterate table labels and filter predictions using exact strings. Table label `unknown_phase_present` does not match prediction label `unknown_phase`. This leaves an empty group and the guard skips it. Averaging the remaining EIGHT APs yields .7517603264 -> displayed .752; this is not the all-nine-label macro. Normalizing that label in the audit only yields all-nine macro .7134898194. Author .932-.752=.180 remains unchanged per explicit instruction, but is NOT scientifically cleared; the nine-label difference would be about .218106, requiring author approval before changing paper/figure.

Displayed label bars use mean PER-SEED APs, whereas the micro/macro annotations use AP AFTER score averaging. The mean of the nine displayed bars is .7074375556; it is a third aggregation, not the figure macro. Label-wise table actual bar values (SS .977338/FCC .969482/BCC .963215/IM .818234/L12 .719989/B2 .665518/Laves .578097/Sigma .268951/unknown .406114) match the author text after rounding.

## Figure6(d): prevalence denominator conflict
Per-label prediction groups each have4957 records. They recover Fig4c positive counts SS4090/BCC2465/FCC2106/IM1616/B2448/Laves207/L12176/Sigma64/unknown251. The labelwise table used for Fig6 has different prevalences for eight labels (e.g. SS .192857 vs actual .8250958; FCC .742857 vs .4248537; B2 .257143 vs .0903772). Its denominator/version is not documented. This is NOT explainable by label order alone; do not assume the table is the same release. Unknown differs by .000635, below the reporting tolerance but still not an exact prevalence. Exact values and hashes in PHASE_LABEL_DENOMINATOR_CHECK.csv/SOURCE_TRACE_MAP.csv. Class-frequency colors and prevalence-vs-AP interpretation need author review.

## Boundaries
Panel b1=UTS, b2=YS confirmed; prose lists YS before UTS and the corresponding values are correctly paired. Binary counts reproduce: HV TP130/159; EL FP79/308=25.64935%, Brier .14900448. No assertion that cross-validation provides independent experimental validation; no direct mechanism proof inferred. All source inconsistencies remain explicit rather than repaired through retraining or figure replacement.
