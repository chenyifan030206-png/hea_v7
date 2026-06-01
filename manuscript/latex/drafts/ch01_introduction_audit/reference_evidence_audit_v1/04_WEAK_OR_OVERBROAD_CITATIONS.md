# 04_WEAK_OR_OVERBROAD_CITATIONS.md — Flagged Citation Uses

## Flag 1: P1 three-reference cluster carries dual positive/negative claim (MEDIUM RISK)

**Current text:**
> 细小、弥散且界面相容的析出相可以提高位错运动阻力，并在一定程度上保留塑性响应；相反，若第二相粗大、界面相容性不足，或强化机制过早耗尽加工硬化能力，塑性变形便可能从均匀滑移转向局部化流动、裂纹萌生或脆性失稳~\cite{He2016_PrecipitationHEA,Liang2018_CoherentNanoprecipitates,Yang2021_BifunctionalNanoprecipitates}。

**Issue:** A single `\cite{...}` cluster is used to support both:
- POSITIVE claim: fine, coherent precipitates → dislocation resistance + preserved plasticity
- NEGATIVE claim: coarse/incompatible phases → localized flow, crack initiation, brittle instability

He2016, Liang2018, and Yang2021 all study successful precipitation-strengthened HEAs — they demonstrate the POSITIVE mechanism. None of them is primarily a study of embrittlement from coarse phases. The negative claim is general physical metallurgy that these papers illustrate by counterexample, not by direct evidence.

**Risk:** The negative claim borrows authority from papers that didn't specifically study it. Readers familiar with these papers may question the citation.

**Recommendation:** Split into two parts:
- Positive part: keep `\cite{He2016_PrecipitationHEA,Liang2018_CoherentNanoprecipitates,Yang2021_BifunctionalNanoprecipitates}`
- Negative part: either leave uncited (as general metallurgy knowledge) or add a dedicated embrittlement/fracture reference

---

## Flag 2: P5 final sentence UNCITED (HIGH RISK)

**Current text:**
> 细小共格析出相在 HEA 中可作为有效位错障碍，同时在适当界面相容性下保留基体塑性响应。

**Issue:** This mechanism claim has NO citation. It is the final sentence of the Introduction — the rhetorical climax. Leaving it uncited weakens the logical foundation for the entire experimental narrative.

**Recommendation:** Add `\cite{Liang2018_CoherentNanoprecipitates,Yang2021_BifunctionalNanoprecipitates}`. Both papers directly address coherent nanoprecipitates that strengthen while preserving ductility. This also creates a clean bookend: the Introduction opens and closes with precipitation-mechanism references.

---

## Flag 3: Wen2019 — "高硬度或高强度候选" (LOW-MEDIUM RISK)

**Current text:**
> Wen 等针对 HEA 性能预测问题，将成分描述符与监督学习模型结合，用于在大规模虚拟成分空间中快速识别潜在高硬度或高强度候选~\cite{Wen2019_HEAML}

**Issue:** Wen2019's title says "desired property" — not specifically "high hardness or high strength." If the paper's main target was hardness (which is well-known in the field), the claim is accurate. If it was a general framework, "目标性能候选" (target-property candidates) would be more precise.

**Recommendation:** Verify the paper's target property. If hardness-specific: keep current wording. If general: change to `潜在目标性能候选` (potential target-property candidates). Either way, the risk is low because Wen2019 is well-established for HEA hardness prediction.

---

## Flag 4: Joseph2021/2022 + Xu2022 are adjacent-system, not FeCoNiCrAlTi (LOW RISK, STRUCTURAL NOTE)

**Issue:** The three key Al/Ti references (Joseph2021, Joseph2022, Xu2022) study Al-Co-Cr-Fe-Ni-Ti or CoCrFeNi-AlTi — NOT FeCoNiCrAlTi. The introduction already signals this with "相邻 Al-Co-Cr-Fe-Ni-Ti 体系显示" (adjacent Al-Co-Cr-Fe-Ni-Ti system shows). This is scientifically honest — the caveat is explicit.

**Recommendation:** Keep as-is. The "adjacent system" framing is correct and conservative. No change needed. This is a structural note, not a problem.

---

## Flag 5: Kaspar2023 — newer journal, adjacent system (LOW-MEDIUM RISK)

**Issue:** Kaspar2023 is published in "High Entropy Alloys and Materials" (Springer, 2023) — a newer, more specialized journal. It studies Al-Co-Cr-Fe-Ni-Ti (adjacent system). The claim it supports is general laser-cladding process knowledge, not system-specific findings.

**Recommendation:** Acceptable. The laser-cladding process claims are well-established and Gong2023 (the review) provides broader coverage. Kaspar2023 adds adjacent-system specificity. No change needed.

---

## Summary of flags

| Flag | Severity | Action |
|---|---|---|
| F1: P1 dual claim cluster | MEDIUM | Split sentence or add embrittlement reference |
| F2: P5 uncited final sentence | HIGH | Add Liang2018 + Yang2021 |
| F3: Wen2019 "高硬度或高强度" | LOW-MEDIUM | Verify target property |
| F4: Adjacent-system references | LOW | Keep current wording (already signaled) |
| F5: Kaspar2023 journal | LOW-MEDIUM | Acceptable |
