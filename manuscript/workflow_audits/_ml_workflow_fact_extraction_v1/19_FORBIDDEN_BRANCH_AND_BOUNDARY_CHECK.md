# Forbidden Branch And Boundary Check

| item | found in current mainline? | source evidence | handling rule |
|---|---|---|---|
| old final_v3 | uncertain / legacy references only | audit boundary files | 不作为当前 mainline |
| old C0/C1/C2/C3/R1 candidates | yes in experiment route files, not current final innovation CAND artifacts | `reports/final_experimental_shortlist_v3.csv`; `reports/single_track_experiment_plan.md` | 标为 legacy/current mismatch；不可混入当前 CAND 主线 |
| bridge | not in final innovation artifacts checked | global claim boundary | 不作为 mainline evidence |
| NanoIndent | yes as optional in characterization matrix | `reports/characterization_test_matrix.md` | not bulk HV replacement；当前主线禁用 |
| DFT/OQMD/AFLOW | not found in current mainline artifacts checked | global claim boundary | 禁用为 mainline evidence |
| DISMA | not found in current mainline artifacts checked | global claim boundary | 禁用 |
| CALPHAD prior-only | not found in current mainline artifacts checked | global claim boundary | 禁用为 mainline evidence |
| trial-only data | not found in current mainline artifacts checked | global claim boundary | 禁用 |
| corrosion/wear current mainline | optional only in characterization matrix | `reports/characterization_test_matrix.md` | future/optional，不作当前主线 |
| optimum/global/best alloy | `not_optimum` appears in candidate warning labels | `05_candidate_shortlist.csv` | 写 validation-priority CAND |
| phase fraction prediction | forbidden in audit boundary | claim boundary files | 写 phase constitution / phase-compatibility support |
| SHAP mechanism proof | forbidden; SHAP metadata/audit support model-behavior only | `PHYSICS_SANITY_AUDIT.md` | 写 descriptor-level model behavior |
| L1_2 proof | forbidden before TEM; characterization matrix requires nanoscale evidence | `reports/characterization_test_matrix.md` | 写 TEM-based L1_2 verification target |
| nominal equals actual coating composition | explicitly contradicted | `reports/powder_weighing_instruction.md`; `reports/al-si10mg_dilution_measurement_plan.md` | actual composition requires EDS/EPMA |
