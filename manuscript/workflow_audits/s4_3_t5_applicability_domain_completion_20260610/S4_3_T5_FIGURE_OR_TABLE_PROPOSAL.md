# S4.3 T5 Figure / Table Proposal
## 2026-06-10

### Recommendation: Main-text TABLE + Supplementary Figure

**Primary medium: S4.3 main-text compact table**

A **compact 1-column table** in the S4.3 text body is the most efficient way to convey the T5 evidence alongside SHAP interpretation. It avoids the space and complexity cost of a full Fig.8 and can be directly cited in S4.3 prose.

**Proposed Table: "Applicability-domain evidence for the candidate space and validation compositions"**

| Category | OOD Status | Count | Fraction | Representative VC |
|---|---|---|---|---|
| All candidates | near_domain | 12,927 | 17.0% | REP_01 (primary) |
| All candidates | out_of_domain | 50,388 | 66.4% | REP_03 (ductility boundary) |
| All candidates | extreme_ood | 12,570 | 16.6% | — |
| Pareto front 0 | near_domain | 124 | 12.7% | REP_01, REP_02 |
| Pareto front 0 | out_of_domain + extreme | 854 | 87.3% | REP_06, REP_07 |
| high_strength profile | near_domain | 1,934 | 7.0% | REP_08, REP_09 |
| exploration_boundary profile | near_domain | 6,144 | 80.3% | CAND_56527 |

With columns for Track A/B drop (severe/moderate) and calibration Brier as footnotes or additional columns:
- HV-high Brier = 0.058 | Track A→B drop = 0.152 (severe)
- EL-good Brier = 0.146 | Track A→B drop = 0.142 (moderate)

### Alternative: Fig.8 (if visual is preferred)

If a full figure is desired, propose **Fig.8 "Applicability-domain and boundary evidence"** with these panels:

**(a) OOD distribution —** Stacked histogram or violin: all 75,885 candidates faceted by OOD status, with Pareto front 0 and VC positions overlaid as markers.

**(b) T5 vs T1-T4 mean —** Scatter of O5_applicability_boundary vs. mean(T1,T2,T3,T4) for all candidates, with VCs highlighted and labeled. Shows the trade-off: highest T1-T4 candidates cluster at O5=0.35 (out_of_domain).

**(c) Calibration summary —** Grouped bar of Brier scores across 4 binary tasks + phase-risk per-label, with a horizontal reference line at Brier=0.10. Compact, can be a 2-column-wide subpanel.

**(d) Track A/B convergence —** Grouped bar of Track A vs. worst Track B metric per task, with drop magnitude annotated. Shows which tasks have the most deployment sensitivity.

### Decision Factors

| Factor | Table | Fig.8 |
|---|---|---|
| Space in 2-column layout | Compact (1/3 page) | Full page figure* |
| Integration with SHAP text | Direct inline citation | Separate float section |
| Reviewer comprehension | Numbers are precise | Visual pattern stronger |
| Implementation effort | Minimal (manual CSV→LaTeX) | Moderate (needs plot script) |
| Recommended | **YES — main text** | SI only |

### Implementation: Table LaTeX

Suggested table location: after SHAP descriptive paragraphs in S4.3, before the paragraph that transitions to VC selection (S4.4).

```latex
\begin{table}[!ht]
\centering
\caption{Applicability-domain evidence summary. OOD status is determined by PCA-kNN distance relative to task-specific literature reference distributions. Track A refers to the primary surrogate metric; Track B to the worst domain-robustness metric across DOI, alloy-family, and phase-source stability checks.}
\label{tab:t5_applicability_domain}
\begin{tabular}{lcccc}
\toprule
Category & OOD status & Count (fraction) & Rep. VC & Track A→B drop \\
\midrule
All candidates & near\_domain & 12,927 (17.0\%) & REP\_01 & — \\
 & out\_of\_domain & 50,388 (66.4\%) & REP\_03 & — \\
 & extreme\_ood & 12,570 (16.6\%) & — & — \\
Pareto front 0 & near\_domain & 124 (12.7\%) & REP\_01 & 0.110–0.226 \\
 & boundary & 854 (87.3\%) & REP\_06 & severe \\
\bottomrule
\end{tabular}
\end{table}
```

### Status: PROPOSAL — Table recommended
