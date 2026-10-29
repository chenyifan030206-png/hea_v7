# Corrected 4.5.1–4.5.4 evidence chain and supplement decision

Read first `PPT_SOURCE_MAPPING_AND_DATA_GATES.md`, PR14 `manuscript/workflow_audits/ch4_literature_pool_codex_20261029/`, and `NEW_16_NONOVERLAPPING_LITERATURE_CANDIDATES.csv`. All planning below based on *actual PPT slide contents*, prior author-approved A–D work, and the PR14 validated 37-paper literature pool. Formal manuscript remains unchanged.

## Scope correction

PPT labels 4.1–4.4 represent **formal Section 4.5 third-level 4.5.1–4.5.4**. Previous PR13 plan treated 4.5 solely as 'composition transfer and phase constitution' and reserved 4.6–4.7 for mechanical results. That old outline **does not represent the final experimental organization**. Composition transfer, XRD, SEM/EDS and hardness/tensile/fracture are nested evidence supporting these four 4.5 subsections, not new parallel 4.6/4.7 content. Do not silently rearrange 4.1–4.4 or draft new prose.

### 4.5.1 Multi-task ranking and experimental validation (PPT slides 2–3)

**Logical sequence:** existing 4.4 frozen surrogate Pareto / A–D role selection (design-side) → four candidates actually fabricated with matched test roles → predicted relative T1 order versus measured HV order, separately T3 versus *observed elongation rank* → show where relative order works and where ordering cannot assert absolute property accuracy → state paired discrimination rather than numerical point prediction.

**PPT:** T1 B(.844)>C(.712)>A(.541)>D(.434), HV 472.60>399.92>376.77>288.44. T3 D(.971)>A(.751)>C(.396)>B(.349), A_t 42.83>26.61>8.69>.60% **as slide states**, all pending original source verification.

**LIT DECISION:** PR14's C05 feature-engineering-and-discovery, C12 constrained/Pareto methodology, C18/19 process/feedback precedents adequately frame prior ML design; no NEW external paper is required to prove our **own observed rank**. Cited experiments cannot validate it. 4.5.1 requires primarily internal source trace, cross-composition hardness and elongation tables. Separate from 4.4's seven-VC obsolete queue.

**GO:** Existing pool adequate as background. **NO-GO** for interpreting 4 measurements as statistical generalization or claiming 4.4's old seven VCs were tested.

### 4.5.2 Compositional sensitivity and transferability (PPT slide 4)

**Logical sequence:** B=VC1 and C=VC5 same Ni/Cr/Al/Ti; `Fe25 Co19→Fe24 Co20` changes only 1 at.% → compare T1/HV matching direction AND yield/UTS/hardening capacity/elongation diverging → why T1+T3 should not collapse into one strength score → D=VC6 outside near-domain/narrow window, high T3 and high observed strain → **one OOD role-based rank transfer check**, not demonstrated universal model generalizability.

**LIT NEED:** external proof of **local chemical variability altering dislocation resistance** (N11 Zhang 2026 npj) is useful but is SIMULATED FeNiCrCoCu with broad Cu compositions, not a close 1 at.% Fe↔Co measured comparator. PR14 G07 remains genuinely unmet. Related calibration/admissible-domain materials research is already in PR14; do not add more generic ML reviews.

**GO:** structure and evidence rationale using primary project B/C/D tests; literature *mechanistic analogy only*. **NO-GO:** exact external 1 at.% causal proof/claim of generalized performance across many OOD candidates.

### 4.5.3 Microstructural origins of deformation and fracture (PPT slides 5–7)

**Sequence:** first distinguish the A–D XRD FCC-dominant evidence and actual SEM/EDS grain/cell contrasts → separate B vs D ductility extremes and C intermediary by **engineering/true stress–strain curves and observed fracture morphologies** → initial yield resistance and sustained work-hardening capacity (do not confuse delta_sigma and dσ/dε) → use independent direct studies to explain possible dislocation storage/cellular barriers and heterogeneous stress redistribution → bounded materials interpretation (no direct TEM, if not obtained) and limitations due to defects.

**NEW sources priority**: N02 International J Plasticity 2024 (in-situ neutron dislocation-cell wall storage), N03 MSEA 2025 149096 (in-situ EBSD/TEM Cantor), N05 MSEA 2025 149021 (laser-deposited FCC FeCoNiCrMo cellular stress), N04 Acta 2025 120516 (hetero-zone internal stresses), N10 Acta 2024 119413 (dislocation residual stress maps), N12 JAC 2025 180999 (crack initiation mechanisms in BCC+B2 LPBF adjacent example), N15 JMRT 2025 fracture SEM of laser DED AlCoCrFeNi2.1, N13 S&CT 2025 G/R/CET as a solidification contextual link.

