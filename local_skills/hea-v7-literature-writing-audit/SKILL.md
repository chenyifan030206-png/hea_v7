---
name: hea-v7-literature-writing-audit
description: HEA_v7 manuscript literature verification, claim-boundary audit, section planning, and low-AI academic writing skill. Use when drafting, revising, polishing, or auditing HEA_v7 manuscript sections; checking whether citations truly support claims; mining benchmark papers; improving paragraph logic; or reducing template-like AI prose while preserving scientific accuracy.
---

# HEA_v7 Literature & Writing Audit Skill

## Mandatory author-approved polishing protocol (2026-11-02)

Before **any** prose polishing, read `references/seven_dimension_scientific_polishing_protocol.md`. Its seven checks are: paragraph roles, meaningful punctuation and stock phrases, genuine logical transitions, citation-to-original-source fit, sentence rhythm, evidence-anchored analysis, and non-repetitive claim-boundary language. **Only change problems that actually exist.** Read the full available manuscript for problem–method–evidence–citation–conclusion continuity before touching a subsection. Respect latest author-approved wording and the minimum necessary diff; a single paragraph need not follow one rigid rhetorical template. Return the complete edited target section, followed by 2–5 context-bearing before/after examples, an unchanged-dimensions note, and an explicit list of genuinely missing evidence. Do not label writing style as proof of author identity.

## Figure-first quantitative reasoning (2026-11-02)

For every figure-based Results/Discussion passage, first read `references/figure_evidence_quantification_protocol.md`. Its six-layer evidence chain covers object, plot/data definitions, direct observations, **measured comparisons and units**, source-verified mechanisms, and study-specific implications/limitations. The protocol analyzes actual cited PCP (Liu MCP 2025 Fig7; original Rickman 2018/2019), ML diagnostics, SHAP, XRD/SEM/EDS, Pareto, tensile and fracture examples. Each figure requires source-checked n, axis ranges and relevant contrasts; if no raw values exist, flag the missing numbers rather than create them from visualization. Figure 4a task ownership and Al/Ti missing ratio must be audited before any per-task quantitative claims.

## Core workflow

1. **Verify material pool before writing** — no prose before facts are confirmed.
2. **Map claims to references** (see `references/claim_to_reference_mapping.md`).
3. **Apply literature use policy** (see `references/literature_verification_protocol.md`).
4. **Write with low-AI academic style** (see `references/low_ai_academic_style.md`).
5. **Check claim boundaries** (see `references/hea_v7_claim_boundaries.md`).

## No-go rules

- Before drafting a section, output GO / NO-GO for writing based on material-pool completeness.
- If a critical method formula, metric, profile weight, VC composition, or citation source is missing, identify the exact unsupported claim and mark it pending. Proceed with independently verified portions when safe; do not invent details or silently upgrade evidence.
- Do not write prose before material pool verification.
- Do not cite based on title similarity.
- Do not invent BibTeX metadata.
- Do not present SHAP as causal mechanism.
- Do not claim L1_2, B2, Laves, confirmed phases, or mechanical superiority without verified data.
- Do not say "this study is important because" (empty transition).
- Do not over-polish into empty Nature-like grandness.
- Do not copy external skill text or external paper text.

## HEA_v7 claim boundaries

- EL-good: computational ductility-safety signal, NOT coating elongation prediction.
- phase-risk: phase-compatibility risk, NOT quantitative phase fraction.
- O5: applicability boundary evidence, NOT a Pareto objective.
- VC: role-defined consensus compositions, NOT global optimum.
- No experimental claims without experimental data.

## Output requirements

- Section logic chain
- Citation plan with support grades
- Claim-boundary notes
- Polished LaTeX draft
- Figure/table placement suggestions
- Missing fact list

## References

- `references/literature_verification_protocol.md` — citation evidence grading
- `references/claim_to_reference_mapping.md` — claim-to-source mapping
- `references/low_ai_academic_style.md` — academic prose standards
- `references/seven_dimension_scientific_polishing_protocol.md` — mandatory seven-check polish, complete-text output and evidence-preserving comparison
- `references/figure_evidence_quantification_protocol.md` — six-level, quantified figure interpretation, adjacent source examples, citation placement and Fig4a QA
- `references/section_logic_chain.md` — paragraph-level argument construction
- `references/hea_v7_claim_boundaries.md` — project-specific claim rules
- `references/benchmark_literature_mining.md` — benchmark paper analysis
- `manuscript/PROJECT_HANDOFF_LOG.md` — project state, boundaries, terminology

## Methods writing gate — quantitative, executable, and cross-chapter de-duplicated (2026-10-28)

Read `references/methods_quantitative_reproducibility_standard.md` before any Methods drafting or rewrite. Produce inputs/units/counts, transformations and formulas, constraints, algorithm settings, selection rules and experiment interface traceable to frozen sources. Check latest handoff first (A–D experimental anchors and current mechanism restrictions), and compare every citation claim against the active manuscript. If a critical formula or count is unverified, label the resulting draft pending verification; do not invent a plausible implementation or imply completed evidence. A draft explicitly marked non-final may be supplied for user review without overriding the source-verification gate.
