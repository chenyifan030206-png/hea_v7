# Codex: focused 4.5.1–4.5.4 supplemental literature and evidence-grade search — PLAN ONLY

**Repository:** `chenyifan030206-png/hea_v7`.
**Current branch:** `planning/ch45-ppt-four-subsections-20261029`, stacked on PR14 commit `0712bb9047a62dc1a7d14e3786adc270a9dc8e5f`.
**User's source:** original `10.08.pptx` (9 slides), accurately transcribed in `PPT_SOURCE_MAPPING_AND_DATA_GATES.md`.

Read first:
- `AGENTS.md`, latest `manuscript/PROJECT_HANDOFF_LOG.md`;
- `.agents/skills/hea-v7-literature-discovery/SKILL.md`, `.agents/skills/hea_citation_evidence_gate/SKILL.md`, `local_skills/hea-v7-literature-writing-audit/SKILL.md` and its references;
- this folder's `README.md`, `PPT_SOURCE_MAPPING_AND_DATA_GATES.md`, `FOUR_SUBSECTIONS_EVIDENCE_AND_CITATION_PLAN.md`, and `NEW_16_NONOVERLAPPING_LITERATURE_CANDIDATES.csv`;
- PR14 `manuscript/workflow_audits/ch4_literature_pool_codex_20261029/VERIFIED_LIBRARY.csv`, `FULLTEXT_EVIDENCE_REVIEW.csv`, `CLAIM_TO_SOURCE.csv`, `PENDING_VERIFICATION.csv`, `SOURCE_SEEDS.csv`, `REFERENCE_GRAPH.csv`.

## Scope clarification (binding)

**PPT 4.1–4.4 = formal manuscript 4.5.1–4.5.4, third-level titles under 4.5.** The paper's existing 4.1–4.4 remain independent sections. The previous PR13/PR14 assumption that 4.5 contains only nominal-to-clad chemistry and 4.6/4.7 cover mechanics is superseded for organization. Do not edit manuscript or propose five parallel experimental sections. Preserve four experimental A–D actual specimens. Historical seven-VC Table/section4.4 is a separate authorized consistency issue, NOT resolved by citations.

**STRICT NO-EDIT:** Do not change `manuscript/latex/sections/*`, `manuscript/latex/bib/references.bib`, model/data/experiment/figure/table/PDF files or any old audit baseline. No figure regeneration, re-training, re-selection, repeat tensile requests, re-counting of hardness points, and no PR merges.

## First step: dedup and DOI/JIF identity gates

Compare every one of 16 new proposed DOI items to the **actual latest 34 Chapter1–3 cited DOIs** and **PR14 existing 37 unique DOI items**. This preliminary check found 0 overlaps; independently re-run on current base and ensure no aliases/preprints/duplicate title.

For each, inspect official publisher DOI page, indexed bibliographic metadata and journal official 2025 Journal Impact Factor (Clarivate JIF>=6), with source URL and named JCR year. If official JCR unavailable, `JIF_UNVERIFIED`; do not import or count toward eligible total. Avoid counterfeit journal metrics sites. Nature portfolio official journal-metrics allowed for Nature journals. Record exact article title, all authors, publication date, vol/pages/article number and process/alloy/state.

The primary 16 DOI list is `NEW_16_NONOVERLAPPING_LITERATURE_CANDIDATES.csv`; it is a **publisher identity/abstract verified planning list**, not L3/L4 mechanism approval. Open-access text or user PDFs must actually be read and exact figures recorded to upgrade. Do not claim 16 JIF-passing from DOI alone.

## Evidence tasks by 4.5 subsection

### H01 — 4.5.1 experimental ranking (minimal new citations)

Use PR14 `C05,C12,C18,C19` to support design-method precedent only, if a new citation even proves necessary. Rank agreement in four actual alloys is internal proof from A/B/C/D recorded `T1,T3` and `HV0.2,YS,UTS,A_t`, **not** an external reference question. Produce data-source inventory identifying where PPT table values came from, if local file access allows; if not, mark a source-data gate and do not fabricate an external paper.

### H02 — 4.5.2 local 1 at.% Fe→Co plus D OOD

Try 1–2 focused search passes for a **real, measured, near-identical Fe↔Co 1at.% pair** in FeCoNiCr(AlTi) with other components fixed and observed mechanical effects. The PR14 G07 search previously failed; be willing to report `NOT_FOUND`. Do not substitute broad Cu variation atomistic simulation for that experiment. `N11` npj 2026 is a valid context for composition-dependent local pinning **in simulation** only. Assess D as one observed extrapolation case; find a high-quality work on **ranking stability vs OOD/transfer**, but avoid generic repeats from Chapters1–3 and PR14. Where sources differ, record exact limitations.

### H03 — 4.5.3 dislocation cells, heterogeneity, hardening and fracture

High-priority L3 from the new pool:
- `N02` in-situ neutron diffraction cellular dislocations, DOI 10.1016/j.ijplas.2024.104081;
- `N03` in-situ EBSD/TEM Cantor PBF, DOI 10.1016/j.msea.2025.149096;
- `N05` FCC LMD FeCoNiCrMo segregation and strain hardening, DOI 10.1016/j.msea.2025.149021;
- `N04` hetero-zone deformation, DOI 10.1016/j.actamat.2024.120516;
- `N15` L-DED eutectic HEA fracture SEM, DOI 10.1016/j.jmrt.2025.10.074;
- `N06` B2 microstructure conditional plasticity, DOI 10.1016/j.msea.2025.148420;
- `N07` deformable B2 counterexample, DOI 10.1038/s41467-021-23689-6.