**B2 boundary:** PPT 'all BCC/B2 high risk' is scientifically too broad. For coarse/continuous B2 in specified AlTi-rich LDED, embrittlement is a possible observation (existing Ch1 Gerdt), but N06 MSEA 2025 148420 and N07 Nature Communications 2021 show sufficiently tailored B2 can accommodate deformation/aid fatigue or tensile plasticity in different processing states. Describe **morphology/fraction/continuity+matrix compatibility** conditional risk instead of intrinsic universal brittleness. Neither paper proves A–D has B2; cannot assert Al+Ti ~10at% universal cutoff.

**Evidence limits:** no dislocation imaging in A–D ≠ experimental proof of multi-stage dislocation storage; EDS chemical contrast must be quantified by actual maps/line scans. Fracture SEM should distinguish dimples/cleavage vs failed interlayer bonding/pores, not simply call every brittle fracture a B2-caused mechanism.

### 4.5.4 Strength–ductility synergy: A integrated state (PPT slide 8)

**Sequence:** A's verified nominal composition + actual coating chemistry → FCC-dominant XRD and representative mixed cellular/columnar microstructure → yield onset/sustained work hardening from *measured* strain curve → compare with B/C/D and A fracture dimples → articulate plausible coexistence of solid-solution resistance, cellular substructure and spatial plastic accommodation → bounded design principle: coordinated phase compatibility, strength/ductility ranking and defect-sensitive laser-clad transfer.

**NEW sources priority:** N01 Nature Materials 2018 cellular-hierarchical 316L and work hardening; N02 in-situ dislocation networks; N03 MSEA Cantor in-situ strain rotation and twinning; N05 MSEA Mo-tuned LMD; N09 Acta 2025 hardening in heterogeneous regions; N04 Acta 2025 heterozone; N14 MSEA 2025 interlayer history and response. These are **external physical precedents**; no unobserved twinning, back-stress value or coherent nanoprecipitate mechanism may be claimed for A.

**High priority project-data mismatch:** slide A_t(A)=26.61% versus earlier frozen A total elongation 75.5%; slide B=.60% vs earlier B=.7%; slide B/C hardness identities and test protocols require trace. No text editing until author/frozen-source data reconcile; fixed 10-position HV0.2 middle-layer selection rule remains binding.

## PR14 existing sources to reuse (not new)

- `A04` Nature Communications 2025, DOI 10.1038/s41467-025-56710-3: LPBF NiCoCrTiAl cellular dislocation / tensile L3: **highest existing directly relevant mechanism source**.
- `A09` MSEA 2025, DOI 10.1016/j.msea.2025.148303: DED vs SLM AlCoCrFeNiTi, same element set but only L2 abstract; **prioritize L3**.
- `C20` MSEA 2025, DOI 10.1016/j.msea.2024.147626: Al-content/columnar cell link.
- `C22` Applied Surface Science 2025 DOI 10.1016/j.apsusc.2025.163085: Ti-dependent laser clad AlCoCrFeNiTi.
- `C23` S&CT 2025 DOI 10.1016/j.surfcoat.2025.131828: SS316 dilution, **L2 only, pending full text**.
- `C24` S&CT 2025 DOI 10.1016/j.surfcoat.2025.132885: multilayer solidification gradient, pending L3.
- `C25` JAC 2025 DOI 10.1016/j.jallcom.2025.181630: Al phase/crack/hardness link.
- `C27` JAC 2025 DOI 10.1016/j.jallcom.2024.177360: LDED phase/mechanical comparisons and fracture background.
- `C12` npj Comp Mat 2023 DOI 10.1038/s41524-023-01006-7: constrained optimization method, mainly previous 4.4.
- `C16/C17`: adjacent-domain ML feedback context, not strength/deformation direct evidence.

## Desired evidence matrix and figures (PLANNING, NOT authorizing creation)

- **4.5.1** one A–D paired table of `T1,T3,HV0.2,YS,UTS,elongation,T4,T5,AD`; empirical rank comparison and standard measurement context; no predicted absolute HV from T1.
- **4.5.2** controlled B↔C paired chart, T1/HV/UTS/YS/Δσ/elongation, and D OOD evidence with exact proximity model; no combined undifferentiated percent comparison.
- **4.5.3** engineering/true stress–strain and measured work-hardening rate (if available); SEM/EDS microstructure and fracture-side-by-side B/C/D; observed data first, literature mechanism second.
- **4.5.4** A microstructure/tensile/fracture integrative schematic (clearly marked conceptual) + compare measured actual A to role extremes. No fabricated TEM/EBSD images and no new formal Figure or Table during this plan.

## Priority and stop condition

Priority-0: cross-check PPT-vs-formal data and phase/hardening mechanism evidence `N01,N02,N03,N04,N05,N06,N07,N15`; upgrade useful sources to specific L3 figure/section proof. Priority-1: `N08,N09,N10,N11,N12,N13,N14`; Priority-2 `N16`. All 16 DOIs were programmatically checked against PR14 37 and PR12 Ch1–3 34: **zero overlap**. Journal JIF 2025 eligibility remains to verify against official JCR, particularly Elsevier/JMRT; any unknown must remain PENDING not count as qualifying. No scientific manuscript edits now.
