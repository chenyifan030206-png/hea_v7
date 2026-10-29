# Fourth-chapter literature-pool **planning only** — 2026-10-29

**Frozen source baseline:** Draft PR #12 commit `cfe8ef97eb56f9719300d48b4ed93224938845a4`. This plan does **not** edit active LaTeX, bibliography, figures, tables, ML models, or experimental data. Target in this phase: Sections 4.1–4.3 already written; **next two sections are 4.4 and 4.5**. Reserve possible 4.6–4.7 demands without drafting them. All PRs remain unmerged.

## 1. Scientific narrative map: paragraph, image, observation, evidence, implication

| Section / figure | Progression required in manuscript | External literature's exact job | Internal evidence source (never replace with external source) | Priority |
|---|---|---|---|---|
| **4.1 Fig4 (a,b,c)** | Heterogeneous composition coverage → wide response distributions/high-value tails → different threshold balance → strongly imbalanced multilabel phase information → why task-wise data instead of complete-case intersection. | C01 Borg (multi-source records/processing), C02 Ma (heterogeneous ML workflows), C03 Liu (phase label and OOD differences), C09 He (phase categories). | Fig4 source releases n=530/1067/538/617/4957; HV threshold, positives, phase counts. **Figure4a global-dedup task ownership and 27.5% local density are open**. | A |
| **4.2 Fig5 + Fig6** | Relative feature optimization gain by task (why YS/UTS gain exceeds HV) → OOF metrics + tail residuals → precision-recall/correct retrieval for high-HV/YS/UTS → EL negative-class/calibration concerns → phase rare-label sensitivity. | C02 Ma (validation), C04 Zhang (new elemental descriptors), C05 Zhang JMST (task-feature and downstream discovery), C03 Liu (interpolation vs OOD). | Actual six frozen models, final OOF predictions, PR-AUC micro vs label-specific, confusion matrices/calibration. **No external source validates our numeric model scores.** | A |
| **4.3 Fig7** | Observe top-ranked actual SHAP features for all six tasks → show dependence pattern and direction → connect to *plausible* size/modulus/VEC/phase mechanisms → separate model attribution from physical experimental proof → explain Al/Ti and safety roles. | C06 Tao (SHAP-to-design practice), C07 Zhao (interpretable phase descriptors), C08 Brodie (B2 phase stability), C10 MSEA generative study (size/enthalpy features). | Actual Fig7 SHAP rankings and dependence plots; no invented order. Strongest plotted correlations are **associations** not verified causal metallurgy; no A–D nanocoherent L12 proof. | A |
| **4.4 Fig8/Fig9/Table validation** | Constrained 75,885 candidate space → 978 rank-0 and other front trends → high score vs near/OOD domain separation → Pareto keeps response tradeoffs → **four A–D experimental roles** (not old seven VC) → limitations of extrapolation and balance. | C11 Alvi Acta, C12 Khatamsaz npj, C13 Kamat Acta, C15 ab initio Pareto, C16 Tan npj, C17 Feng npj; sources prove precedent **only**. | Frozen candidate registry, composition bounds, four A–D scores, T1–T4 Pareto, T5 independent AD context. **Current GitHub 4.4 still has obsolete 7 VC lines / Fig9 / table; this is author-consistency blocker.** | A |
| **4.5 EDS+SEM+XRD; to be prepared** | Nominal A–D vs measured coating chemistry → substrate dilution / composition transfer and vertical spatial gradients → G/R solidification and cellular/columnar competition → XRD FCC-major vs possible weak other phase → A/B/C/D directional comparison; where possible link to 4.3/4.4 predictions without conflating nominal and actual chemistry. | C20 Zhu MSEA, C21 Zhang JAC, C22 Zhuang Applied Surf Sci, C23 SS316 dilution S&CT, C24 FCC/B2 multilayer S&CT, C25 JAC Al, C08 B2 Acta. | A–D original EDS, SEM, XRD, melted layer/selected middle representative region, CuKa peaks. Local alloys are on 316L. Experimental peaks alone can't prove nanocoherent L12 or B2 absent at all scales. | A |
| 4.6 (reserved) | Matched middle-layer 10 HV0.2 points → tensile RP0.2/UTS/EL and fracture → compare internal 1 at.% Fe→Co perturbation VC1→VC5 with no false causality. | C25, C26, C27 and additional ductile/brittle fracture research to be acquired. | A~376.770±8.981, B~399.92 HV0.2; A UTS922.2MPa EL75.5% / B UTS719.9 MPa EL0.7% etc; every candidate test and unit verified from originals. | B |
| 4.7 (reserved) | Return to feature-meaning, AD and compositional transfer; state bounded empirical transfer criteria; do not assert completed active learning without real new experiments. | C11–C17 + Codex search for cross-domain experimental feedback. | Frozen A–D observations and actual model-vs-experiment records. | B |

## 2. Exact first-three-chapter exclusion policy

PR#12 Chapters 1–3 contain **34 unique citations**. All 27 items in `CANDIDATE_PUBLISHER_VERIFIED_27.csv` were DOI-normalized against these 34: **zero DOI overlaps**. Re-run this gate against local formal source before any final citation insertion (the published PDF may differ from older branches). Authors with multiple *different papers* are allowed (e.g. Alvi 2025 Acta is NOT Alvi 2025 npj).

