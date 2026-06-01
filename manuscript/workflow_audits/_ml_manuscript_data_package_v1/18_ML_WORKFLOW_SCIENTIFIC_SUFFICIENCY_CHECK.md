# ML workflow scientific sufficiency checklist

## 1. data release is clean enough
- data found: yes
- evidence strength: moderate
- reason from artifacts: release QA artifact found
- risk if used in manuscript: 若超出 artifact 支撑，容易形成 claim-boundary 风险。

## 2. labels are defined enough
- data found: yes
- evidence strength: moderate
- reason from artifacts: label/threshold files found
- risk if used in manuscript: 若超出 artifact 支撑，容易形成 claim-boundary 风险。

## 3. task sample sizes are adequate
- data found: yes
- evidence strength: weak
- reason from artifacts: sample sizes not consistently present in extracted final artifacts
- risk if used in manuscript: 若超出 artifact 支撑，容易形成 claim-boundary 风险。

## 4. feature engineering is traceable
- data found: yes
- evidence strength: moderate
- reason from artifacts: feature manifest found
- risk if used in manuscript: 若超出 artifact 支撑，容易形成 claim-boundary 风险。

## 5. feature optimization is justified
- data found: yes
- evidence strength: moderate
- reason from artifacts: selected subset and performance synthesis found
- risk if used in manuscript: 若超出 artifact 支撑，容易形成 claim-boundary 风险。

## 6. benchmark is sufficient
- data found: yes
- evidence strength: moderate
- reason from artifacts: benchmark table found
- risk if used in manuscript: 若超出 artifact 支撑，容易形成 claim-boundary 风险。

## 7. final models outperform reasonable baselines
- data found: yes
- evidence strength: moderate
- reason from artifacts: needs benchmark comparison interpretation from artifact
- risk if used in manuscript: 若超出 artifact 支撑，容易形成 claim-boundary 风险。

## 8. final performance is sufficient for screening
- data found: yes
- evidence strength: moderate
- reason from artifacts: sealed metrics present but claim must remain screening-level
- risk if used in manuscript: 若超出 artifact 支撑，容易形成 claim-boundary 风险。

## 9. split/leakage control is documented
- data found: yes
- evidence strength: moderate
- reason from artifacts: leakage/split files found
- risk if used in manuscript: 若超出 artifact 支撑，容易形成 claim-boundary 风险。

## 10. OOF evidence is adequate
- data found: yes
- evidence strength: moderate
- reason from artifacts: OOF files found
- risk if used in manuscript: 若超出 artifact 支撑，容易形成 claim-boundary 风险。

## 11. OOD/calibration/uncertainty evidence is adequate
- data found: yes
- evidence strength: weak
- reason from artifacts: artifacts found but require detailed values review
- risk if used in manuscript: 若超出 artifact 支撑，容易形成 claim-boundary 风险。

## 12. SHAP is physically reasonable
- data found: yes
- evidence strength: moderate
- reason from artifacts: physics sanity audit found
- risk if used in manuscript: 若超出 artifact 支撑，容易形成 claim-boundary 风险。

## 13. nonphysical/leakage features are absent
- data found: yes
- evidence strength: moderate
- reason from artifacts: based on PHYSICS_SANITY_AUDIT wording
- risk if used in manuscript: 若超出 artifact 支撑，容易形成 claim-boundary 风险。

## 14. candidate-space construction is reproducible
- data found: yes
- evidence strength: weak
- reason from artifacts: candidate ranking/scores found, explicit construction constraints may be incomplete
- risk if used in manuscript: 若超出 artifact 支撑，容易形成 claim-boundary 风险。

## 15. scoring/ranking is traceable
- data found: yes
- evidence strength: moderate
- reason from artifacts: candidate score/ranking artifacts found
- risk if used in manuscript: 若超出 artifact 支撑，容易形成 claim-boundary 风险。

## 16. CAND shortlist is defensible as validation-priority, not optimum
- data found: yes
- evidence strength: moderate
- reason from artifacts: shortlist found; must preserve no-optimum boundary
- risk if used in manuscript: 若超出 artifact 支撑，容易形成 claim-boundary 风险。
