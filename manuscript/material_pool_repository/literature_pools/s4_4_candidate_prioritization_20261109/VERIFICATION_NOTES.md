# Source checks and unresolved issues — 2026-11-09

## Source-by-source external checks

1. **Wen 2025, Engineering 46:214–223**, DOI [10.1016/j.eng.2023.11.026](https://doi.org/10.1016/j.eng.2023.11.026). Publisher open HTML abstract and methods support ML + genetic search + clustering + experimental feedback, **6 cycles × 4 tested compositions = 24**, 4 combinations with high-temperature yield and room-temperature ductility. Context is refractory alloy design, not 316L laser cladding.
2. **Khatamsaz 2023, npj Computational Materials 9:49**, DOI [10.1038/s41524-023-01006-7](https://doi.org/10.1038/s41524-023-01006-7). Publisher abstract verifies the entropy-based constraint-learning BO framework; no evidence our pipeline uses this algorithm.
3. **Aitchison 1982, JRSS Series B 44(2):139–160**, DOI [10.1111/j.2517-6161.1982.tb01195.x](https://doi.org/10.1111/j.2517-6161.1982.tb01195.x). [Publisher article](https://academic.oup.com/jrsssb/article/44/2/139/7027742) and [Wiley](https://rss.onlinelibrary.wiley.com/doi/abs/10.1111/j.2517-6161.1982.tb01195.x) both give main-article page range **139–160**, correcting the wider 139–177 range present in the current BibTeX.
4. **Greenacre 2021, Annual Review of Statistics and Its Application 8:271–299**, DOI [10.1146/annurev-statistics-042720-124436](https://doi.org/10.1146/annurev-statistics-042720-124436). Publisher abstract establishes fixed-sum relative composition data; exact map implementation must be verified from local code.
5. **Schultz et al. 2025, npj Computational Materials 11:95**, DOI [10.1038/s41524-025-01573-x](https://doi.org/10.1038/s41524-025-01573-x). Publisher abstract/full HTML reports general applicability-domain determination across model types and materials datasets. Do not confuse their method with project-specific T5 mapping.
6. **Liao et al. 2026, Journal of Alloys and Compounds 1059:187111**, DOI [10.1016/j.jallcom.2026.187111](https://doi.org/10.1016/j.jallcom.2026.187111). Publisher abstract/highlights supports ML + SHAP + NSGA-II strength/elongation optimization; **full experimental details and verification status pending**. Do not repeat unverified “two experimentally validated alloys” from the prior draft.
7. **Cao et al. 2025, Journal of Chemical Theory and Computation 21(14):7051–7061**, DOI [10.1021/acs.jctc.5c00143](https://doi.org/10.1021/acs.jctc.5c00143). ACS/publisher abstract describes HEADS, ML, MD and multiobjective optimization; **computational-simulation** evidence only.

## Existing bibliography and citation dedup

- Bibliography at `manuscript/latex/bib/references.bib` contains 96 BibTeX entries on 2026-11-09. Four pool keys already exist: Khatamsaz2023_ConstrainedMOBO, Aitchison1982_CompositionalData, Greenacre2021_CompositionalData, Schultz2025_ApplicabilityDomain. Three keys are new candidates: Wen2025_RHEAMultiObjectiveExperimental, Liao2026_TransitionHEAMultiobjective, Cao2025_HEADS_Multiobjective.
- The prior check extracted **67 distinct citation keys** from Introduction, ``2–3 and `4.1–4.3. The seven pool keys were absent from those preceding sections **by citation key**; Codex must repeat DOI-based and manuscript-wide dedup against the branch it audits.
- **Live BibTeX has unresolved Git conflict markers:** `<<<<<<< HEAD`, `=======` and `>>>>>>> 04f769c (version 2)`. These must be reconciled **in a separate reviewed task patch** before any claim of successful BibTeX/LaTeX compilation. Do not delete either side's valid entries.
- New BibTeX is **draft-only**; publisher-checked metadata does not automatically establish that a paper supports its proposed sentence.

## Project source constraints (frozen, do not recompute)

- 75,885 frozen candidate records: upstream arithmetic evidence shows 75,884 grid records + one outside-grid preset baseline (check source generator/script before finalizing Methods).
- Pareto ranks 0 / 1 / 2 / other: 978 / 1217 / 1401 / 72289; near/OOD/extreme: 12927 / 50388 / 12570; rank-0 near-domain: 124.
- Four active experimental anchors: A=VC4, B=VC1, C=VC5, D=VC6; all rank 0. B→C is Fe25Co19→Fe24Co20, with T1 0.844→0.712.
- 2026-10-28 Methods planning audit reports a narrower chemistry window arithmetic count of 30,271, **not** a finalized re-ranked feasible pool or independent evidence of “20,000+”. D's Ni/(Al+Ti)=34/6≈5.667 falls outside one such narrower window. Preserve separate upstream frozen provenance, do not silently harmonize.
- Figure order must be confirmed against the actual LaTeX wrappers and user's newest figures: previous assembled image filename mapping differs from visual order. Do not assume the names imply the figure number without checking source.
- **No manuscript section or bibliography was modified** by this literature-pool intake.
