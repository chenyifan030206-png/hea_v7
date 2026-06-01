# Remaining tuning gaps

| gap | evidence | affected section | severity | blocks Methods 3.2 | blocks SI |
|---|---|---|---|---|---|
| missing final params | 04_tuning_results.csv does not preserve params_json or hyperparameter columns | Methods 3.2 | medium | no | yes |
| missing exact row-level search mapping | tuning_candidate index is saved, but candidate parameter mapping is only partially visible from script | Results 4.2 / SI | medium | no | yes |
| missing fold-level tuning protocol output | script indicates CV_SPLITS=3 and SEEDS, but 04_tuning_results does not preserve fold predictions | Methods 3.2 / SI | low | no | optional |
| phase-risk tuning boundary | phase_risk_internal is present in tuning results but final metric degraded and should remain conservative | Methods 3.2 / Results 4.2 | medium | no | yes |
