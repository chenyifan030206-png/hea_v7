# A 合金高强塑性机制——细密定向亚结构文献扩充与逐篇核验（交 Codex 执行）

## Objective / 本轮唯一研究问题
HEA_v7 A（VC-4）激光熔覆多道多层中间层的 2000× SE2 图 A1-02 可见宽阔柱状枝晶主体内部定向细密条纹与胞状—枝晶状亚结构，A 同时获得 Rp0.2=665.19 MPa、UTS=1040.35 MPa、EL=26.61%、HV0.2=376.77±8.98（10压痕技术重复）；XRD 以 FCC 峰为主。需回答：(1) 这种结构最像凝固胞状亚结构、化学胞状结构、位错胞壁，还是析出物？(2) 是否有文献证实“无大量纳米析出物”但胞状组织有助于强塑性？(3) 同系纳米**共格性**在文章中是用哪种 TEM/SAED/FFT/STEM-EDS/APT/衍射方法确证？(4) 如何与 A 的 SHAP/EDS/XRD/拉伸/韧窝断口及 B/C/D 同一解释框架相接而不自相矛盾？

**研究方向先定，禁止预设结论。** 当前 SEM 2,000× 原始 5 µm 标尺约 91 px，约 55 nm/px；成像能显示亚微米形貌却不能凭该图确认纳米晶格共格性。不要自行将条纹命名为“共格纳米析出物”、有序相、位错墙、孪晶或确证裂纹源。重点研究 **solidification cellular substructure / dislocation-cell network / cellular-dendritic substructure** 路线，保留 coherent nanoprecipitates 作为**鉴别竞争假说/文献方法学**而非本项目已证实机制。HEA_v7 目前不再展开特定有序 FCC 析出相机理讨论。

## Required exact source reads before searches
1. Repository `chenyifan030206-png/hea_v7`：`manuscript/latex/drafts/_writing_training/HEA_V7_TOP_JOURNAL_WRITING_RULEBOOK.md`、`manuscript/skills/claim_evidence_alignment_protocol.md`、`manuscript/skills/literature_round_protocol.md`、`manuscript/skills/reviewer_self_check_protocol.md`。
2. D 组已归档基线：Draft PR #49 的 `manuscript/workflow_audits/d_alloy_sem_eds_xrd_mechanics_synthesis_20261118/README.md`（读但不修改）。
3. A SEM 源：对话附件 `A.png`（2048×769 主/高倍组图）和 A1-02 原 TIFF（1024×768，5 µm 标尺）；若 Codex 工作区无该附件，应报告缺少视觉输入而只使用现有 README 描述，**不要凭文件名虚构看到组织**。A1-02 原始 TIFF 当前聊天环境路径为 `/mnt/data/A1-02(7).tif`，它不保证在 Codex 云端工作区自动挂载；严禁假设 GitHub 目录中存在该 A 文件。
4. A SHAP 已核定来源：`manuscript/workflow_audits/s4_3_shap_formal_final_v4_20260609/final_display_feature_table.csv` 和 `SHAP_FORMAL_FINAL_V4_REPORT.md`，全局解释不是单一 A 的局部 SHAP。YS-high 的 atomic radius std. 等、UTS-high 的 atomic radius std./VEC/shear modulus std./Fe+Co+Ni/Al+Ti、EL-good 的 atomic radius std./melting-point stats/metallic radius std. 等为优先核查连接点。
5. A EDS：A1-X 短线扫约12.66 μm，原始计数 Ni-Co 有共位起伏、Fe-Ti 部分不同；D 的三个测区 Ni≈34.5wt%、Ti≈1.65–1.78wt%，Al+Ti≈5.6–6.0at%，VEC≈8.04；A 对应 A1-M1/A1-X VEC≈8.10、Al+Ti≈7.5at%（需回溯原报表，不要从图倒算数值）。A/B/C/D 正式强度硬度保持原记录。

