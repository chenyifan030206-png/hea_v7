# HEA_v7 Usage Boundary: Paper Citation Format Safe Audit

## Allowed use
- 只做 citation audit、BibTeX hygiene check、citation-key consistency check、missing-key / unused-key / duplicate-key report。
- 可在用户明确要求时使用联网检索作为 source-discovery aid，但输出必须是 evidence log / citation candidate table，不得自动写入正文或 BibTeX。
- 可使用静态 CSL / style references 作为格式检查依据。

## Forbidden use
- 不得修改 `manuscript/latex/bib/references.bib`。
- 不得插入、重写或删除 LaTeX citation commands。
- 不得自动生成或补全 DOI / BibTeX metadata 并写入项目文件。
- 不得把未核验来源作为已验证 citation。
- 不得改写 manuscript prose。

## Protected paths
- `dataset/`
- `data/releases/`
- `data/features/`
- `reports/feature_optimized_mainline_final_innovation_seal/`
- candidate artifacts
- model files
- SHAP artifacts
- figures
- `manuscript/latex/sections/`
- `manuscript/latex/bib/references.bib`

## Current hea_v7 mainline
Multi-objective collaborative screening framework → feature-optimized surrogate evidence → validation-prioritization protocol → VC validation compositions → laser-cladding validation.

## Citation and claim-boundary rules
- 只引用 verified sources。
- pending / unresolved references 只能列入 gap report。
- 不得引入 old routes、irrelevant datasets 或超出当前 VC mainline 的 claims。
