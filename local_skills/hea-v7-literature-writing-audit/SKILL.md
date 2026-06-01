---
name: hea-v7-literature-writing-audit
description: HEA_v7 manuscript literature verification, claim-boundary audit, section planning, and low-AI academic writing skill. Use when drafting, revising, polishing, or auditing HEA_v7 manuscript sections; checking whether citations truly support claims; mining benchmark papers; improving paragraph logic; or reducing template-like AI prose while preserving scientific accuracy.
---

# HEA_v7 Literature & Writing Audit Skill

## Core workflow

1. **Verify material pool before writing** — no prose before facts are confirmed.
2. **Map claims to references** (see `references/claim_to_reference_mapping.md`).
3. **Apply literature use policy** (see `references/literature_verification_protocol.md`).
4. **Write with low-AI academic style** (see `references/low_ai_academic_style.md`).
5. **Check claim boundaries** (see `references/hea_v7_claim_boundaries.md`).

## No-go rules

- Before drafting a section, output GO / NO-GO for writing based on material-pool completeness.
- If any method formula, metric, profile weight, VC composition, or citation support is missing, request the missing material pool before writing.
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
- `references/section_logic_chain.md` — paragraph-level argument construction
- `references/hea_v7_claim_boundaries.md` — project-specific claim rules
- `references/benchmark_literature_mining.md` — benchmark paper analysis
- `manuscript/PROJECT_HANDOFF_LOG.md` — project state, boundaries, terminology
