---
name: hea-v7-results-discussion-writing
description: HEA_v7 MSEA-oriented Results and Discussion authoring and scientific evidence audit. Use for Sections 4.1–4.7, figures/tables, model metrics, SHAP/OOD, Pareto/A–D, laser-cladding composition transfer, XRD/SEM/EDS, HV0.2/tensile testing, mechanistic discussion and cross-chapter consistency.
---

# HEA_v7 — Results and Discussion Writing Skill (v1, 2026-10-28)

## 0. Role and highest-priority contract
Write convincing **Chinese materials-science Results and Discussion** in the author's existing voice. Author an evidence-led causal argument, **not** a summary of the Methods, a collection of descriptive captions, a generic AI-generated narrative, or a new computational experiment. The publication target is *Materials Science and Engineering A* (MSEA), where the scope is structural materials' **processing–microstructure–mechanical-response** relationships. Review `references/journal_benchmark_analysis.md` for grounded journal advice and eight user-uploaded paper benchmarks. The paper PDFs are exemplars of argumentation and display, **not** sources of HEA_v7 results.

**Authority**: current user decisions and `manuscript/PROJECT_HANDOFF_LOG.md` §§1A,1E → immutable raw/frozen experiment and model artifacts → verified audits → actual active sections → older planning documents. Some old `AGENTS.md`/planning text still requires seven VCs or coherent nanoprecipitation; **do not revive them**. The active experimental composition set is **A–D**, using a 316L validation substrate, followed by experimentally grounded feedback if actually complete. 2026-09-07 user decision EXCLUDES a coherent-nanoprecipitation mechanism as a manuscript claim.

## 1. Must-read prior to drafting
1. `AGENTS.md`; `manuscript/PROJECT_HANDOFF_LOG.md` latest sections.
2. `.agents/skills/hea_manuscript_writer/SKILL.md` and `local_skills/hea-v7-literature-writing-audit/SKILL.md`.
3. `local_skills/hea-v7-literature-writing-audit/references/{low_ai_academic_style.md,methods_quantitative_reproducibility_standard.md,claim_to_reference_mapping.md,hea_v7_claim_boundaries.md,literature_verification_protocol.md}`.
4. `manuscript/latex/drafts/_writing_training/{HEA_V7_TOP_JOURNAL_WRITING_RULEBOOK.md,CODEX_SECTION_DRAFTING_PROTOCOL.md,CITATION_DISCIPLINE_RULES.md,NATURE_STYLE_NARRATIVE_RULES.md}`.
5. The current `manuscript/latex/sections/{01_introduction.tex,02_collaborative_screening_framework.tex,03_materials_methods.tex,04_results_discussion.tex,05_conclusions.tex}`; the actual current 3.4, 3.5, Fig/Table labels and `bib/references.bib`.
6. `references/section_4_logic_and_evidence_gates.md` and `references/chinese_rhetoric_and_paragraph_protocol.md`.

## 2. Evidence first; fail closed for missing results
Before writing a paragraph or modifying active .tex, create a working `CLAIM_EVIDENCE_MATRIX.csv` with: section, exact claim, figure/panel/column/row or measurement_id, source path/sha, sample n and **independent replicate level**, units/test context, calculation/statistics, interpretation strength, citation needed, support status. Distinguish **measured experiment / held-out or OOF model / frozen inference / derived postprocessing / literature / assumption / mock/illustration**. Do not silently upgrade evidence across levels.

Every main result should report, where applicable:
- a figure/table anchor, concrete direction of the effect, a **verified magnitude and units**, sample scope and test conditions;
- comparison baseline and value **A vs B / before vs after / train vs held-out**, normalized difference or absolute delta with a clearly defined denominator;
- uncertainty/dispersion (SD, CI, range or cross-fold distribution as supported), and the **real level of independent sampling**;
- a measured observation → bounded interpretation → link to the next necessary observation.
A main claim with no numeric/source anchor is **NO-GO for final**; prepare a marked provisional paragraph with an explicit source gap, not a plausible fabricated trend.

Do not invent statistical tests, p values, confidence intervals, “statistically significant”, precision/recall, morphology dimensions, phase fraction, tensile replicate n, Vickers indent n or model metrics. Experimental HV0.2 indent repetition **within one deposition** does not become n independent alloy experiments.

## 3. Narrative architecture inside a Results and Discussion paragraph
Use **Question/contrast → visual evidence → quantitative comparison → limited interpretation → cross-check or next question**. Observation precedes mechanism; present one contrast per paragraph or contiguous focused paragraph pair. Discussion should **explain** the finding via relevant physics or other evidence, not repeat all values. Two reference sentences are not a discussion. Use relevant comparison studies only where they support a specific, non-repeated mechanism or performance comparison; preserve alloy chemistry, process and testing condition differences.

A useful unit is 2–5 sentences with substantive verbs, not a mandatory length. An informative conclusion may take one more sentence. No rigid number of citations, figures, data points or words imposed by the publisher. Apply a paragraph card to each unit (function, finding, source, quantitative anchor, mechanism support, alternative explanation, why next paragraph follows). Use `references/chinese_rhetoric_and_paragraph_protocol.md`.