Current 4.1–4.4 nonetheless already reuse previously cited Chapter1–3 paper keys:
- 4.1: `Alvi2025_UncertaintyAwareHEA`, `Liu2025_MLCladdingStrengthDuctility`
- 4.2: `Li2016_TRIPHEA`
- 4.3: `Varvenne2016_StrengtheningFCC`, `Li2016_TRIPHEA`, `Li2019_LCOStrengthening`, `Sohail2025_FeNiCoAlTaML`, `Gao2024_LW_RHEA`
- 4.4: `Rao2022_MLHEADiscovery`, `Schultz2025_ApplicabilityDomain`
No change is authorized now. During eventual text audit, a *different verified paper and matching independent claim* is preferred over repeating these, but do NOT fake new citations just to make the reference number increase. The original first-use number is correct if a unique paper is legitimately reused.

**Existing non-overlapping references in 4.1–4.3 are not automatically accepted**: some journal IFs may be below the author's >=6 threshold; some entries are reviews or have only L1/L2 support, and Fig7 causal overreach requires source-level checks. Keep and reassess their citation fit rather than silently deleting source text in the planning stage.

## 3. Seed origin and reach

USER-PROVIDED FULL PDFs available for provenance tracing in this conversation include:
- `s41524-025-01597-3.pdf` (He, dual FCC/BCC RHEA); used for tracing Brodie 2024 B2 stability and Borg 2020 MPEA data.
- `s41524-025-01811-2.pdf` (Alvi incomplete multi-task properties); its references lead to Alvi 2025 Acta hierarchical BO / Khatamsaz multiobjective workflows.
- `1-s2.0-S0921509325010123-main.pdf` (Liu et al. MSEA 2025, **cited in Chapter1 so excluded as new Chapter4 reference**); its reference list includes Borg 2020.
- `1-s2.0-S0921509326002182-main.pdf` (MSEA 2026 generative ML RHEA); its reference list includes Zhang et al. 2024 JMST feature optimization.
- `s41524-025-01568-8.pdf` (Tan, ML-HT NiCoCrAlFe) and `s41529-025-00709-0.pdf` (Feng, coating ML) directly available.
- `s41524-024-01457-6.pdf` (Gao, but **already cited in Chapter2**, exclude).
- `s41586-025-09160-2.pdf` (Sohail, but **already cited in Chapter1**, exclude).
Other user-supplied PDFs can be mined as seed references if they satisfy exact DOI chain and are tracked. The user PDF itself is not automatically a new citation when its DOI is in Chapters1–3.

## 4. Evidence and impact-factor thresholds

- Journal JIF **>=6** checked by *journal-level 2025 JCR*, not CiteScore, H index, and never by article citation counts. Core screened journals: npj Computational Materials 13.1, npj Materials Degradation 7.5, Scientific Data 7.2 (official Nature portfolio 2025); J. Mater. Chem. A 9.2 (RSC 2025); JMST 16.8 (journal statement); Acta Materialia ~10.7, MSEA ~6.4, JAC ~6.7, Surface & Coatings Technology ~6.9, Applied Surface Science ~6.6 (verify official data when finalizing; journal-site metrics can change).
- Candidate rows reached **L1 DOI identity + L2 publisher abstract** (not L3/L4 for direct mechanistic/quantitative manuscript sentences). Uploaded PDF availability may allow Codex to upgrade to L3 with page/figure tracing. All 27 entries must be checked for exact title, full author list, publisher DOI, year/volume and relevant abstract or full-text statements.
- Study relevance is graded A (direct discipline/method/processing evidence) or B (adjacent-system analogy); A/B is NOT a claim that the studied alloy or fabrication matches our A-D. PROCESS and STATE are mandatory comparison fields before adding a citation.
- Internal dataset statistics / experimental results are cited to frozen internal figures and data, not external publications.

## 5. Non-literature blocking gates

**HIGH:** Section4.4 currently discusses seven legacy validation entries; the authorized project mainline has only A=VC-4, B=VC-1, C=VC-5, D=VC-6. D lies outside the narrower Ni/(Al+Ti)<=5 preferred window. No planning literature can justify silently presenting seven as experiments. Codex must produce a separate author-approved 4.4 correction plan before drafting.

**HIGH:** Section4.1 Figure4a v4 plotted tasks have a global-deduplication task membership issue; do not build precise medians on flawed traces until fixed separately.

**MEDIUM:** EL-good threshold ±1 percentage point has 13/617, so “阈值附近具有较充分的样本密度” cannot be claimed without a defined threshold/density standard; evidence wording review distinct from literature.

**HIGH:** 4.3 SHAP ranks and dependence directions must reflect actual Figure7 panels, not invented materials mechanism; separate nominal from actual coating phase; no A-D nanocoherent precipitation without direct evidence.

## 6. Outputs for this planning phase
- `CANDIDATE_PUBLISHER_VERIFIED_27.csv` : 27 distinct, direct DOI-verified, first-three-chapter-excluded candidates.
- `CODEX_DISCOVERY_AND_FULLTEXT_BRIEF.md`: prioritized missing evidence tasks, planned seed-reference graph, L0–L4 gates, delivery schema and stop criteria.
- No active manuscript edit, no new BibTeX entry insertion, no PDF compilation or PR merge.
