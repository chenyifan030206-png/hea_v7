# Introduction Direct System Reference Audit

## 任务边界

本审计只检查当前 `manuscript/latex/bib/references.bib` 已存在的 BibTeX 条目，判断它们是否能支撑 Introduction V2 中关于 FeCoNiCrAlTi / NiCoCrAlTi / CoCrFeNi-Al-Ti / Al-Ti precipitation 与 phase-risk 的表述。

本轮未修改 `references.bib`，未插入 citation，未编辑 LaTeX 正文。

## 关键词检索结果

检索词包括：

`FeCoNiCrAlTi`, `FeCoNiCrAl`, `NiCoCrAlTi`, `CoCrFeNiAlTi`, `CoCrFeNi-Al-Ti`, `Al Ti`, `L12`, `L1$_2$`, `gamma prime`, `γ`, `B2`, `Laves`, `precipitation`, `coherent precipitate`, `nanoprecipitate`, `ordered phase`, `Ti-rich`。

当前 `references.bib` 中只有一个直接关键词命中：

- `He2016_PrecipitationHEA`
  - 命中：`precipitation`
  - 标题：*A precipitation-hardened high-entropy alloy with outstanding tensile properties*
  - 用途：只能作为 HEA precipitation hardening 的机制背景。
  - 局限：不是 FeCoNiCrAlTi / NiCoCrAlTi / CoCrFeNi-Al-Ti 系统；不直接支撑 Al/Ti composition window、L1$_2$/γ′、B2、Laves 或 Ti-rich phase-risk claim。

未命中：

- FeCoNiCrAlTi
- NiCoCrAlTi
- CoCrFeNiAlTi / CoCrFeNi-Al-Ti
- L12 / L1$_2$ / gamma prime / γ′
- B2
- Laves
- Ti-rich
- coherent precipitate / nanoprecipitate / ordered phase

## A. Al/Ti-containing HEA/MPEA precipitation 或 L1$_2$/γ′ motivation

### 当前可用条目

1. `He2016_PrecipitationHEA`
   - 证据类型：mechanism evidence
   - 支撑强度：indirect
   - 可支持：HEA precipitation hardening 可作为强度提升机制背景。
   - 不可支持：FeCoNiCrAlTi 或 NiCoCrAlTi 中 Al/Ti 诱导 L1$_2$/γ′ 的具体动机。

2. `Li2016_TRIPHEA`
   - 证据类型：mechanism evidence
   - 支撑强度：indirect
   - 可支持：HEA strength–ductility trade-off 可以通过组织/相调控缓解。
   - 不可支持：Al/Ti precipitation 或 L1$_2$/γ′。

3. `George2019_NatRev`, `Miracle2017_CriticalReview`, `Zhang2014_Progress`
   - 证据类型：field-level review
   - 支撑强度：indirect
   - 可支持：HEA/MPEA composition-space complexity 与 phase/property coupling 的背景。
   - 不可支持：系统特异性 Al/Ti precipitation claim。

### 审计结论

当前 BibTeX 没有 direct Al/Ti-containing CoCrFeNi-Al-Ti / FeCoNiCrAlTi / NiCoCrAlTi L1$_2$/γ′ precipitation reference。Introduction V2 中的 FeCoNiCrAlTi Al/Ti paragraph 不能强写，只能保守表述为“Al/Ti 提供 precipitation/ordered-phase design opportunity, but direct system evidence remains to be cited”。

## B. B2/Laves/Ti-rich phase-risk in Al/Ti-containing HEA/MPEA

### 当前可用条目

1. `Guo2011_VEC`
   - 证据类型：phase-formation heuristic evidence
   - 支撑强度：indirect
   - 可支持：VEC 与 FCC/BCC stability 的一般经验背景。
   - 不可支持：Al/Ti-containing FeCoNiCrAlTi 中 B2、Laves 或 Ti-rich 风险。

2. `Zhang2008_SolidSolutionHEA`, `Troparevsky2015_SinglePhaseCriteria`
   - 证据类型：phase-formation heuristic evidence
   - 支撑强度：indirect
   - 可支持：multi-component alloy solid-solution formation / single-phase criteria 的宽泛背景。
   - 不可支持：具体 B2/Laves/Ti-rich claim。

3. `Zhou2019_PhaseML`, `Huang2019_PhasePredictionHEA`
   - 证据类型：ML-method / phase-design evidence
   - 支撑强度：indirect
   - 可支持：HEA phase design / phase prediction 可以作为 ML 辅助任务。
   - 不可支持：当前体系 phase fraction prediction 或具体相风险。

### 审计结论

当前 BibTeX 没有 direct B2/Laves/Ti-rich phase-risk references for Al/Ti-containing FeCoNiCrAlTi / NiCoCrAlTi / CoCrFeNi-Al-Ti。Introduction V2 只能使用“phase compatibility risk / competing ordered or intermetallic phases”这类保守表述，不能具体展开为已被当前文献支撑的 B2/Laves/Ti-rich 风险。

