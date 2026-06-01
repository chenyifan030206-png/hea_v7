# 01_NEW_REFERENCE_AUDIT.md — Candidate Reference Verification

## Reference A: Alvi2025_UncertaintyAwareHEA

### Claim it supports in Section 2
HEA data are often high-dimensional, sparse, unevenly covered, and may contain missing or inconsistent property records; when models push candidates toward weakly covered regions, uncertainty and extrapolation risk should be considered explicitly.

### Verification result: VERIFIED — PEER-REVIEWED JOURNAL PUBLICATION

| Field | Value |
|---|---|
| Title | Accurate and Uncertainty-Aware Multi-Task Prediction of HEA Properties Using Prior-Guided Deep Gaussian Processes |
| Authors | Alvi, Mulukutla, Flores, Khatamsaz, Janssen, Perez, Allaire, Attari, Arróyave |
| Journal | npj Computational Materials, Vol. 11(1) |
| Year | 2025 (published October 16, 2025) |
| DOI | 10.1038/s41524-025-01811-2 |
| arXiv | 2506.14828 (June 13, 2025) |
| Publisher | Nature Publishing Group |

### Evidence for the claim
The paper systematically benchmarks models (cGP, DGP, neural networks, XGBoost) on incomplete/heterotopic HEA data. The DGP approach explicitly models input-dependent uncertainty (heteroscedasticity), handles heterotopic/incomplete data, and avoids constant-prediction defaulting in data-sparse regions. This directly supports the claim about uncertainty and extrapolation risk in weakly covered data regions.

### Decision: ADD TO REFERENCES.BIB AND CITE IN SECTION 2

---

## Reference B: Solomou2018_MultiObjectiveBayesianMaterialsDiscovery

### Claim it supports in Section 2
Multi-objective materials design should handle trade-offs among competing objectives explicitly, rather than reducing all objectives to a single score.

### Verification result: VERIFIED — PEER-REVIEWED JOURNAL PUBLICATION

| Field | Value |
|---|---|
| Title | Multi-Objective Bayesian Materials Discovery: Application on the Discovery of Precipitation Strengthened NiTi Shape Memory Alloys through Micromechanical Modeling |
| Authors | Solomou, Zhao, Boluki, Joy, Qian, Karaman, Arróyave, Lagoudas |
| Journal | Materials & Design, Vol. 160, pp. 810–827 |
| Year | 2018 |
| DOI | 10.1016/j.matdes.2018.10.014 |
| arXiv | 1807.06868 (July 18, 2018) |
| Publisher | Elsevier BV |
| Citations | ~99 (Mendeley), 92 (Semantic Scholar) |

### Evidence for the claim
The paper develops a multi-objective Bayesian optimization framework using expected hyper-volume improvement (EHVI) acquisition function to handle multiple competing objectives simultaneously. It explicitly avoids reducing multiple objectives to a single score, instead treating trade-offs through Pareto-efficient exploration. This directly supports the claim about explicit multi-objective trade-off handling.

### Decision: ADD TO REFERENCES.BIB AND CITE IN SECTION 2

---

## Summary

| Reference | Status | Added to references.bib? | Cited in Section 2? |
|---|---|---|---|
| Alvi2025_UncertaintyAwareHEA | Peer-reviewed, verified DOI | YES | YES |
| Solomou2018_MultiObjectiveBayesianMaterialsDiscovery | Peer-reviewed, verified DOI | YES | YES |