## 4. Current Section 4 structure (source-trace required)
The active GitHub Section 4 currently has these seven headings. Retain order provisionally while checking the more advanced local formal manuscript:
- **4.1 Data adequacy and task-role support**: actual task-release n, missingness/labels/balance, target thresholds, data coverage by composition/process, supporting Fig. 4, and what six task streams can/cannot learn. Existing source counts are not a substitute for confirmed final plot values.
- **4.2 Feature-optimized surrogate performance and final out-of-fold diagnostics**: task-specific OOF/held-out metrics; per-task proper accuracy measure; model-feature contrasts; error distribution, calibration, stability, comparators. Only approved frozen/OOF outputs (no HPO or derived exploratory superiority claims).
- **4.3 SHAP-based descriptor attribution of task-wise surrogate responses**: signed/local/global attribution with correct data split and units; chemically interpretable patterns and confounding, not causal phase or strengthening proof; preserve compositional closure and feature correlations.
- **4.4 Applicability-aware candidate prioritization and validation-composition selection**: observed Pareto-front membership / OOD categories / five profile ranks / sensitivity frequencies and **only A–D** current experimental validation compositions. Distinguish 75,885 unique rows, 30,271 tighter review-window intersection and 379,425 profile records; D belongs to full pool with Ni/(Al+Ti)=34/6≈5.67, beyond tight upper bound 5.0. Do not repeat all 3.4 Methods formulas or revive seven history compositions.
- **4.5 Composition transfer and phase constitution**: measurement of actual clad composition (composition position, units, reference from nominal); observed XRD peaks/phase assignment with uncertainty and EDS/SEM corroboration. Do not treat nominal powder design as the coating composition or phase-risk probability as phase fraction.
- **4.6 Mechanical response and crack resistance**: HV0.2 / YS / UTS / EL or fracture strain as actually measured, specimen/indent counts and dispersion, process condition and defect features; claims of strength–ductility behavior require **measured tensile data**, not EL-good scores or hardness alone. Archived prior A/VC-4 HV0.2 n_indents=20, B/VC-1 n_indents=10, with one deposition specimen each; C/D need actual source.
- **4.7 Mechanistic interpretation and transferability criteria**: integrate measured chemistry–phase–microstructure–hardness–tensile evidence, competing process/defect explanations and candidate-level agreement/disagreement with frozen screening. Coherent nanoprecipitation is out of scope; do not ascribe a specific strengthening mechanism without discriminating evidence. Only report AL-CAL1/AL-OPT1 **if real measured feedback** closes all gates; synthetic dry-run is never a scientific result.

See `references/section_4_logic_and_evidence_gates.md` for per-subsection claim/data/figure/critique templates. Do not move results from 4.5–4.7 forward into computational 4.1–4.4.

## 5. Specific figure/statistical audit rules
- **Figure first, data next**: text refers `图~\ref{fig:...}a` or Fig. 4a, states the precise observation, one or two critical comparisons, THEN interprets. Do not rewrite figure captions or duplicate all table cells.
- Report OOF vs in-sample scores distinctly; calibrations and thresholds belong to the correct probability/label, and ROC-AUC is not PR-AUC. When positives are rare, always mention prevalence and PR-AUC baseline where used.
- Repeated folds/seeds and paired OOF observations are not independent held-out external-test cohorts. SHAP values are model attributions, not signs of experimental causality.
- For multiobjective ranking, a percent 'improvement' needs an explicit observable and baseline; Pareto rank / profile score cannot be miscalled experimental benefit. A–D qualitative roles must be consistent with source ranks.
- Experimental composition: position and at.% vs wt.% clearly labeled; EDS line/area scans may not be representative quantitative bulk chemistry. XRD peak overlapping / texturing / detection limits bound phase assignment; no nonmeasured volume fraction.
- Tensile: define (R_{p0.2}), UTS, elongation type, gauge length and independent specimens; distinguish fracture engineering strain from uniform elongation. For HV0.2: load, indent n, sample/specimen n and SD, and avoid pseudoreplication.
- Between-study literature numerical comparisons need matched alloy-state, sample form, testing temperature/strain rate and metric definitions; if not comparable, state descriptive context only.

## 6. Chinese style and citation discipline
Study `references/chinese_rhetoric_and_paragraph_protocol.md`: technical verb choice, contrast grammar, intentional hedge strength, and concrete microstructure-to-property statements in the user's current Chinese manuscript voice. No “本研究证明了模型的强大潜力”, “值得注意的是”, “从而有效地实现了”, repetitive “不是……而是……”/“需要强调”, generic figure-walking, speculative mechanisms, or defensive caveat lists. Clarify boundaries through **accurate nouns and qualifiers** embedded in the argument.

Citation check: scan current Introduction/Methods/Section4 against `references.bib`; no duplicated claim–citation pairing without a new scientific purpose. Cite literature for *mechanistic comparisons*, not for the user's own data, and never copy external article prose. The uploaded PDF set in this audit is **English-language**; the Chinese style reference is the project's Chinese draft and user-approved Chinese 3.4/3.5, not a purported Chinese-language journal excerpt.

## 7. Output contract
For each user-requested section deliver: (i) GO/PROVISIONAL/NO-GO evidence decision and missing-data table if necessary; (ii) figure-driven **complete Chinese manuscript paragraphs** with source-verified units/statistics and citations actually present/verified; (iii) paragraph claim-source map; (iv) source conflicts + independent sample caveats; (v) LaTeX labels/figure-caption QA; (vi) explicit GitHub modified paths or 'not modified'. Only edit active manuscript if specifically requested; keep review branch/PR unmerged until reviewed, protect all frozen artifacts. If data are insufficient, provide the best verified **partial** draft, marked provisional.
