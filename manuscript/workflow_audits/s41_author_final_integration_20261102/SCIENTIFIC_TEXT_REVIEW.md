# Scientific decisions retained for the author

Status: SOURCE_INTEGRATED / PDF_COMPILED; AUTHOR_SCIENCE_DECISION_PENDING.

## Closing interpretability claim
EXACT_CLAIM: “并评估各项任务数据集的数值特征，合理确定了阈值，提高模型的专注度和可解释性。”

SUPPORT_STATUS: INSUFFICIENT_FOR_COMPARATIVE_INTERPRETABILITY_GAIN. Section3.1 defines the task thresholds. Section4.2 reports feature-subset OOF comparisons, not an ablation of label thresholds or an interpretability metric. Section4.3 offers post-hoc SHAP attribution, not a before/after test showing that the threshold choices improved interpretability. The Figure4 distributions alone cannot establish such a gain. No training, SHAP computation or metric creation was performed.

RECOMMENDED_MINIMAL_CHANGE (NOT APPLIED): replace only “提高模型的专注度和可解释性” with “明确了各任务的预测目标和筛选作用”. The author-approved original sentence remains verbatim in the formal source and actual PDF.

## Phase precedent scope
He2025 concerns refractory BCC/FCC dual solid solutions; Zhao2024 provides phase maps distinguishing solid solutions, intermetallics and FCC/BCC categories. They support a phase-selection method precedent. They do not directly establish the exact Fe–Co–Ni–Cr–Al–Ti ordered-phase competition asserted by the final sentence in paragraph4. Suggested review-only refinement: cite these sources after a general phase-selection statement and retain the specific task-role inference as this project's own bounded interpretation. No sentence or citation was silently changed.

## Nominal composition count definition
The submitted 377/238/2563 values are reproduced by exact distinct rows across ALL release at_frac_* columns, without rounding or tolerance. Canonical-formula counts for HV/UTS/phase are 377/238/1670; phase fingerprints at 1e-3 give1588. Thus2563 is an exact released-vector count, sensitive to floating precision, not a tolerance-deduplicated chemical identity count. The six-axis projected/rounded counts used in the old figure audit are another definition and must not be substituted. Author wording and numbers remain unchanged; define the counting rule before final scientific sign-off.

## Figure4a version
Current local fig4.png SHA256 ae7c8a3c7b6148e145357673687bb0a80a7df2bd30cbd3f7c5417898137e1792 differs from the older audited image c19a94beb6b19e277ca6c3e74f266dfb6d8582bd5ef63f266dac4f5de2955889. It predates this task and contains six task legend entries and visible colored summary tracks. Therefore the historical missing-EL plot bug must not be falsely declared present or fixed in this newer image. The corresponding new generator/manifest was not found. FIG4A_SOURCE_PROVENANCE_PENDING: verify per-task membership, normalization and Q25–Q75 values from its actual generator before scientific sign-off. No formal image replacement or pixel edit was performed.

## Layout decision
Actual Figure4 is physical p18 after first reference on p10. Figure5/6 are p19/p20, Table3/4 p9. One new Float-too-large warning is3.68805pt; two output vbox warnings are5.6866pt. The full figure and caption remain visible, but the delayed float queue and sparse p19/p23 are material reading defects. Task instructions explicitly reserve image/float changes for separate approval. Suggested wrapper-only future correction: retain width=\textwidth, add a bounded total height with keepaspectratio and compare actual float placement; tune from measured caption height, not negative spacing. NOT APPLIED. Do not describe this build as layout-cleared.

## Remaining access/metric gates
Li2023 JAC and Zhao2024 RSC full texts were not retrieved. Their official publisher abstracts were checked; grade ABSTRACT_CONFIRMED, not FULLTEXT_CONFIRMED. JAC official2025 JIF remains PENDING; no value was invented. Six Nature-family full-text sources were read. SmallDataMaterialsML2023 is a review and Borg2020 a data descriptor, accurately labeled rather than misrepresented as ordinary experimental articles.
