# HEA_v7 Methods writing: quantitative reporting and reproducibility standard

Updated: 2026-10-28. This is a HEA_v7 editorial rule; it does not purport to be a mandatory Nature/MSEA word-count or scoring policy.

## 1. Methods' first duty
The reader must be able to reconstruct the actual executed workflow. Use the order **input → inclusion/exclusion or constraints → transform/model/algorithm → decision rule → output and its provenance**. Report scientific motivation only where it explains a real methodological choice. Avoid progress-report openings such as “在获得各任务代理模型后”; enter directly through the operation performed.

Do not replace a formula, threshold, sample count, seed, model score, or selection rule with abstract prose such as “兼顾”、“提高可靠性”、“实现协同” or “约束收缩”.

## 2. Required method facts
For each operative stage, audit and report:
1. Named input source/path/version, record count, measurement or model origin, units, exclusions and missing-value treatment.
2. Actual design variables, integer/grid step, sum-to-100 rule, hard and soft constraints with exact ranges; show distinct upstream and downstream candidate counts and how each is derived.
3. Raw model outputs and their statistical meanings, transformations, normalization (including tie handling, empirical ranks/percentiles or clipping bounds), aggregation equations, signs and missing/default behavior.
4. Optimization objectives, direction, algorithm, front assignment (whether full fronts or only first k), candidate eligibility, domain limits, tie-breaking and constraints.
5. Profile weights, penalties, objective/scalarization formulas, uncertainty/OOD handling, seed/sensitivity protocol; distinguish profile records from unique candidates.
6. Explicit validation-composition decision rule, role/distance/diversity thresholds, source IDs, actual nominal compositions, and planned/measured experimental link.
7. Reproducibility handoff: source files, scripts, versions or commit, tables and SI material.

Use at least one numerical parameter or exact operation per genuine computational paragraph where available, not a mechanical requirement to insert irrelevant numbers. Preserve necessary long sentences; do not turn Methods into a short-item checklist.

## 3. Source integrity (non-negotiable)
Order of authority: current user-approved scientific decisions + latest project handoff constraints → current frozen source data and executable implementation → audits → active manuscript and SI → historical plans/chats. If a text claim conflicts with code or frozen outputs, mark the discrepancy; do not silently reconcile it or rewrite the computational history. User-provided revised ranges need provenance and count reconciliation.

For HEA_v7:
- Protect frozen models, datasets, candidate scores/ranks, profile artifacts, SHAP, figures and experiment originals. Read-only audit does not license screening reruns, retraining, or overwriting.
- Distinguish initial library, constrained subset, ranked pool, reference-profile rows, original seven-VC provenance set, and the four A–D prior experimental anchors. The latest handoff governs the subsequent transfer-calibration/active-learning route.
- T1–T4 are Pareto objectives; T5 is applicability boundary, not a fifth Pareto objective.
- EL-good is ductility-safety probability, NOT measured tensile elongation; phase-risk is model-derived phase-compatibility information, NOT phase fraction or experimental XRD/TEM proof.
- Never claim coherent nanoprecipitation as an observed/current mechanism: the 2026-09-07 handoff explicitly excludes it.
- If a target count (e.g. 75,885 → 20,000+) is not reproducible from documented filters, state what is known and flag the unmatched step, including the distinction between hard filtered counts and post-ranking priority pools.
- Audit-derived post-processing implementation may support reporting only as authorized by the current mainline; do not relabel an internal comparator as an original historical mainline step.

## 4. Citation and prose discipline
Before adding a reference, scan the whole active manuscript and references.bib. Map each citation to a nonduplicative claim; do not repeat the same paper's same finding in Introduction, Section 2 and Methods. In Methods, cite newly adopted methodological foundations when genuinely needed, without repeating system-level metallurgy or large-scale ML motivations already developed earlier.
Write natural Chinese with concrete nouns and verbs, precise connecting logic and varied syntax. Avoid audit jargon, formula-free slogans, machine translation and formulaic “不是……而是……”. Respect previously approved paragraphs and make the smallest change needed.

## 5. Required pre-release check
Create a source-to-claim table for every numerical statement with file and column/function; an arithmetic closure check for all candidate counts; a formula/weight concordance check; a cross-chapter citation-duplication check; and a mechanism/experimental claim boundary check.
Present (i) complete paste-ready manuscript prose, (ii) concise numerical-source audit and unresolved items, (iii) whether GitHub manuscript source was changed. If critical facts are missing, provide a *clearly marked unapproved draft* with the gaps isolated rather than fabricating their values. Commit only skill/rule changes unless manuscript edits have separate explicit authorization.

## 6. Benchmark basis (style, not borrowed claims)
Review at least five previously uncited, relevant full-text Methods sections where available, with priority to Materials Science & Engineering A, plus Nature Portfolio/Elsevier author instructions and research-paper-writing skills. Extract the exact reporting practice (numbers, splits, constraints, formulas, validation interface); do not equate publisher advice with an invented scoring standard, and do not copy third-party text.
