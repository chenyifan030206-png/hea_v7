# Chapters 1–3 literature audit and fixes (2026-10-29)

Baseline: PR #7 / commit 23141552ddb8424596dc549f417fad95ca05ec5a. Scope: active Introduction, Framework and Materials/Methods, and the bibliography entries cited by these chapters.

## Audit extent and release status
- 27 unique cited BibTeX keys across chapters 1–3, 18 / 3 / 8 citation occurrences respectively after corrections. Every key has an existing nonempty DOI; no active duplicate DOI, duplicate key or BibTeX merge marker. The bibliography contains 98 entries in total; uncited entries were NOT all publication-verified. Two global entries without DOIs are not cited by Chapters 1–3.
- Current result: scoped metadata and citation-identity repair completed on an isolated branch, NOT yet independently XeLaTeX/BibTeX compiled or merged. Publisher landing pages or abstracts were used for most sources; full text was not independently opened for every article. Scientific scope remains explicitly bounded.

## Fixed wrong DOI / source identity
- He2016_PrecipitationHEA: old DOI 10.1016/j.actamat.2016.05.037 corresponds to a Ti shock-induced phase-transformation article, not He et al. Corrected to 10.1016/j.actamat.2015.08.076, J. Y. He et al., Acta Materialia 102 (2016) 187–196. https://www.sciencedirect.com/science/article/pii/S1359645415006631 ; https://impact.ornl.gov/en/publications/a-precipitation-hardened-high-entropy-alloy-with-outstanding-tens/
- Old Xu2022_CoCrFeNiAlTiPrecipitation: DOI 10.1016/j.jallcom.2022.164957 actually belongs to Inconel 625 wire-arc additive manufacturing. Removed this unsupported invented citation identity, replacing it with Wu2022_CoCrFeNiAlTiCodoping: Qi Wu et al., Effects of Al and Ti co-doping on the strength-ductility-corrosion resistance of CoCrFeNi-AlTi high-entropy alloys, Journal of Alloys and Compounds 925 (2022) 166751, DOI 10.1016/j.jallcom.2022.166751. This study explicitly describes Al/Ti-induced L12 gamma-prime and excess-alloying Al/Ti-rich B2 with reduced ductility. Updated the lone Chapter1 cite key. Wrong https://www.sciencedirect.com/science/article/pii/S0925838822013482 ; right https://www.sciencedirect.com/science/article/pii/S0925838822031425
- Wen2019_HEAML: DOI accurate but four-plus coauthor given names in BibTeX mismatched the actual Acta 170 (2019) 109–117 article. Corrected authors to Cheng Wen, Yan Zhang, Changxin Wang, Dezhen Xue, Yang Bai, Stoichko Antonov, Lanhong Dai, Turab Lookman and Yanjing Su. https://www.sciencedirect.com/science/article/pii/S1359645419301430
- Gong2023_LaserCladdingOverview: erroneous first author Yuxuan Gong replaced with Na Gong; publication author list, Materials Technology 38(1) article 2151696 filled from publisher/university record. https://research.cuhk.edu.hk/en/publications/laser-cladding-of-high-entropy-alloy-coatings-an-overview-2/

## Added complete volume/pages
- Yeh2004_HEA: Advanced Engineering Materials 6(5) 299–303, DOI 10.1002/adem.200300567. https://advanced.onlinelibrary.wiley.com/doi/10.1002/adem.200300567
- Cantor2004_Equiatomic: Materials Science and Engineering A volumes 375–377, pages 213–218, DOI 10.1016/j.msea.2003.10.257. https://www.sciencedirect.com/science/article/pii/S0921509303009936
- Dunn2020_Matbench: npj Computational Materials 6, article 138, DOI 10.1038/s41524-020-00406-3. https://www.nature.com/articles/s41524-020-00406-3

## Corrected claim scope in Introduction
- Science paper Li2023_Ductile2GPaSteels explicitly reports tensile strength >2.2 GPa with uniform elongation >20%; Introduction had incorrectly stated ~2 GPa yield strength. Corrected the measured property. https://pubmed.ncbi.nlm.nih.gov/36634172/
- Introduction had directly attributed experimentally observed coherent nanoprecipitation to THIS study, contrary to the 2026-09-07 binding handoff and absent direct evidence. Removed only that two-sentence mechanism assertion and replaced it with a statement about comparing nominal/actual coating chemistry, detectable phases and mechanical response. Published coherent-precipitation studies remain correctly cited earlier as other-alloy background.
- Old categorical language claiming Al/Ti ratio determines the whole strength/ductility/compatibility window was limited to influences, consistent with different alloy-processing states in Joseph 2021/2022 and Wu 2022 literature.

## Citation-to-claim review by section
- Introduction: Jiang 2017 / Li 2023 establish high-strength steel examples (NOT HEA results). He 2016 / Liang 2018 / Yang 2021 / Ma and Liu 2024 / Ma and Wu 2019 / Li 2016 are independent HEA/MEA deformation and precipitation background only. Yeh 2004 / Cantor 2004 foundational HEA designs. Joseph 2021/2022 and Qi Wu 2022 support AL/TI-related composition and competing gamma-prime/B2 phases in RELATED alloys under conditions different from A–D laser cladding. Wen 2019 / Rao 2022 / Sohail 2025 support machine-learning discovery precedents, Gong 2023 / Kaspar 2023 cladding context.
- Framework: Alvi 2025 for heterogeneous/missing HEA task data; Wen 2019 for property-target ML discovery; Solomou 2018 supports multiobjective Bayesian materials discovery in NiTi (not necessarily HEA). The source papers do not establish the current article's exact Pareto profile or VC selection.
- Methods: Alvi 2025 sparse data, Dunn 2020 Matbench, Qi 2023 ML phase/IM classification; Saito 2015 PR-recall in imbalanced classification; Breiman 2001 RF and Geurts 2006 ET algorithms; Li 2022 / Zeng 2022 constrained HEA active/inverse designs. None of these supports this article's exact thresholds, task counts, weights or frozen candidate grid; those remain internally sourced.
- Qi2022_HEAIntermetallicML retains a legacy 2022 citation key but YEAR=2023 and DOI 10.1007/s44210-023-00017-9 are correct. BibTeX keys are identifiers, not bibliography display years; no citation failure.

## Not a bibliography fix; separately blocked for release
- Framework (Chapter 2) still says VC-1 to VC-6 plus VC-S1 (SEVEN), while latest single manuscript mainline has FOUR A–D coating alloys. It also mentions TEM and indentation-crack experiments not established in the latest 3.5. Flag for authorized science/framework reconciliation, no silent rewrite in this bibliography task.
- Prior Section 4.1 Figure4a grouping, EL 27.5% neighborhood density and figure placement issues remain outside Chapters 1–3 bibliography scope.
- The whole 98-entry bibliography pool is NOT certified merely because 27 currently used citations have been audited. Other entries need separate source verification before future use.

## Exact affected files and QA
- Active files: manuscript/latex/bib/references.bib and manuscript/latex/sections/01_introduction.tex only; other scientific chapters and frozen assets unchanged. 98 BibTeX keys remain 98 after one replacement (old fake Xu key replaced by real Wu key).
- Evidence matrix: CITED_REFERENCE_IDENTITY_MATRIX.csv, each of 27 cited keys with DOI, bounded supporting claim and corrected/retained status.
- Rebuild and render physical PDF in local formal manuscript before merging; GitHub file connector cannot execute local XeLaTeX/BibTeX or visually inspect PR7 binary. No CI/build success claimed for this audit branch.
