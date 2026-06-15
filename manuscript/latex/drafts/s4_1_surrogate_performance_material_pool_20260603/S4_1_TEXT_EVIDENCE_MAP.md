# S4.1 Text Evidence Map

## Paragraph 1: task-wise screening roles

- **Claim:** Surrogate models evaluated per task with task-specific primary metrics, not a single composite score.
- **Source:** `S4_1_METRIC_TABLE.csv`, `02_final_model_composition.csv`
- **Values:** 6 tasks, R² for regression, PR_AUC for classification, macro PR_AUC for phase-risk
- **Figure:** none (text self-contained)
- **Forbidden:** "best model", "global optimum"

## Paragraph 2: sealed metrics

- **Claim:** All frozen models achieve screening-adequate sealed metrics under 2-seed 3-fold OOF CV.
- **Source:** `02_final_model_composition.csv` (sealed_metric column)
- **Values:** R²=0.818 (HV reg), PR_AUC 0.870–0.950 (4 binary tasks), macro PR_AUC=0.858 (phase-risk)
- **Figure:** Fig.4A (recommended — sealed metric bar chart)
- **Forbidden:** "predicts coating hardness", "confirms alloy performance"

## Paragraph 3: model-family context

- **Claim:** Deconflicted benchmark comparison provides model-family context; frozen models are retained as protected downstream surrogates.
- **Source:** `DECONFLICTED_VERTICAL_FIG3_DATA.csv`, Fig.3
- **Figure:** Fig.3 (in S3.3, cross-referenced)
- **Forbidden:** "challenger models were selected", "HPO improved mainline"

## Paragraph 4: screening readiness → evidence-line responses

- **Claim:** Sealed model outputs are transferred to T1–T5 evidence-line construction per Section 3.4.
- **Source:** Section 3.4 text, T1–T5 definitions in Methods
- **Figure:** Fig.4B (recommended — task-to-evidence mapping)
- **Forbidden:** "experimental validation performed", "coating properties confirmed"
