# Chapters 1–3: formal literature integration, 2026-10-29

This is the execution audit, not the original handoff package. The formal Windows manuscript was edited and compiled first. No historical snapshot or zero-repeat review copy was promoted.

## Scope and deliverables

- Inputs: specified audit branch at `3276de4fd5a7ad64cad0e451e6e121c803904ce0`; all handoff CSVs, original six-sheet Excel, 17 unique research PDFs plus one CAPTCHA; current formal sources and project rules.
- `LITERATURE_LIBRARY_VERIFIED.csv`: 303 DOI identities with explicitly separated evidence tiers: 261 L1, 25 L2, 13 L3, 4 L4. L1 is identity only, NOT scientific-claim approval or journal-quality certification.
- Initial registry batch: 319 distinct candidates; 300 matched Crossref and OpenAlex, 3 OpenAlex-only, 14 unconfirmed and 2 invalid. Three additional targeted Crossref-confirmed studies enter the identity library. Crossref-unconfirmed items are excluded from the cleared library.
- Exact supplied-script results: 51 Excel records = 46 registry matches + 5 original missing DOIs; the four separately resolved missing DOI entries were also ingested. 215 raw strings = 198 dual-registry matches, 3 OpenAlex-only, 12 unconfirmed, 2 invalid after the script's normalization. The handoff's 19 raw-format warnings remain warnings; normalization/registration is not claim validation.
- 17 supplied papers were located by SHA256; 10 additional publisher/author/institutional full papers were lawfully obtained. Gerdt's existing local publisher PDF was also read. Full-text possession is not automatically L3/L4.
- Six theme searches across Crossref, OpenAlex and Semantic Scholar; 12 seed papers followed in both directions. OpenAlex list calls and Semantic Scholar were rate-limited; Crossref references and explicitly bounded cached reverse-reference edges provide a fallback. `NETWORK_COVERAGE.csv` distinguishes missing live forward coverage from zero citations. Graph leads are not a verified library.
- All 21 legacy anchors were reconciled; only 2 are exact matches in the latest formal text. `EXACT_SENTENCE_RECONCILIATION.csv` records current anchors without restoring old paragraphs.

## Actual manuscript changes

Five new, independently identified BibTeX entries, all cited: Chen2024, Chao2017, Liu2023, Liu2025 phase prediction, Zhang2020. Four existing entries are newly used in Chapters1–3: Li2019, Giles2022, Gao2024 and Schultz2025. Four demonstrably wrong-DOI **unused** entries were removed from the active bibliography and preserved in `QUARANTINED_UNUSED_ENTRIES.bib`; their unrelated target papers were not substituted for the intended HEA papers.

Rao2022's corrupted Kormann/Neugebauer umlauts were repaired with standard BibTeX accents. The published PDF spells the given name of Sukumar as Prithiv Thouden; the registry's extra-d spelling was not silently preferred over the published author list. This is one metadata-entry repair in addition to the five additions and four quarantines.

The Joseph named example now cites Joseph2022 alone. The later Kaspar example is replaced by a correctly attributed Chao laser-deposition example; the earlier Kaspar B2 example remains. Wen's seven experimental **loops** are distinguished from 42 alloys synthesized overall. The unsupported small-HAZ generalization was removed when replacing review citations with direct L-DED microstructural evidence. Necessary repeats are retained rather than manufacturing a zero-repeat bibliography.

Source changes are limited to Introduction, Section2, two Section3.2 locations and references.bib. Section3.1, Section3.3, Section3.4/3.5 and Sections4/5 are byte-protected. Four A–D compositions, T1–T5, equations, thresholds, feature counts, scores and all figures/data/models are unchanged.

## Gates and limits

Joseph2022 and Li2023 steel numerical/condition-specific assertions retain the author's existing wording but **are not cleared at the full-text gate in this execution**. Full texts were blocked/unavailable. Cantor2004 has primary identity but its abstract/full paper was not obtained. The processing/defect compound statement still relies on two existing reviews and requires narrower primary full-text evidence. L1 candidates cannot be auto-adopted. Incomplete Gao2025 and two unresolved inactive bibliography identities remain pending. DOI-less SHAP and scikit-learn are real official conference/JMLR publications, not false citations merely because no DOI is present.

The general historical AGENTS/planning language about coherent nanoprecipitation conflicts with the later explicit handoff exclusion; the newer A–D evidence boundary was preserved without changing Results.

## Build and publication

Final formal build: 20 pages; fatal/undefined citations/undefined references/duplicate labels/missing characters/overfull hbox all zero; underfull hbox20; existing overfull vbox2. Two existing xdvipdfmx page-object warnings and a CJK monospace-family warning remain. All20 pages rendered and reviewed. Source hash protection covers734 files and subsection checks. See `BUILD_QA.md`, `PDF_CITATION_AUDIT.md`, `PROTECTED_AFTER.csv` and `PUBLICATION_RESULT.json` when published.

The first build collided with LaTeX Workshop's automatic build; only identified manuscript compiler processes were cancelled, followed by a successful standalone build. The intermediate log captured during that collision is not treated as a pre-edit baseline. Warning comparison uses the previous audit's log only after matching all four original source/BibTeX hashes.

Raw scholarly API caches, user PDFs, extracted commercial full texts, local backups and the publication object store are excluded from Git. No credentials were sent to scholarly APIs. No PR is merged automatically.