## Search streams (parallel, paper-level, not only reviews)
**S1 Direct analogue.** LPBF/SLM/LDED FeCoNiAlTi, CoCrFeNiAlTi, (CoCrNi)AlTi: `"FeCoNiAlTi" "cellular structure" "neutron diffraction" "64%" `; `"CoCrNi" "AlTi" "as-built" "cellular substructure" "aging" tensile`.
**S2 Cellular origin.** `"chemical cells" "dislocation cells" "CoCrFeMnNi" "cyclic thermal" `; `"columnar dendrites" "subcellular structures" "SEM" "etching" "LPBF" `; `"cell walls" solute segregation dislocations FCC laser additive`.
**S3 Strengthening (quantitative).** `"cellular substructure strengthening" "yield strength" "neutron diffraction" `; `"dislocation network" "back stress" "geometrically necessary" additively manufactured FCC `; `"effective cell spacing" strengthening "dislocation density" additive 316L`. Distinguish true Hall–Petch grain size from subcell spacing.
**S4 Plasticity/hardening.** `"heterogeneous" "cellular" "work hardening" "ductility" "CoCrNi" `; `"cell boundary" "strain partitioning" "dynamic recovery" additive FCC `; `"cellular structure" "strain hardening" "uniform elongation"`. Note `UTS−YS` is *not* instantaneous hardening rate.
**S5 Exclusion test / nanophase evidentiary threshold.** `"coherent precipitates" "HRTEM" "FFT" "SAED" "STEM EDS" "laser cladding" `; `"as-built" "after aging" precipitates dislocation cellular substructure AlTi`; `"SEM etch relief" "coherency" cannot determine`. Separate precipitation-after-aging from as-built materials. Do not infer a crystallographic coherent interface from SEM or FCC-only XRD.
**S6 Alternative artifacts.** `"secondary electron" "etch pits" "cellular" "polishing scratches" "surface relief" alloy SEM`; `"contrast" "etch grooves" "dendrite" "cell boundary"`.
**S7 Direct laser cladding vs LPBF transferability.** `laser directed energy deposition cellular dislocation structure strength ductility FeCoNiCr`; `"LDED" "coarse columnar grains" "cellular substructure" tensile`.

## Seed papers (metadata currently from publisher / journal search; verify figures, exact material, technique, measured results)
Priority P0:
1. Int. J. Plasticity 181 (2024) 104081, DOI `10.1016/j.ijplas.2024.104081`: *In-situ neutron diffraction study ... FeCoNiAlTi ... cellular structure*. Abstract indicates >64% YS cellular contribution, TEM/neutron; DO NOT transfer 64% to A.
2. Wang et al., *Nature Materials* 17 (2018) 63–71, `10.1038/nmat5021`: additively manufactured hierarchical 316L; cells + low angle boundaries + dislocations, strain-hardening/ductility.
3. *Journal of Alloys and Compounds* (2025), `10.1016/j.jallcom.2025.178461`: CoCrNi(Al0.6TiFe)x LDED, BCC at cell boundaries versus tensile 689.3 MPa YS / 1004.3 MPa UTS / 30.2% EL in a reported sample; determine which exact composition.
4. *Scientific Reports* (2021), `10.1038/s41598-021-85430-z`: FCC dendrite vs interdendrite segregation; same phase need not be chemically homogeneous.
Priority P1:
5. *Metals* 16 (2026) 183, `10.3390/met16020183`: as-built CoCrNi–AlTi cellular structure, 848 MPa YS / 1136 MPa UTS / 32.6% EF; precipitates after aging need TEM/STEM-EDS confirmation. Important counterexample to ascribing as-built strength solely to nano precipitates.
6. *Journal of Materials Research and Technology* (2023), `10.1016/j.jmrt.2023.06.110`: CoCrFeNi based laser-built hierarchical structure—SEM reveals dendrites, STEM/TEM/HRTEM + SAED confirm distinct nanophases/coherency.
7. *Journal of Materials Research and Technology* (2024), `10.1016/j.jmrt.2024.12.125`: FeCoNiAlTi as-built cells; particles analyzed using TEM/SAED rather than image morphology.
8. *Materials* 17 (2024) 1851, `10.3390/ma17081851`: EBSD/TKD/TEM resolve ultra-low misorientation among cell structures.
9. *Materials Today* (2024), `10.1016/j.mattod.2024.10.004`: pulsed-wave LPBF CrCoNi, high intragranular dislocation population and large uniform elongation, twinning conclusion supported by direct tests; do not ascribe twins in A without evidence.
10. *Coatings* 10 (2020) 373, `10.3390/coatings10040373`: SEM DR vs ID, EDS/other phase distinction.
11. *Coatings* 14 (2024) 1068, `10.3390/coatings14081068`: FeCoCrNiAlTi laser cladding SEM/EDS/XRD/EBSD direct same-system comparison.
12. *Journal of Materials Research and Technology* (2026), `10.1016/j.jmrt.2026.04.207`: nanoscale coherent precipitate verified using neutron + SANS in an **aged** FeCoNiAlTi reference. For methods comparison only; do not introduce its nanoprecipitation route into HEA_v7 manuscript.
13. *Journal of Materials Science & Technology* (2020), LPBF/DLD 316L multiscale SEM/TEM+EDS/twinning; check the journal metadata for precise DOI.
14. `10.1016/j.jmst.2023.06.110` **not a verified seed; do not accidentally substitute** for #6.

