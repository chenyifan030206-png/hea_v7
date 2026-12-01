# Manuscript-specific title and caption proposals
Baseline: PR #61 / ab909fbd660a18bd1426a72bd46131ca49c88b31. Historical proposal baseline; statuses below reflect the author-approved integration.

## Paper title — AUTHOR_APPROVED_FINAL_TITLE

Approved 2026-12-01: **Machine learning-assisted multi-objective composition design of laser-clad Fe–Co–Ni–Cr–Al–Ti alloys for strength–ductility synergy**

面向强塑性协同的 Fe–Co–Ni–Cr–Al–Ti 激光熔覆合金机器学习辅助多目标成分设计。

Machine learning-assisted denotes ML-assisted materials design; multi-objective composition design refers to combining task responses, Pareto sorting and applicability-domain-assisted screening. Laser-clad Fe–Co–Ni–Cr–Al–Ti identifies the material and process; strength–ductility synergy is the design goal.

Historical alternatives only (not active candidates):
Author preferred: Multi-objective design of laser-clad Fe–Co–Ni–Cr–Al–Ti alloys using machine learning
Recommended refinement: Multi-objective composition design of laser-clad Fe–Co–Ni–Cr–Al–Ti alloys using machine learning
Rationale: composition clarifies the optimized variable and distinguishes alloy design from process-parameter optimization. Alternative, more specific method: Machine learning-guided multi-objective composition screening for laser-clad Fe–Co–Ni–Cr–Al–Ti alloys.

## Section headings — AUTHOR_APPROVED_HEADINGS_INTEGRATED, 2026-12-01
The author-approved headings below are now the formal manuscript headings.
|Section|Heading|
|---|---|
|1|Introduction|
|2|Multi-objective screening framework|
|3|Materials and Methods|
|3.1|Data collection and task definition|
|3.2|Descriptor construction and feature selection|
|3.3|Surrogate modelling and evaluation|
|3.4|Composition screening and selection|
|3.5|Laser cladding and characterization|
|4|Results and Discussion|
|4.1|Dataset coverage and characteristics|
|4.2|Model performance|
|4.3|SHAP analysis|
|4.4|Pareto fronts and candidate selection|
|4.5|Experimental validation and strength–ductility mechanisms|
|5|Conclusions|

## Figure captions — FIGURE_CAPTIONS_INTEGRATED
The numbered entries below preserve the historic proposals. Exact integrated captions and evidence: manuscript/workflow_audits/title_heading_caption_integration_20261201/FIGURE_CAPTION_CHANGE_MAP.csv.
1. Workflow for multi-objective composition screening and laser-cladding validation of Fe–Co–Ni–Cr–Al–Ti alloys. T₁–T₄ are the Pareto objectives; T₅ denotes applicability-domain support for candidate review.
2. Shared descriptor pool and task-specific feature selection. O1, descriptor assembly; O2 and O3, Spearman correlation pruning (τ = 0.95 and 0.975, respectively); O4, ExtraTrees importance ranking; O5, GA-style pilot search. Numbers indicate retained features.
3. Benchmark scores of the candidate models for the six prediction tasks. Red and grey bars denote selected and comparator models, respectively. The phase-risk panel uses micro-averaged PR-AUC.
4. Dataset coverage and property distributions. (a) Composition and derived descriptors; thin lines, shaded bands and thick lines denote individual records, task-level coverage and central trends, respectively. (b) Mechanical property distributions and classification thresholds (dashed lines). (c) Phase-label counts and co-occurrence.
5. Model performance before and after feature selection. Bars show the baseline metric (FS0) and out-of-fold gain; numbers indicate descriptor reduction. Metrics: R² (hardness regression), PR-AUC (binary classification) and micro PR-AUC (multilabel phase classification).
6. Out-of-fold performance of the six surrogate models. (a1) Hardness regression and residuals; (a2) HV-high; (b1, b2) UTS-high and YS-high; (c) EL-good; (d) multilabel phase classification.
7. SHAP analysis of six prediction tasks. (a) HV regression; (b) HV-high; (c) UTS-high; (d) YS-high; (e) EL-good; (f) phase-risk. Each panel shows feature importance and representative dependence plots.
8. Distribution of candidate compositions. (a) Mean screening score S₁–₄; (b) first three Pareto fronts; (c) applicability-domain support T₅. A–D mark validation compositions; black and red outlines indicate near-domain and out-of-domain status, respectively. C₁* and C₂* are composition-derived display coordinates.
9. Screening scores and experimental results for alloys A–D. (a) T₁–T₅ scores; (b) middle-layer microhardness (HV0.2, mean ± standard deviation, ten indentations per alloy); (c) room-temperature engineering stress–strain curves; (d) XRD patterns.
10. Microstructure, fracture morphology and elemental distribution of alloy D. (a, a1) Low- and high-magnification dendritic micrographs; (b, b1) necking and fracture morphology; (c) SEM image and EDS maps; (d) heatmap of within-channel robust deviations from median EDS signals along the normalized scan position.
11. Microstructure, fracture morphology and elemental distribution of alloy A. (a, a1) Low- and high-magnification SEM micrographs; (b, b1) low- and high-magnification fractographs; (c) SEM image and EDS maps; (d) heatmap of within-channel robust deviations from median EDS signals along the line scan.

Fig.3 keep required model abbreviation definitions and score protocol; Fig.6 verify diagnostic types visible/self-contained; Fig.8 retain actual coordinate meaning and outlines; Fig.9 retain SD and technical repeats, official tensile dataset; Fig.10/11 compare the latest local figure against these labels and signal processing. Fig.1 license and point-level curve provenance pending; required attribution must be added before submission. No claim that all panels are measured.

## Table captions — REVIEW_ONLY
1. Datasets and prediction tasks.
2. Selected surrogate models.
3. Weights of the screening indicators for each reference profile.
4. Nominal chemical compositions of the four validation alloys (at.%).
5. Nominal compositions, screening scores and validation roles of alloys A–D.

Table 5 may need domain status and Pareto rank explicitly retained if necessary to identify all contents; check actual table before approval.
