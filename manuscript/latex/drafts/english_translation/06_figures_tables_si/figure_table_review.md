# Figure and table terminology and evidence-level review

Source: R09 Text V2 @ 39d7e0d5639596a597c328e692441282575266b4. All 24 original captions extracted from active TeX files and linked to exact source blobs in caption_candidates.json. Reviewed supplied 19-page manuscript.pdf and 10-page SI.pdf (15 figure images rendered from their pages; not an independent asset re-export or pixel-hash verification). Supplied main_elsevier.tex and supplementary_information.tex match locked source blob hashes. Scope: visible labels and caption semantics. No raw data or original images changed. No OCR, external literature re-audit or compilation.

## Caption decisions
- Fig. 3: plotted values are selection scores, not raw R2/AP; micro-averaged PR-AUC is the primary metric of phase-risk. Fig. 5 shows baseline primary metric and out-of-fold gain.
- Fig. 4: median profiles and interquartile ranges follow locked body.
- Fig. 9: mean and standard deviation of ten indentations per alloy; not independent specimens or confidence intervals.
- Figs. 10–13: D normalized scan position, B/A first approximately 6.96 micrometers, C digitized window from scan origin. Keep exact distinctions and within-channel robust deviations from median EDS signals, not absolute concentrations. No phase assignments.
- Table 3: screening scores rather than evidence scores. Table 2 profile wording proposed below; values/coefficients unchanged.
- Fig. S1: a1 HV regression, a2 HV-high, b1 UTS-high, b2 YS-high, c EL-good, d phase-risk. Preserve FDR correction and absolute-rho bubble size. Fig. S2: a HV regression, b HV-high, c UTS-high, d YS-high, e EL-good, f phase-risk. No new SHAP calculations.
- Table S2: proxy descriptors are composition-derived quantities, not predicted phase probabilities or experimentally identified phases. Preserve formulas, feature identifiers and zero-denominator handling. L12 is a model descriptor/phase label, not an experimental phase assignment.

## Figure/table label candidates (not approved changes)
| Location | Original | Candidate | Rationale |
|---|---|---|---|
| Fig. 1 | Multi-objective collaborative screening | Multi-objective screening | Match section 2.1 |
| Fig. 1 | Evidence-line integration | Screening scores | Plain description |
| Fig. 1 | Six frozen surrogates | Six surrogate models | Plain description |
| Fig. 1 | Hardness benefit | Hardness score | T1 |
| Fig. 1 | Strength threshold | Strength-threshold score | T2 |
| Fig. 1 | Ductility safety | Ductility score | T3 |
| Fig. 1 | Phase compatibility | Phase-compatibility score | T4 |
| Fig. 1 | Applicability-domain support | Applicability-domain score | T5; not a fifth Pareto objective |
| Fig. 2 | Context descriptors | Processing and test conditions | Match approved 2.3 |
| Fig. 2 | Mechanism-proxy descriptors | Mechanism-related proxy descriptors | Match approved 2.3 |
| Table 2 | Balanced strong-tough | Strength–ductility balance | Avoid confusing toughness with ductility |
| Table 2 | Ductility-safe | Ductility-prioritized | Preference rather than guaranteed safety |
| Table 2 | Phase-safe | Phase-compatibility-prioritized | Preference rather than guaranteed safety |
| Table 3 caption | evidence scores | screening scores | Match T1–T5 |
| Fig. 10, 13 | Pore / Pores | Pore-like cavity / cavities | Match approved morphology description |
| Fig. 11 | Pore | Irregular cavity | Observed shape |
| Fig. 11 | Particle pull-out pit | Nearly circular cavity | Avoid asserting origin from morphology |
| Fig. 11 | TG | Confirm support or remove | No direct grain-path evidence established in this review |
| Fig. 12 | Unmelted particle | Particle-like feature | Match approved observation |
| Fig. 12 | Microcracks | Crack-like features | Match approved observation |
| Fig. 12 | CET zone | Columnar-to-equiaxed transition region | Morphological description |
| Fig. 13 | Tortuous fracture surface | Retain | Appropriate description |
| Fig. 13 | Aligned fine-scale substructure | Retain | Appropriate observation |

Further integration checks: Fig. 13(d) shows duplicate (d) near heatmap x-axis; remove redundant mark only with approval. Fig. 3 SVR and LinSVC appear on plotted axes; define as support vector regression and linear support vector classifier in final abbreviation audit. Retain short descriptor names (std., mean, max.) and distinct feature identifiers (including separate Al/Fe and VEC representations). In Table S2, clarify B2 risk and Laves risk as proxies in surrounding SI text rather than silently renaming computational feature identifiers. Table S5 extreme-OOD wording is a defined category; preserve exact mapping.

## Integration boundary
Registry is keyed by label, not a compilable replacement. After approval, Codex may substitute caption arguments by label only, preserving approved body text, table cells, labels, float order, panel data, source paths, 400-DPI assets and image geometry. Any image-label adjustment requires editable source or annotation-only editing without changing scientific image pixels; do not regenerate experimental curves, maps or micrographs. Final figure/table numbering, abbreviations, math notation and panel matching need PDF compilation. SI S1–S5 prose remains pending.
