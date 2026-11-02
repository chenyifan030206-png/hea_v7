# Section 4.1: independent, figure-grounded citation audit — 2026-10-29

**Review baseline:** Draft PR #16 exact commit `c74c82604679347733f3d3889764ed89720e223e`. The full existing 4.1 author-polished five paragraphs were re-read from `manuscript/latex/sections/04_results_discussion.tex`; the 4.1 source and active `references.bib` remain untouched in this review. This is a bibliographic EVIDENCE decision, not permission to rewrite author's prose.

## 1. Overall literature-pool sufficiency

PR14: 37 DOI-identical screened sources, **21** originals or data descriptor with publisher-documented 2025 JIF >=6, **15** JIF not verified, **1** review excluded. PR16: 16 new DOI-disjoint candidates, **3** official 2025 JIF>=6 (N01,N07,N11), **13** JIF unverified. Therefore totals: **53 unique**, **24 strictly JIF-passed**, **28 JIF pending**, **1 excluded review**. L3 full-text claims: PR14 21, PR16 4 additional = **25**, with 1 new simulation N11; L4 external quantitative validation 0. Confirm on source row IDs before claiming approval across disciplines.

**Decision:** **GO for citation selection and paragraph-specific review of 4.1–4.3**. **NOT GO for strong experimental mechanism claims in 4.5.3–4.5.4**: top-eight access target met only two, direct 1 at.% Fe→Co comparator absent, no A–D measured cell-wall dislocation/backstress or complete hardness selection source. Additions must be targeted; no third broad search wave.

## 2. Exact 4.1 author text and citation roles

### Paragraph 1 — literature data heterogeneity and missing records

Current:
`\cite{SmallDataMaterialsML2023,Alvi2025_UncertaintyAwareHEA}`

- **Xu et al., npj Computational Materials 9:42 (2023), 10.1038/s41524-023-01000-z**: real accessible **review**. It supports small data, heterogeneous collection and imbalanced materials learning; not original dataset research. Its 2025 journal JIF passes 13.1. **Retention is a deliberate one-review exception** to original-research preference. No Chapter1–3 repeat.
- **Alvi et al., npj Computational Materials 11:306 (2025), 10.1038/s41524-025-01811-2**: excellent evidence of incomplete multi-property labels, but the same DOI was already cited in Chapter2. In a later separate claim, replace by **Borg et al. Scientific Data 7:430 (2020), 10.1038/s41597-020-00768-9**, paper ID C01: original Data Descriptor with L3 publisher full text, 2025 official JIF 7.2. Its Data Records section explicitly notes missing grain size/interstitials/other reported properties, mixed test conditions and source issues. This is an authentic direct HEA/MPEA corpus precedent, not proof of our six release counts.

**Proposed P1 cite group**:
`\cite{SmallDataMaterialsML2023,Borg2020_MPEAPropertiesPhases}`
Alternatively Borg alone if author requires *strictly original research with no review*. Cite order is determined by first use at build.

### Paragraph 2 — Figure4a composition coverage

Current: no external `\cite`. **CORRECT, retain**. Fe–Co–Ni–Cr/Al+Ti/panel median-IQR observations must follow internal plotted source, not any external article. **Open blocker**: Figure4a v4 global dedup assigns overlapping compositions to first-seen task, and drops undefined ratio rows; cannot certify exact full membership trajectories until repaired. The appearance of 6 tasks vs 5 visible legend groups (hardness duplicated) also requires caption alignment. Do not add a paper to disguise this data bug.

### Paragraph 3 — high-value mechanical-property tails and task differences

Current:
`\cite{CompositionHardnessHEA2023,Liu2025_MLCladdingStrengthDuctility}`

- **Li et al., J Alloys Compd 967:171735 (2023), 10.1016/j.jallcom.2023.171735**: original publisher abstract/Highlights explicitly treat HEA hardness **regression and classification**; strong local fit for HV-continuous/HV-high distinction. Its *2025 Clarivate JIF official named/year proof* is NOT in previous source registry. Third-party 2025 estimates near 6.7 are indicative but not an official pass. **Conditional retain pending independent official JCR evidence**, not automatically certified.
- **Liu et al., MSEA 943:148788 (2025), 10.1016/j.msea.2025.148788**: originally authored physical laser-clad strength/ductility ML case, but **already cited in Chapter1**. Replace with **Zhang et al. npj Computational Materials 11:75 (2025), 10.1038/s41524-025-01560-2**, PR14 C04. This work has L3 publisher text for experimental phase **classification** and hardness **regression**, JIF 13.1, and no Ch1–3 DOI repeat. NOTE: it is **not** empirical validation of our separate YS, UTS, EL-good labels. If author wants direct proof for strength-versus-elongation objectives, another primary paper specifically on both is required and exact methods must be checked; do NOT falsely claim Zhang demonstrates combined multioutput HEA tensile model.

**Proposed P3 citation group (conditional JAC):**
`\cite{CompositionHardnessHEA2023,Zhang2025_ElementalNumericHEA}`
**Strict official-JIF-only fallback:** cite Zhang alone, as a directly relevant method precedent, without inventing model scope. Existing results/threshold counts must cite Fig4 and internal source, not Zhang.

