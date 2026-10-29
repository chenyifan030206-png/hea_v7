# DOI, metadata and claim reconciliation

The requested eight review files were downloaded at pinned PR8/9 commits and read. Source paths/SHA256 are recorded in `UPSTREAM_REVIEW_SOURCE_MAP.csv`; full copies are under `upstream_review_material/`. Local missing-path errors were not treated as nonexistent GitHub evidence. `PR9_VS_LATEST_FORMAL.csv` and six file diffs distinguish old remote prose from the current formal manuscript.

`PR8_PR9_REPAIR_ADOPTION_CHECKLIST.csv` contains12 actual checks. Ten targeted live Crossref lookups all matched requested DOI identities; full deposited authors/title/journal/year/volume/pages are retained in `LIVE_METADATA_RECHECK.csv`. Registration is identity evidence, not validation of a mechanistic claim. Existing publisher/author full-text and abstract gates from PR11 were reopened and mapped to all34 current entries, rather than upgrading every work to full-text status.

Specific source decisions:
- He: correct `10.1016/j.actamat.2015.08.076`, not the unrelated titanium-shock paper.
- False Xu `10.1016/j.jallcom.2022.164957` is absent from active BibTeX; real Wu `10.1016/j.jallcom.2022.166751` is present once, used only for the bounded qualitative statement approved in PR11.
- Wen: verified actual author list, seven experimental LOOPS retained, not reverted to PR8's imprecise seven-experiment wording.
- Gong: Na Gong/full author list retained; this overview is not automatically reinserted into newer original-research-supported sentences.
- Yeh:6(5),299-303; Cantor:375-377,213-218; Dunn:6,138. Only Cantor's TeX volume-range dash needed formatting alignment.
- Li2023: original PubMed abstract explicitly supports UTS>2.2GPa and uniform elongation>20%; not YS. Full original curves/specimen-specific conditions remain beyond the achieved gate.
- Giles2022: actual Stephen A. Giles/Debasis Sengupta/Scott R. Broderick/Krishna Rajan study remains in S2, not fake author aliases or repeated Wen.
- Zhao2025: actual review and full-text data-quality/missing-value discussion remain in S3.1; Alvi stays S2. No inference that this is an original alloy fabrication study.
- Cantor additionally: official Birmingham original abstract supports broad multicomponent-alloy origins; Oxford ORA confirms volume/pages. URLs: https://research.birmingham.ac.uk/en/publications/microstructural-development-in-equiatomic-multicomponent-alloys/ and https://ora.ox.ac.uk/objects/uuid%3A7ffaf1d8-ae75-4fae-9323-824c9c5bca05 . Full publisher paper still not obtained; no quantitative experimental claim introduced.

Zhuang2025/Zhu2025/Mao2026 candidates each have a registered DOI/title/author record, but are not adopted simply to inflate citation count or change the precise named experiments. Their L1 check does not certify whole-paper claim matching. `OPTIONAL_CANDIDATE_DISPOSITION.csv` records identities and rejection-of-unnecessary-adoption rationale.

Remaining full-text issues and inactive-pool uncertainties are in `UNRESOLVED_ISSUES.csv`. No claim that all101 BibTeX pool entries or all61 whole-document scientific claims have received new full-text verification. Scope is Ch1-3 reconciliation plus complete PDF/citation integrity checking, with protected Section4 untouched.
