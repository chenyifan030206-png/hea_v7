# Section4.1 final local citation integration and real formal build

Date: 2026-11-02. Author root: `C:/Users/user/Desktop/科研小论文/hea_v7/manuscript`.
Reviewed parent: PR18, `fix/s41-minimal-citations-20261102`, commit `ab061e31e47816c5bbf992d04e02a557b05ebea3`.
Original local HEAD: `76187f2445cdab12f8a02c477a6f158b9fdf335f` on dirty `master`. No original checkout/index switch, merge, rebase, reset, clean, blanket staging or force push.

## Actual authorized edits

Applied the three reviewed citation swaps and exactly two short phrases within4.1. No other paragraph was rewritten. Added only Borg2020 and Zhang2025 to active BibTeX; all101 prior entries retain their fields and byte prefix. Reused `He2025_BCCFCC_RHEA` and `Zhao2024DescriptorPhaseMap`; no alias duplicates. Total pool103, zero duplicate keys/nonempty DOIs. Removed references were NOT deleted from the pool; other chapters may still need them.

The author-local4.2–4.7 suffix is byte-identical to the recoverable baseline. The checked3.4/3.5, other sections, all local figures/wrappers and source artifacts are unchanged. The five reviewed edits equal the PR18 text after line-ending normalization; no old Results file was copied over local source. In the child PR the core text/BibTeX is already present in its parent, so there is no reason to add newline-only source churn. Local-source diff is `AUTHOR_BASELINE_DIFF.patch`.

## Bibliography evidence and actual printed numbers

| Actual final PDF number | Canonical key | Identity/evidence |
|---|---|---|
|35|SmallDataMaterialsML2023|Xu2023 materials small-data review; explicit review exception|
|36|Borg2020_MPEAPropertiesPhases|Original Scientific Data descriptor; incomplete heterogeneous MPEA fields|
|37|CompositionHardnessHEA2023|Li2023 JAC; abstract confirms HV regression/classification; official metric pending|
|38|Zhang2025_ElementalNumericHEA|Original npj phase classification/hardness regression|
|39|He2025_BCCFCC_RHEA|Original npj refractory BCC/FCC design; canonical existing key|
|40|Zhao2024DescriptorPhaseMap|Original JMCA interpretable phase descriptors; L2, not full-text approval|

All six DOIs are distinct, no overlap with actual34 Ch1–3 works. Three groups actually print `[35,36]`, `[37,38]`, `[39,40]` on physical p10. Full bibliography62 entries;103-entry active database. First-use order agrees with actual AUX/BBL; no hardcoded numbers or manual BBL edits. `DOI_CLAIM_JIF_AUDIT.csv` records all authors, title, venue, year, volume/pages, exact source locator and scope. Five have official named2025 metrics; Li/JAC remains `JIF_2025_OFFICIAL_PENDING` for publisher/Clarivate-direct documentation, with university-library JCR corroboration kept separate.

## Real build and PDF inspection

Serial command in formal `latex`:
```
latexmk -g -xelatex -interaction=nonstopmode -file-line-error -halt-on-error main_elsevier.tex
```
Exit0; actual final20-page PDF54,890,384 bytes; SHA256 `8f42b92e345c3dd04d1c01b2432b574c943b68fb1e3fe865db7b5a33df24aeef`. The owner released the PDF reader lock. An editor-triggered build completed first; the independent forced full build then ran alone and freshly regenerated BibTeX/XeLaTeX/xdvipdfmx output. No alternate jobname, copied old PDF, global spacing/font edit or negative-space layout hack.

Fatal/undefined citation/undefined reference/duplicate label/missing character/overfull hbox:0. BibTeX warnings0. Underfull hbox20→18; existing overfull vbox2→2. All20 pages rendered and visually checked; see `PDF_VISUAL_QA.md`, full page PNGs/contact sheets, actual locations and complete logs. The old/new warning tables use actual saved prebuild logs, not a historical expectation.

## Protection and release limits

1485 captured source paths checked:1482 unchanged; only the three explicitly authorized research targets (4.1-containing Results file, bibliography, formal PDF) changed. Source snapshots/backup checksums allow local restoration; `.local_backup/` is NOT uploaded. No training, scoring, rank/phase/SHAP recomputation, experiment edits or figure replacement.

**Scientific4.1 release is still provisional for Figure4a's pre-existing task-membership plotting bug.** No citation can fix that figure/data issue. No manuscript modification was made to conceal it. See `UNRESOLVED_GATES.md`.

**Pre-existing remote synchronization limit:** the local Fig1 caption and Fig1/2/7 PNGs differ from the older reviewed parent. All four local paths were protected unchanged and were used by the actual formal build; no older image/caption was restored. This task does not change those remote figure paths either. Therefore this is the genuinely built local PDF, but not a claim that the parent's four stale dependencies reproduce it exactly. Exact dependency hash/dimension comparisons and an unapplied caption diff are supplied. Broader figure/caption synchronization needs separate authorization.

## Deliverables and publication scope

`CITATION_OLD_NEW_PRINTED_NUMBERS.csv`, `CITATION_GROUPS_BEFORE_AFTER.csv`, `FULL_BIBLIOGRAPHY_NUMBERING.csv`, `DOI_CLAIM_JIF_AUDIT.csv`, `BIBTEX_CHANGELOG.csv`, `SOURCE_TRACE_MAP.csv`, `AUTHOR_BASELINE_DIFF.patch`, `PROTECTED_HASHES.csv`, `BUILD_EXIT.json`, full console/log/aux/bbl/blg, warning comparison, all-page renders and scope-limit records.

Publish independently against PR18 as Draft and unmerged. Only fresh LFS PDF, new audit, administrative handoff bullet and scoped static CI are new child-PR changes where parent sources already equal the approved integrated text. No other PR is merged. Remote LFS pointer and a fresh isolated download must be checked against the actual PDF hash. CI checks static evidence/protection records, not the unresolved scientific figure issue or a remote manuscript build.
