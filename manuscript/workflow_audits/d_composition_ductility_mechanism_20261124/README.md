# D alloy composition and ductility research | 2026-11-24

Research-only audit, based on GitHub master 4d605e858e0e81e57bc406e8afdda0ec5ca72744. Reviewed the master tensile designation, the S4.5 composition-mechanism skill and its three companion protocols, the handoff and directory governance rules, and historical D/A evidence in PRs #49/#51. The official manuscript is not changed.

The strongest supported chain is nominal Ni-rich / lower-Ti design relative to A–C → low relative Al+Ti and FCC-favoring regional chemistry in D → FCC major XRD reflections with a directional dendritic morphology → low measured indentation hardness and yield resistance, continued engineering load carrying, and ductile-looking final fracture. The last mechanistic links are interpretations, not measured local slip transfer or causality. Relative to A, D changes several elements at once.

Read the original D2-M1/X1/X2 integrated EDS tables and the four designated instrument report first pages. Recomputed all four raw curves without reordering or smoothing. The A remote CSV blob did not match the master manifest; the local original export matches the manifest exactly and was used, not an earlier derived curve. The script records all such mismatches and fallback hashes. No source was repaired or overwritten. Full report and figure sources are explained in the companion files.

## Eight review gates
| Gate | State | Reason |
|---|---|---|
| C_START | Pass | Exact A–D nominal vectors from frozen ranking; same stated procedure, no isolated Ti attribution. |
| SOURCE_LOCK | Partial | Reports and CSV manifest identities closed; D ten-indentation statistics underlying the approved figure not recovered; frozen candidate descriptor rows pending. |
| FIG_MATCH | Partial | Dcombo and four SEM TIFFs checked visually; box geometry and line-to-dendrite registration not established. |
| CHEM_PHASE | Pass for bounded claims | Normalized at.% is derived, EDS signal is not phase ID; FCC major reflections only. |
| MECHANISM_BRIDGE | Partial | Microstructure and properties are consistent; local deformation and crack nucleation cannot be causally assigned. |
| CLAIM_CITE | Partial | Evidence grades explicit; no claim of 12 complete full-text/figure reviews. |
| CN_NATIVE | Pass for working draft | Composition-first paragraphs with local evidence before literature interpretation. |
| CLOSED_LOOP | Partial | Macroscopic and screening comparisons closed; stronger microstructural mechanisms remain pending. |

The DOI pool has 27 unique Crossref matches: 2 current full-text checks, 7 inherited full-text checks, 8 abstract checks, 1 partial-results check, 5 prior citation records and 4 metadata, theory or casebook leads. The 12-paper full-text target was not reached. Do not treat inherited checks as fresh verification or lower-tier leads as draft-ready evidence.

The working draft is not a manuscript promotion. No added experiment, retraining, re-ranking, new SHAP values, compilation, or figure replacement. Protected-file byte checks in PROTECTED_HASHES.csv; publication reruns them. The global handoff is updated only on the research branch.