## C. NiCoCrAlTi 或 FeCoNiCrAlTi system-specific strength–ductility / precipitation evidence

### 当前可用条目

未找到。

当前 `references.bib` 中没有标题或 key 命中：

- FeCoNiCrAlTi
- NiCoCrAlTi
- FeCoNiCrAl
- CoCrFeNiAlTi
- CoCrFeNi-Al-Ti

### 审计结论

当前 BibTeX 不能支撑强系统特异性表述，例如：

- “FeCoNiCrAlTi 已被证明可以通过 Al/Ti 形成 L1$_2$/γ′”
- “NiCoCrAlTi 的 strength–ductility synergy 已有正式文献直接验证”
- “本体系 B2/Laves/Ti-rich phase risk 已由直接系统文献确认”

这些都需要新增正式文献后再写。

## D. Rapid-solidification / additive / laser processing influence on Al/Ti-containing HEA phases

### 当前可用条目

1. `Gong2023_LaserCladdingOverview`
   - 证据类型：processing-specific evidence
   - 支撑强度：indirect
   - 可支持：laser-cladding HEA coatings 的一般背景。
   - 不可支持：Al/Ti-containing FeCoNiCrAlTi phase constitution。

2. `Liu2025_MLCladdingStrengthDuctility`
   - 证据类型：processing-specific / ML-method evidence
   - 支撑强度：indirect
   - 可支持：ML-assisted laser-cladding HEA coating optimization 的背景。
   - 不可支持：当前 VC 涂层已完成验证或 Al/Ti phase formation。

3. `Feng2025_CoatingML`
   - 证据类型：processing-specific / ML-method evidence
   - 支撑强度：indirect
   - 可支持：HEA coating design optimization 的宽泛背景。
   - 局限：主题偏 coating degradation，Introduction 中应谨慎使用，避免引入 corrosion/wear mainline。

### 审计结论

当前 BibTeX 有 laser-cladding / coating 的间接背景，但没有 direct Al/Ti-containing FeCoNiCrAlTi laser-cladding phase-evolution reference。

## Missing high-priority references

以下文献在当前 `references.bib` 中未找到，但对 Introduction V2 或后续 Discussion 很有价值。此处仅列为缺失项，不生成 BibTeX、不发明 key。

1. Sohail et al. 2025, Nature
   - 主题：machine-learning design of ductile FeNiCoAlTa alloys with high strength。
   - 用途：ML-guided strong-and-ductile MPEA design and experimental closure。
   - 优先级：高。

2. Ma & Liu 2024
   - 主题：chemical inhomogeneities and strength–ductility trade-off in HEAs。
   - 用途：Introduction P1 trade-off framing。
   - 优先级：高。

3. Rao et al. 2022, Science
   - 主题：machine learning-enabled HEA discovery。
   - 用途：ML + experimental closure precedent。
   - 优先级：高。

4. Yang et al. 2018, Science
   - 主题：multicomponent intermetallic nanoparticles and superb mechanical behavior。
   - 用途：nanoprecipitate/intermetallic strengthening background。
   - 优先级：高。

5. Liang et al. 2018, Nature Communications
   - 主题：coherent nanoprecipitates in HEAs。
   - 用途：L1$_2$/coherent precipitation motivation。
   - 优先级：高。

6. Formal NiCoCrAlTi / FeCoNiCrAlTi L1$_2$ or Al/Ti precipitation references
   - 用途：支撑 P3 system-specific paragraph。
   - 优先级：最高。

7. Al/Ti-containing HEA B2/Laves phase-risk references
   - 用途：支撑 Al/Ti opportunity-risk framing。
   - 优先级：最高。

8. Al–Co–Cr–Fe–Ni–Ti / CoCrFeNi-Al-Ti precipitation-window references
   - 用途：如果 exact FeCoNiCrAlTi direct reference 不足，可作为 adjacent direct evidence。
   - 优先级：高。

## Introduction V2 写作强度判断

基于当前 `references.bib`，Introduction V2 中 FeCoNiCrAlTi Al/Ti paragraph 只能 **conservatively** 写。

允许：

- “Al/Ti introduces a plausible precipitation/ordered-phase design opportunity in FeCoNiCr-based MPEA spaces.”
- “Al/Ti may also increase phase-compatibility risks, motivating explicit phase-risk evidence lines.”

不建议：

- “FeCoNiCrAlTi is known to form L1$_2$/γ′ under the present composition route.”
- “B2/Laves/Ti-rich phases are established risks in the exact current VC space.”
- “The current candidate compositions are precipitation-strengthened.”

更强的 P3 表述需要先向 `references.bib` 添加已核验的 direct or adjacent Al/Ti system references。

## Artifact protection

- 未修改 `manuscript/latex/bib/references.bib`。
- 未修改 `manuscript/latex/sections/`。
- 未修改 datasets、models、candidate artifacts、figures 或 SHAP artifacts。