Especially review `N06/N07` vs old PPT shorthand 'all BCC and B2 are high risk'; document exact sample state and morphology. Do **not** rewrite the PPT as universal fact. Verify SEM dimple evidence, cell walls, dislocations using actual figure/paragraph locators, not only abstract phrases. Check whether B/C/D images/EDS/strain curves demonstrate the necessary contrast; document **unsupported** where not measured.

### H04 — 4.5.4 A integrated strength–ductility chain

High-priority `N01` Nature Materials 2018 laser-AM 316L cell-wall/dislocation and sustained hardening; `N02,N03,N04,N05` above. `N09` Acta 2025 heterogeneous non-recrystallized zones may add context; distinguish external post-processed alloy from A as-clad state. Verify original paper figures actually show intermediate slip/rotation/twinning, but do **not** assert A twinning/HDI backstress without corresponding original A microscopy. Avoid L12 discussion and any supposed A TEM-confirmed coherent precipitates.

### H05 — missing actual experiment-related background

PR14 `A04` full-text Nature Communications 2025 (Ti segregation/cellular hardening in LPBF NiCoCrTiAl), `A09` MSEA 2025 DED/SLM AlCoCrFeNiTi (abstract only), `C23` SS316 dilution (abstract only), `C24` FCC/B2 multi-layer grain gradient need L3. These are high-value existing sources; prioritize upgrading them rather than duplicating the same mechanisms with less relevant papers.

## Explicit scientific data gates independent of literature

- PPT Slide3 `A_t(A)=26.61%` differs from earlier certified `A total EL=75.5%`; B PPT=.60% differs older=.7%. PPT B/C hardness assignment conflicts with some prior summaries. Locate final unaltered raw data, original laboratory results and independent central-area ten HV0.2 points; do not overwrite sources based only on slides.
- `delta_sigma = UTS−YS` is only a capacity proxy; obtain actual true stress/strain curves before calling it a strain-hardening rate. Check `eps_UTS` and `A_t` labels versus their measurement definitions.
- D `T3=.971` and A_t highest in PPT: **one external-domain ranking validation**, not proven global generalization. D is also outside narrow Ni/(Al+Ti) upper bound; document exact domain criterion. `T5` is domain support, not a Pareto optimization objective.
- No paper can support OUR actual ranking, local Fe-Co 1at.% result, EDS or XRD measurements; those must be traced to project data.

## Additional literature mining if the 16 candidates are insufficient

Only search two focused new branches beyond the preliminary 16:
1. **FCC L-DED/LMD Fe–Co–Ni–Cr–Al–Ti or close alloy** with 316L substrate, actual post-deposition fracture SEM, monotonic stress-strain, dislocation/cell or EDS phase segregations in the as-clad state. Search 2022–2026 Acta Materialia, MSEA, International Journal Plasticity, Journal of Alloys and Compounds, Journal of Materials Science & Technology, Nature Communications.
2. **Design robustness / small composition perturbation with observed alloy experiment** and controlled element exchange; do not accept simulated 10–90at.% trends as 1at.% experimental evidence.

Use references of highest L3 PR14 seeds `A04`, direct MSEA papers `N03,N05`, Nature Materials `N01`, and fracture source `N15` to mine one backwards/forwards step. Log every search and edge. Stop if two successive targeted searches add no genuine source that resolves a specific missing claim; never pad 4.5 with irrelevant articles.

## Deliverables — in a separate draft PR, planning evidence only

Create `manuscript/workflow_audits/ch4_5_ppt_literature_codex_20261029/`:
1. `PPT_TO_FORMAL_OUTLINE.md` : source slides → four formal 4.5.x sections, no 4.1–4.4 overwrite.
2. `NEW_CANDIDATES_JIF_AND_DOI.csv` : independent bibliographic identity/JIF pass or unverified status for 16 + any real additions, excluding Ch1–3 and PR14 duplicates.
3. `FIGURE_LEVEL_EVIDENCE.csv` : top eight L3 papers' exact pages/section/figure, actual alloy, process, test state, experimental-vs-simulation, observed response and limitations.
4. `SECTION_4_5_CLAIM_SOURCE_MATRIX.csv` : PPT observation/statement → primary A–D raw evidence locator; independent published supporting paper; required wording boundaries; whether sufficiently supported.
5. `B2_RISK_CONDITIONALITY.md`: microstructural state, size, fraction, continuity and B2 behavior; prohibit blanket phase condemnation and unjustified Al+Ti universal threshold.
6. `DATA_DEFINITION_MISMATCHES.csv`: untouched PPT vs certified tensile/HV test definitions, source filename/date, required provenance determination; *no speculative fix*.
7. `GAPS_AND_STOP_REASON.md`: explicitly report remaining 1 at.% experimental comparator, SS316 dilution L3, measured as-clad mechanism and strain-rate datasets.
8. `BIB_PROPOSALS_UNAPPLIED.bib` : ONLY sources with all author/title/DOI/official-JIF and specific L3-checked argument; mark unresolved excluded/held separately.
9. `SEARCH_LOG.csv`, `REFERENCE_GRAPH_SUPPLEMENT.csv`, `README.md`, updated project handoff with new planning status.

Do not publish restricted PDF bytes, licensed article prose or unauthorized images. No active source files, formal PDF, figure/ML/data, old audits or old PRs may be edited. Submit a Draft PR stacked on this plan and PUSH it; report actual count of independently verified JIF-passing sources and L3 paper-specific mechanisms, all blockers. No merging.
