# 05_RECOMMENDED_CITATION_REVISIONS.md — Proposed Minimal Citation Revisions

**IMPORTANT: These are RECOMMENDATIONS only. Do not apply without user approval. This file does not modify any LaTeX source.**

---

## Revision 1: Add citation to P5 final sentence (HIGH PRIORITY)

**Current (no citation):**
```latex
细小共格析出相在 HEA 中可作为有效位错障碍，同时在适当界面相容性下保留基体塑性响应。
```

**Proposed:**
```latex
细小共格析出相在 HEA 中可作为有效位错障碍，同时在适当界面相容性下保留基体塑性响应~\cite{Liang2018_CoherentNanoprecipitates,Yang2021_BifunctionalNanoprecipitates}。
```

**Rationale:** Liang2018 demonstrates coherent nanoprecipitates achieving ultrastrong HEA. Yang2021 demonstrates bifunctional nanoprecipitates that simultaneously strengthen and ductilize. Both directly support the claim. This creates a clean bookend with the P1 precipitation cluster.

**Risk:** None. Both keys already exist in references.bib.

---

## Revision 2: Split P1 precipitation sentence (MEDIUM PRIORITY)

**Current:**
```latex
细小、弥散且界面相容的析出相可以提高位错运动阻力，并在一定程度上保留塑性响应；相反，若第二相粗大、界面相容性不足，或强化机制过早耗尽加工硬化能力，塑性变形便可能从均匀滑移转向局部化流动、裂纹萌生或脆性失稳~\cite{He2016_PrecipitationHEA,Liang2018_CoherentNanoprecipitates,Yang2021_BifunctionalNanoprecipitates}。
```

**Proposed (split into two sentences):**
```latex
细小、弥散且界面相容的析出相可以提高位错运动阻力，并在一定程度上保留塑性响应~\cite{He2016_PrecipitationHEA,Liang2018_CoherentNanoprecipitates,Yang2021_BifunctionalNanoprecipitates}。相反，若第二相粗大、界面相容性不足，或强化机制过早耗尽加工硬化能力，塑性变形便可能从均匀滑移转向局部化流动、裂纹萌生或脆性失稳。
```

**Rationale:** The positive claim (fine precipitates→strengthening+plasticity) is directly supported by all three references. The negative claim (coarse phases→embrittlement) is general physical metallurgy — leaving it uncited is acceptable for an Introduction-level statement. If a citation is preferred for the negative claim, a dedicated fracture/embrittlement review reference should be added to references.bib.

**Risk:** Low. The negative claim is basic metallurgy. Splitting improves precision without weakening the argument.

---

## Revision 3: Soften Wen2019 claim if needed (LOW PRIORITY)

**Current:**
```latex
Wen 等针对 HEA 性能预测问题，将成分描述符与监督学习模型结合，用于在大规模虚拟成分空间中快速识别潜在高硬度或高强度候选~\cite{Wen2019_HEAML}
```

**Proposed (if Wen2019 targets hardness specifically — keep as-is; if general property framework, use softer wording):**
```latex
Wen 等针对 HEA 性能预测问题，将成分描述符与监督学习模型结合，用于在大规模虚拟成分空间中快速识别潜在目标性能候选~\cite{Wen2019_HEAML}
```

**Rationale:** The paper's title says "desired property." "目标性能" (target property) is faithful to the paper while avoiding potential overclaim if the paper didn't specifically target hardness/strength. If the paper DID specifically target hardness (which is the common understanding in the field), the current wording is fine.

**Decision needed:** Verify Wen2019's actual target property before applying.

---

## Revision 4: Keep adjacent-system caveat explicit (NO CHANGE, CONFIRM)

**Current is already correct:**
```latex
相邻 Al-Co-Cr-Fe-Ni-Ti 体系显示，Al/Ti 含量和比例能够调控...
```

**Recommendation:** No change. The explicit "相邻...体系" (adjacent system) caveat is scientifically honest. Joseph2021, Joseph2022, and Xu2022 all study Al-Co-Cr-Fe-Ni-Ti or CoCrFeNi-AlTi, not FeCoNiCrAlTi. The Introduction correctly signals this.

---

## Revision 5: Sohail2025 — confirm methodological framing (LOW PRIORITY)

**Current:**
```latex
近期面向强韧合金的研究进一步表明，数据驱动模型只有与领域知识和实验验证结合，才能从预测工具转化为可信的材料设计路径~\cite{Sohail2025_FeNiCoAlTaML}
```

**Assessment:** The wording is a general methodological statement, not a specific finding from Sohail2025. This is acceptable for an Introduction — Sohail2025 exemplifies the principle. If the paper explicitly makes this methodological argument (ML+domain+experiment→credible path), the citation is well-placed. If it's primarily a results paper, the framing is slightly overbroad.

**Recommendation:** Keep as-is unless full-text review reveals the paper does not discuss methodological integration. The Nature 2025 paper is a strong reference for ML-guided alloy design.

---

## Summary of recommended edits

| Rev | Priority | Action | Prose change? | New citation? |
|---|---|---|---|---|
| R1 | HIGH | Add citation to P5 final sentence | No | Yes (Liang2018+Yang2021) |
| R2 | MEDIUM | Split P1 precipitate sentence | Yes (split sentence) | No |
| R3 | LOW | Soften Wen2019 claim if needed | Possible (1 word) | No |
| R4 | NONE | Keep adjacent-system caveat | No | No |
| R5 | LOW | Confirm Sohail2025 framing | No | No |

**All revisions can be applied without modifying references.bib — all needed keys already exist.**
