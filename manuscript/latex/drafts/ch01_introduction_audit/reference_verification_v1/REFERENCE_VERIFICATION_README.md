# Reference Verification README

## Purpose

This folder records an external bibliographic verification pass for missing high-priority references needed before rewriting Introduction V2. The audit focuses on direct or adjacent literature for:

- strength--ductility trade-off and HEA chemical inhomogeneity;
- ML-enabled HEA discovery and experimental closure;
- multicomponent nanoprecipitation and coherent precipitates;
- Al--Co--Cr--Fe--Ni--Ti / CoCrFeNi-Al-Ti Al/Ti composition-window design;
- B2 / Laves / Ti-rich or competing phase risks in Al/Ti-containing HEA/MPEA systems;
- NiCoCrAlTi and FeCoNiCrAlTi direct or adjacent evidence;
- laser-cladding / rapid-solidification context for Al/Ti-containing HEA phases.

## Verification rule

Publisher pages, DOI landing pages, journal pages, CrossRef-like metadata, and formal article pages were treated as acceptable verification sources. Generic pages and arXiv records were treated only as leads unless no formal version was found.

## Output files

- `MISSING_HIGH_PRIORITY_REFERENCES_AUDIT.md`: narrative audit and evidence-strength summary.
- `CANDIDATE_REFERENCES_TO_ADD.csv`: structured candidate reference table.
- `INTRODUCTION_V2_REFERENCE_USE_PLAN.md`: paragraph-level use plan for Introduction V2.
- `BIBTEX_ADDITION_CANDIDATES_DO_NOT_APPLY.bib`: candidate-only BibTeX block; not applied to `references.bib`.
- `REFERENCE_VERIFICATION_SOURCE_TRACE.csv`: source trace for verified metadata.

## Main conclusion

External verification found several direct or adjacent references that can strengthen Introduction V2 beyond the conservative level allowed by the current `references.bib`. The strongest additions for the FeCoNiCrAlTi Al/Ti paragraph are Joseph et al. 2021/2022 for Al--Co--Cr--Fe--Ni--Ti γ/γ′ design, Xu et al. 2022 for CoCrFeNi-AlTi L1$_2$ / B2 precipitation competition, and NiCoCrAlTi / FeCoNiCrAlTi adjacent papers for system-specific context. Exact current VC coating phase constitution must still be written conservatively until experimental evidence is available.

## Protection statement

This audit did not modify `references.bib`, LaTeX section files, datasets, model files, candidate artifacts, figures, or SHAP artifacts.
