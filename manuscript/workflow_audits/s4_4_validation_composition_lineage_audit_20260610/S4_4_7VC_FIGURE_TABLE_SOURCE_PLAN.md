# S4.4 Figure/Table Source Plan for 7 VC Mainline
## 2026-06-10

### Revised S4.4 figure plan

**Primary figure: Fig.8 "Selection map of validation compositions"**

| Panel | Content | Source | Status |
|---|---|---|---|
| (a) | Pareto-front compression: T1-T2-T3-T4 objective space with Pareto ranks colored, 7 VC highlighted | `08_PARETO_FRONT_ASSIGNMENT.csv` + full ranking | READY |
| (b) | Profile/domain support summary: grouped bar showing profile distribution and near-domain fraction by profile | `11_REP_CAND_FULL_RANKING.csv` + scalarization | READY |
| (c) | T1-T4 vs T5 candidate review scatter: T5 boundary vs. mean(T1-T4) with 7 VC labeled | same CSV sources | READY |
| (d) | 7-VC composition/score heatmap: VC-ID × evidence dimension color matrix | `S4_4_7VC_T1_T5_AND_DOMAIN_TABLE.csv` | READY |

**Table 3: "Role-defined validation compositions"**

| Column | Source |
|---|---|
| VC ID | Framework document + Methods 3.4 |
| Nominal at.% composition | Framework document |
| Validation role | Framework document |
| Candidate ID | Mapped from full ranking |
| Pareto front rank | `11_REP_CAND_FULL_RANKING.csv` |
| T1 hardness benefit | same |
| T2 strength threshold | same |
| T3 ductility safety | same |
| T4 phase compatibility | same |
| T5 applicability boundary | same |
| OOD status | same |
| Profile | same |

Table 3 replaces the current placeholder at `manuscript/latex/tables/table2_vc_shortlist.tex`.

### Panel readiness notes

- All source CSV files exist and contain the required data
- Fig.8 generation script needs to be written (out of scope for this audit)
- The 7 VCs can be extracted from the full ranking by candidate_id
- 3 reserve candidates (REP_08/09/10) can be noted in SI but should not dilute the 7-VC focus

### Data extraction mapping for Fig.8 script

```python
vc_ids = ['CAND_46825','CAND_00002','CAND_25895','CAND_28842','CAND_41073','CAND_13154','CAND_06516']
vc_labels = ['VC-1','VC-2','VC-3','VC-4','VC-5','VC-6','VC-S1']
```

### Status: SOURCE PLAN READY — Fig.8 script generation pending
