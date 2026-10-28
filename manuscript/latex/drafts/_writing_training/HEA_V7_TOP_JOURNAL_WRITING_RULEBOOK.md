# HEA V7 Top-Journal Writing Rulebook

## A. Current manuscript mainline

Only use the current manuscript mainline:

Multi-objective collaborative screening framework  
→ feature-optimized surrogate evidence  
→ validation-composition prioritization  
→ VC validation compositions  
→ laser-cladding validation

Do not introduce historical routes, discarded routes, internal candidate IDs, or artifact-specific names as manuscript-facing content.

## B. Writing philosophy

- Do not write like a planning note.
- Do not write like an audit checklist.
- Do not overclaim.
- Use evidence-line logic rather than “AI found best alloy” language.
- Treat ML as screening evidence, not experimental fact.
- Treat VC as validation compositions, not optimum alloys.
- Treat L1$_2$/γ′ as a targeted mechanism path, not proven before TEM.
- Treat laser cladding as the validation route, not the opening motivation.
- Let claim boundaries shape wording, but do not dump claim-boundary rules into the Introduction.

## C. Nature-style logic standard

Top-journal writing is not decorative vocabulary. It requires:

1. Field-level problem first.
2. Precise unresolved gap.
3. Causal narrowing from broad challenge to specific system.
4. Mechanism or framework necessity.
5. Concise contribution statement.
6. High signal-to-noise prose.
7. No decorative citations or filler transitions.

For hea_v7, the scientific pressure should be:

Alloy design is not single-property maximization; in Al/Ti-containing FeCoNiCrAlTi space, strengthening potential, ductility safety, phase compatibility and applicability-domain risk must be prioritized together before experiments.

## D. Paragraph-level standard

Every paragraph must have:

| Required item | Meaning |
|---|---|
| one central claim | The paragraph says one defensible thing. |
| one paragraph function | The paragraph performs one role in the argument. |
| previous-to-next transition | The paragraph grows out of the previous one and pushes into the next. |
| citation purpose | Each citation is tied to a claim, not a sentence decoration. |
| claim boundary | The paragraph does not overstate model, phase or experimental evidence. |
| forward-moving final sentence | The ending increases pressure toward the next idea. |

If any item is unclear, the paragraph is not ready to draft.

## E. Planning language vs manuscript language

| Planning-like | Manuscript-like |
|---|---|
| 后续验证将围绕... | 实验验证进一步围绕...展开。 |
| 不能写成最优合金 | The selected compositions are treated as validation compositions rather than global optima. |
| 必须由 TEM 证明 | Mechanistic interpretation is reserved for TEM-resolved precipitate evidence. |
| 模型不能替代实验事实 | Model outputs are used as screening evidence and are experimentally examined through the VC validation route. |
| 该部分不能报告结果 | This section defines the protocol; quantitative evidence is reported in the Results. |

## F. Practical writing rules

1. Start from a scientific tension, not a tool or substrate.
2. Use fewer English technical strings in Chinese paragraphs.
3. Avoid repeated “不是...而是...” patterns.
4. Do not write a method checklist inside Introduction.
5. Do not list VC IDs unless the paragraph needs them.
6. If a citation is broad, pair it with a broad claim only.
7. If a claim is system-specific, use system-specific evidence or write conservatively.
8. PDF readability matters: long English strings that hyphenate badly should be shortened or moved to Methods.

## G. Methods chapter-specific quantitative writing rules (2026-10-28)

The general paragraph-narrative rules above apply to Introduction and explanatory passages; in Methods, reproducibility has priority over rhetorical brevity. Every computational stage must be reconstructible as **input and units → implemented transform/formula → all parameters/constraints → selection/eligibility → numerical output/provenance**. Define model-response aggregation, normalization, Pareto front construction, applicability-domain map, profile weighting/penalties and selection logic, with an SI/script pointer if too detailed for the main text. Distinguish original candidate pool, filtered subset, profile score records, frozen seven-VC provenance, and the latest four A–D experimental anchors. Cross-check every quantitative sentence against source data/implementation; do not use assumed values or rewrite frozen results. Scan active chapters and eliminate duplicated citation claim-evidence pairings. See `local_skills/hea-v7-literature-writing-audit/references/methods_quantitative_reproducibility_standard.md` for the binding checklist. The latest project handoff overrides historic examples in this rulebook.
