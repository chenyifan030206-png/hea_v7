# 01_BEFORE_AFTER_PATCH_LOG.md — Exact Before/After for Each Patch

---

## Patch 1: Split P1 precipitation sentence (MEDIUM)

**Before:**
```
细小、弥散且界面相容的析出相可以提高位错运动阻力，并在一定程度上保留塑性响应；相反，若第二相粗大、界面相容性不足，或强化机制过早耗尽加工硬化能力，塑性变形便可能从均匀滑移转向局部化流动、裂纹萌生或脆性失稳~\cite{He2016_PrecipitationHEA,Liang2018_CoherentNanoprecipitates,Yang2021_BifunctionalNanoprecipitates}。
```

**After:**
```
细小、弥散且界面相容的析出相可以提高位错运动阻力，并在一定程度上保留塑性响应~\cite{He2016_PrecipitationHEA,Liang2018_CoherentNanoprecipitates,Yang2021_BifunctionalNanoprecipitates}。相反，当强化相尺度、分布或界面相容性失控时，塑性变形更容易转向局部化流动、裂纹萌生或脆性失稳。
```

**What changed:**
- Split one sentence with dual claim into two sentences
- Positive claim (fine precipitates→strengthening+plasticity) retains citation to 3 papers that directly support it
- Negative claim (phase incompatibility→embrittlement) now stands as general physical metallurgy — the 3 cited papers did not specifically study this
- Prose simplified: "若第二相粗大、界面相容性不足，或强化机制过早耗尽加工硬化能力" → "当强化相尺度、分布或界面相容性失控时"

---

## Patch 2: Soften Wen2019 claim (LOW)

**Before:**
```
快速识别潜在高硬度或高强度候选~\cite{Wen2019_HEAML}
```

**After:**
```
快速识别满足目标性能要求的候选成分~\cite{Wen2019_HEAML}
```

**What changed:**
- "高硬度或高强度候选" → "满足目标性能要求的候选成分"
- Why: Wen2019 title says "desired property" — not specifically hardness/strength. Without full-text verification of the paper's actual target property, "目标性能" is more faithful to the paper's stated scope.
- The surrounding sentence structure is unchanged.

---

## Patch 3: Soften Sohail2025 methodological claim (LOW)

**Before:**
```
近期面向强韧合金的研究进一步表明，数据驱动模型只有与领域知识和实验验证结合，才能从预测工具转化为可信的材料设计路径~\cite{Sohail2025_FeNiCoAlTaML}。
```

**After:**
```
近期面向强韧合金的研究进一步显示，将数据驱动模型与领域知识、实验验证结合，有助于把预测结果转化为更可信的材料设计线索~\cite{Sohail2025_FeNiCoAlTaML}。
```

**What changed:**
- "表明" → "显示" (weaker verb: "demonstrates" → "shows")
- "只有与...结合，才能从预测工具转化为可信的材料设计路径" → "将...结合，有助于把预测结果转化为更可信的材料设计线索"
- Why: Sohail2025 is one example of ML+domain+experiment integration. The original "只有...才能" (only if...then) is too strong — it claims a necessary condition based on one paper. The revised "有助于" (helps/may contribute to) is more defensible for a single-reference claim.

---

## Patch 4: Add citation to P5 final mechanism sentence (HIGH)

**Before:**
```
细小共格析出相在 HEA 中可作为有效位错障碍，同时在适当界面相容性下保留基体塑性响应。
```

**After:**
```
细小共格析出相在 HEA 中可作为有效位错障碍，同时在适当界面相容性下保留基体塑性响应~\cite{Liang2018_CoherentNanoprecipitates,Yang2021_BifunctionalNanoprecipitates}。
```

**What changed:**
- Added `~\cite{Liang2018_CoherentNanoprecipitates,Yang2021_BifunctionalNanoprecipitates}` to the final sentence
- Why: This was the only uncited mechanism claim in the Introduction. Liang2018 demonstrates coherent nanoprecipitates achieving ultrastrong HEA. Yang2021 demonstrates bifunctional nanoprecipitates that strengthen and ductilize simultaneously. Both directly support the claim.
- Creates clean bookend: Introduction opens (P1) and closes (P5) with the same precipitation-mechanism references.