**Separate wording scientific blocker:** Original conclusion says `充分发挥多目标任务学习的优势`. Six separately trained task-specific surrogates + a later multiobjective decision layer do NOT equal jointly trained multitask learning. Minimal **author-review-only** suggestion is `体现分任务多目标筛选的优势`; no source wording changed in this PR.

**Separate data blocker:** `27.5% 工作阈值附近具有较充分的样本密度`: previous actual EL records within ±1 percentage point: 13/617 (~2.1%). No source-defined interval/density benchmark to call '较充分'. Must quantify a predeclared near-threshold neighborhood or narrow the phrase; new external citations cannot prove current internal sample density. The statement `在阈值附近仍有样本分布` is a minimal future author-visible alternative, not applied now.

### Paragraph 4 — phase labels and coexistence

Current:
`\cite{Guo2025MLPhaseFramework,Wu2025GANPhasePrediction,B2AnalyticalParameterHEA2025}`

- **Guo & Xu (2026), Annals of Data Science, 10.1007/s40745-025-00657-1**: DOI and title are real. However there is no authoritatively verified **2025 Clarivate JIF>=6** for this journal in the current pool. Online non-official ranking pages **disagree**, so DO NOT call the journal approved merely because one ranking gives a number. Replacing it with higher-confidence original research improves section fit.
- **Wu et al., Physical Chemistry Chemical Physics 27:717–729 (2025), DOI 10.1039/D4CP04496G**: real original; **RSC official 2025 JIF=3.0**, so **FAILS strict >=6 criterion**. Moreover its dataset categories IM/SS/amorphous are mutually exclusive in original dataset; it does NOT demonstrate that one bibliographic record has all simultaneous multi-label tags. **Remove from this paragraph's eligible core set.** RSC official https://www.rsc.org/publishing/journals/pccp
- **Oñate et al., JAC 1022:179950 (2025), DOI 10.1016/j.jallcom.2025.179950**: verified correct DOI and related work on **B2 distinguishing ordered from disordered BCC and multiclass prediction**. Valid specific physical concern, but 2025 JIF needs named official proof for strict filter; retain as conditional additional evidence only.

**Better externally source-backed 4.1 phase precedent (existing PR14 pool, no Chapter1–3 overlap)**:
1. **He et al., npj Computational Materials 11:105 (2025), DOI 10.1038/s41524-025-01597-3**, PR14 C09, original, 2025 official JIF13.1, **L3 user full PDF pp.4–6 Figs4–6**: separate solid-solution/multiphase filters and actual BCC/FCC coexisting structures, plus limitations of grouping multi phases. Does not use the same SS/BCC/FCC/B2 nine-label multilabel encoding.
2. **Zhao et al., Journal of Materials Chemistry A 12:2807–2819 (2024), DOI 10.1039/D3TA06402F**, PR14 C07, original, 2025 official JIF9.2, **L2 publisher abstract** (fulltext JIF verified, *not L3*): explicit solid-solution/IM and single vs mixed FCC/BCC group distinction with experimental checks. It does not establish our observed phase-record chord cooccurrence counts.

**Proposed P4 citation group**:
`\cite{He2025_BCCFCCDualPhaseRHEA,Zhao2024_InterpretablePhaseDescriptors}`
If author requires B2-specific original record, include Oñate only once its official JIF is established and distinguish phase-specific contribution. The chord links and numerical phase frequencies are internally supported by Fig4 and source CSV, **not** externally verified by He/Zhao.

### Paragraph 5 — synthesis

No external cite needed: this is the paper's own figure-based interpretation, and forward linking to 4.2, **provided Fig4a plotting evidence issue is addressed**.

## 3. Integrity requirements and exact new references

- See `CURRENT_SEVEN_CITATIONS_AUDIT.csv` for seven DOI/source decisions.
- See `NEW_PAPERS_BIB_PROPOSALS_UNAPPLIED.bib` for publisher-identity-verified Borg, Zhang, He, Zhao entries. Check local duplicate DOI before insertion (including title aliases and old BIB_PREP).
- **Do not count 2025 JIF publisher info for npj/Scientific Data/RSC as evidence for JAC or Annals of Data Science.**
- If author approves proposed three citation group swaps, create separate author-reviewable citation-only patch and run XeLaTeX→BibTeX→XeLaTeX→XeLaTeX in current formal manuscript. Preserve all author scientific prose; two blocked statements require explicit author consent for any changes.
- Track exact first-use chronological order and numeric citation group order **from actual compiled PDF**, not guessed source position; ensure none of new DOIs are already in Chapter1–3 (checked against 34 original DOIs and current formal source).
- No 4.2–4.7, experiments, figure, model or candidate changes. No PR merging.

## 4. Reviewer verdict

**4.1 reference *availability* is sufficient**: Borg (original, L3), Zhang (original, L3), He (original, L3), Zhao (original, L2), plus optionally Xu review (context) / Li JAC conditional (hardness original). **Current seven references are NOT publication-ready under the strict user gate** due to repeat references (Alvi/Liu), one officially low JIF (Wu), one no robust official 2025 JIF (Guo), and the mismatched type of phase-class evidence. Bibliography metadata itself is mostly sound and should not be incorrectly called fabricated. The main 4.1 content's two factual/terminological gates remain explicitly open. This audit is a review plan, not a re-written 4.1.
