# HEA7-DBCA-1210 execution and source checks

Base: `38a47b5432c3aa25815f95beae1b62035d4504e3`, Draft PR #72. Worktree separate from the author's working directory. Read the execution README, locked condensation rules, pending ledger, nine Chapter 4 sources, three SI addenda, P1 records, the P5 integration audit and the project writing/build rules. This is a local author-review copy, not a new scientific baseline or publication approval.

## Integration

- All 66 paragraphs from the nine locked sources were converted mechanically (4.1: 4; 4.2: 7; 4.3: 11; 4.4: 6; 4.5 overview/D/B/C/A: 5/8/7/9/9). Per-paragraph reverse normalization is checked against the approved source, and the converted block is checked in the final TeX. See `DBCA_PARAGRAPH_ALIGNMENT.csv`. The 4.5 order is overview, D, B, C, A; no added concluding paragraph.
- Introduction, Chapters 2–3 and Conclusions are the P1 draft bytes. Frontmatter is unchanged; the main wrapper changes only the external SI AUX path. Figures, figure captions, candidate table, labels, and the installed bibliography were not edited. There are 75 printed references vs 83 in P1 because superseded prose is no longer cited; no citation is unresolved.
- SI retains S1–S3 and appends coverage statistics, feature optimization/OOF diagnostics, SHAP definitions/display index and label-wise plot, and coordinate mapping, plus four S4 subsections. Tables S17–S19 contain the consolidated mechanical results, measured composition overview and B/C nominal descriptors; work and engineering stress increments keep their distinct meanings. S4.1 and S4.4 share Table S17; no duplicate table.
- Data S1–S5 unchanged. S6–S18 are 14 CSVs (S6 has separate coverage and distribution tables), not all complete. Trace CSV identifies source, SHA-256, units, row count and pending fields. 75,885 coordinates join one-to-one to frozen candidate records; 978 retain rank zero. No training, scoring, SHAP or Pareto recomputation.

## Scientific reconciliation

- Data S5/frozen ranking: A CAND_28842, B CAND_46825, C CAND_41073, D CAND_13154. Nominal at.% match the author matrix; all ranks are 0. B minus C is +1 Fe and -1 Co; other four elements match. T1–T4 are the Pareto objectives and T5 is separate. A/D are OOD; B/C near-domain. The three equal T4 values A/B/C are not ordered.
- Fig. 9 and approved SI give HV0.2 means/SDs A–D 376.77/8.98, 472.60/3.19, 402.54/24.15, 311.58/16.82. The existing caption's ten-indentation convention is retained; this is not new point-level hardness verification. The official tensile report extraction gives Rp0.2/UTS/EL as 665.19/1040.35/26.61, 646.16/740.93/0.60, 578.10/896.69/8.69 and 384.23/717.86/42.83. One traceable tensile record per alloy. Original CSVs at `15b6bae04ac95c8ba6a272c75f63bd3080f2b9b0` support peak strains, interpolated integration to reported EL, and nearest pre-peak sample points. Work density is MJ/m³, not fracture toughness; UTS minus Rp0.2 is MPa, not work-hardening rate.
- Fig. 9(d) remains the source for FCC-type principal reflections; no claim of uniquely FCC-only material. The retained 4.5 text concerns solidification, composition partitioning and tensile response; no new precipitation claim was introduced. EDS audit exports distinguish instrument wt.%, at.% and six-metal normalization and do not treat within-channel relative line intensities as composition.
- The 633-path before/after inventory matched, including the formal original PDF, the formal bibliography, A–D review assets and the tracked/available experiment and ML scope. Git worktree reads existing figure/style/BibTeX/table dependencies through junctions. Local A/D figure binaries already differed from the Git base and B/C are local assets; none is staged. Build PDFs, renders and console logs are local only. Work log is this draft and its README; no update to the formal manuscript tree.

## Measured condensation

Counts are Han characters and blank-line-separated blocks containing Han characters in the five active section sources, excluding frontmatter/SI/references. Section 4 split counts vs P1 are in `DBCA_COUNTS.csv`. These counts are not an estimate from the length budget.

| Chapter | Formal Han | Condensed Han | Formal blocks | Condensed blocks |
|---|---:|---:|---:|---:|
| 1 | 1821 | 1821 | 6 | 6 |
| 2 | 898 | 277 | 5 | 2 |
| 3 | 4968 | 4197 | 32 | 33 |
| 4 | 21532 | 12213 | 73 | 66 |
| 5 | 683 | 683 | 6 | 6 |
| Total | 29902 | 19191 | 122 | 113 |

Reduction: 10,711 Han characters (35.82%). Formal PDF 30 pages; P1 main 29 pages; new main 24 pages. Main figures 13→13, tables 5→3 (P1 change retained), numbered equations 18→18. SI P1→current: 7→11 pages, 1→2 figures, 13→19 tables, 23→30 numbered equations. Source moves/additions: S1.3 coverage from Fig. 4 audit; S2.6–S2.7 from performance/SHAP addenda; S3.6 plotting from the Fig. 8 handoff; S4.1–S4.4 mechanical/EDS/tensile analysis from the G/D and B/C/A addenda. Core 3.3–3.4 formulas stay in the main manuscript.

## Open checks for the author

1. Missing exact condensed 3.3–3.4 source: retain baseline sections and technical fixes. No reconstruction.
2. Methods 3.5 describes local EDS maps; 4.5 also discusses lines. Do not restore unapproved methods or delete the line-scan evidence. Align before submission.
3. Phase dataset: archived Fig. 4 summary reports 2,563 compositions; present release has 1,670 canonical formulas and 1,588 distinct 1e-3 fingerprints under those column keys. The archived grouping needs provenance; locked 4.1 wording was not changed. Fig. 6 label means and the historical macro 0.752 use different aggregation; 4.2 keeps micro 0.932, while the unchanged Conclusions retain the historical macro. FS0 and final OOF are descriptive comparisons, not a newly verified matched-protocol effect.
4. Fig. 7 full six-task rankings and pointwise dependence arrays, and C's registered EDS quantification, remain pending. Review the S6–S18 trace for partial exports; no missing values were filled from figure pixels. Original per-profile perturbation details and raw hardness-point reconciliation are not implied by the tables.
5. Report UTS vs raw maximum: C 896.69 vs 896.9286 MPa, D 717.86 vs 718.1187 MPa. S15 preserves both columns; formulas using report UTS preserve the approved values. Instrument export convention remains to be reconciled.
6. B/C montages are local review images only. They are complete in the PDF; raw TIFF scale/registration, publication approval, fracture-void origin and phase/defect assignment require author review. The current authorship/affiliations were retained from P1.