Extend along citations of these papers to at least 20 **unique** high relevance, preferably 25–30 if verified without padding. Aim primary study > review, 2021–2026 papers as priority plus foundational 2018.

## Mandatory deliverables (research-only branch and draft PR, DO NOT MERGE)
Create branch `research/a_fine_substructure_literature_round_20261118` from current master (if name occupied, use suffix).
Add in `manuscript/workflow_audits/a_fine_substructure_literature_round_20261118/` only:
- `README.md`: scientific problem and proposed **3 competing hypotheses** for A fine stripes; compare against A/D/B/C and SHAP; paragraphs' evidence chain; prioritized recommendation. Include distinction direct observation / analogy / inference.
- `LITERATURE_POOL.csv`: DOI, full title, authors, year, journal, publisher URL, experimental composition, fabrication and subsequent treatments, which SEM/EDS/TEM/XRD/EBSD/neutron tools, specific numbers and tested outcome, figure/table exact locator, relevance to A, verification tier (full original figure/method vs abstract only), already referenced? existing bib key?, limitations.
- `CLAIM_EVIDENCE_MATRIX.csv`: individual candidate manuscript claim, A source files/observations, external references/figure numbers, claim boundary, exact proposed Chinese phrasing, confidence, status.
- `SEARCH_QUERIES.md`: queries per stream, databases/publishers searched, all screened DOIs including rejected paper and reason.
- `QUOTED_EVIDENCE_NOTES.md`: per priority paper at most short author words / otherwise own paraphrase with page and figure locators; never copy whole article.
- `CODEX_HANDOFF.md`: concrete next writing steps, unresolved evidence questions, duplicate DOI/BibTeX audit and tests, traceability.
- Optional numerical image-analysis plan (not auto-materialize numeric cell spacing from etch shadows): >=3 measured ROIs, source scale 5µm/91px, dominant striation orientation, frequency/spacing distributions with sensitivity to scratches/cropping; include a reproducible script only if source TIFF present.

**No modification to** `master`, formal manuscript `.tex`, formal bibliography, approved Fig 9, prior D research memo, frozen candidate/ML outputs. No unconditional statement that A has coherent nano phases or measured cell-wall dislocation densities. Existing data are validated; do not disparage experimentally measured values.

## Acceptance criteria / review gates
- Every selected reference DOI+author+year+figure number verified; label inaccessible full text as abstract/metadata tier. No invented citations or copy-paste paraphrasing.
- Compare all new references against `manuscript/latex/bib/references.bib`, manuscript current citations and previous 4.5 pool; preserve prior-approved sources and avoid redundant citation claims.
- Per mechanism claim cite >=1 truly relevant primary study; specify its **actual** alloy and process and outcome, never treat external microstructural result as measured on A.
- Explicit verdict: whether evidence supports coherent nanoprecipitate assertion for A (expected: no), what fine striations can be called, and how they may contribute to high YS, UTS and EL while keeping D's ductility-first interpretation and B/C comparison consistent.
- State exactly what was executed, source access tier, draft PR/commit and whether CI validates; no claimed auto-execution outside Codex.

Status of this GitHub issue: a detailed, reproducible research brief. It **does not by itself start a Codex session**. The owner or an enabled Codex workflow must explicitly dispatch this issue to Codex.
