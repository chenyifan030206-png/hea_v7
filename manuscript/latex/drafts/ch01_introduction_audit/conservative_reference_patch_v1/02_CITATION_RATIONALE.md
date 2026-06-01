# 02_CITATION_RATIONALE.md — Why Each Patch Was Applied

## P1: Why split the precipitation sentence?

**Problem:** A single `\cite{He2016,Liang2018,Yang2021}` was asked to support both:
1. Fine coherent precipitates → dislocation resistance + preserved plasticity (POSITIVE)
2. Coarse/incompatible phases → embrittlement (NEGATIVE)

He2016, Liang2018, and Yang2021 all demonstrate successful precipitation-strengthened alloys. None is primarily a study of coarse-phase embrittlement.

**Fix:** Positive claim retains citation (directly supported). Negative claim stands on its own as general metallurgy knowledge — splitting improves citation precision. If the negative claim later needs a citation, a dedicated fracture/embrittlement reference should be added.

## P2: Why soften Wen2019?

**Problem:** Wen2019's title says "desired property" — not specifically "high hardness or high strength." Without confirming the paper's actual target property via full-text, the claim "高硬度或高强度候选" risks attributing specificity not present in the paper.

**Fix:** "满足目标性能要求的候选成分" is faithful to "desired property" while avoiding potential over-specification. This is a conservative hedge pending full-text verification.

## P3: Why soften Sohail2025?

**Problem:** The original wording "只有...才能" (only if...then) asserts a necessary condition for credible ML-guided design, supported by a single reference (Sohail2025). One paper cannot establish a methodological necessity claim.

**Fix:** "显示...有助于" (shows...helps/may contribute) preserves the paper's contribution while acknowledging it as a supporting example, not proof of a universal methodological requirement. This is standard "weaken the verb" discipline for Introduction-level claims.

## P4: Why add citation to P5 final sentence?

**Problem:** The final sentence of the Introduction — the rhetorical climax — made a mechanism claim about coherent nanoprecipitates in HEAs without any citation. This weakened the logical foundation for the entire experimental narrative.

**Fix:** Adding Liang2018 + Yang2021 directly supports the claim. Both papers study coherent/bifunctional nanoprecipitates that strengthen while preserving ductility in HEAs/MEAs. This also creates a clean bookend: the Introduction opens and closes with the same reference pair.

## What was NOT changed (and why)

| Item | Why not changed |
|---|---|
| P5 laser-cladding process claims | Gong2023 (review) + Kaspar2023 (adjacent system) provide adequate process-level support for an Introduction |
| P3 Joseph2021/2022/Xu2022 adjacent-system caveat | "相邻体系" is already explicit — scientifically honest |
| P2 MaLiu2024 chemical inhomogeneity | Review paper on exact topic — strong support |
| P1 Jiang2017/Li2023 2 GPa steel examples | Well-known Nature/Science papers — titles directly match claims |

## Full-text verification reminder

The patch softens the 3 riskiest claims (P1 negative, Wen2019, Sohail2025) but does NOT upgrade any reference to FULLTEXT_CONFIRMED. The evidence classifications from `reference_evidence_audit_v1` remain: 0 FULLTEXT_CONFIRMED, 9 ABSTRACT_CONFIRMED, 8 TITLE_METADATA_ONLY.
