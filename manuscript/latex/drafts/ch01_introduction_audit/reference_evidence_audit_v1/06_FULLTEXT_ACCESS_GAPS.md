# 06_FULLTEXT_ACCESS_GAPS.md — Full-Text Verification Needed

## Status: No full-text papers independently verified

This audit was performed without independent full-text access. All evidence classifications are based on titles, abstracts, journal reputation, and field knowledge. The following papers would benefit from full-text verification before the Introduction is finalized for submission.

## High priority (directly affect claim accuracy)

| Paper | What to verify | Why |
|---|---|---|
| **Wen2019_HEAML** | Was the target property specifically hardness, or a general "desired property" framework? | Affects whether "高硬度或高强度候选" is precise |
| **He2016_PrecipitationHEA** | Does the paper discuss embrittlement from coarse phases, or only successful precipitation hardening? | Affects whether the negative claim in P1 needs a different citation |
| **Sohail2025_FeNiCoAlTaML** | Does the paper explicitly argue that ML+domain knowledge+experiment is necessary for credible design? | Affects whether the methodological claim is the paper's argument or our interpretation |

## Medium priority (confirm specific values and mechanisms)

| Paper | What to verify | Why |
|---|---|---|
| **Jiang2017_UltrastrongSteel** | Exact yield strength value; specific steel composition | Confirms the "接近 2 GPa" claim |
| **Li2023_Ductile2GPaSteels** | Exact elongation value; hierarchical substructure details | Confirms "可观的拉伸延性" |
| **Joseph2022_AlTiWindow** | Specific Al/Ti ratios and window boundaries | May be needed for Methods section later |
| **Xu2022_CoCrFeNiAlTiPrecipitation** | Whether B2 is presented as a risk or as a complementary strengthening phase | Affects how we frame "竞争析出相" |
| **Kaspar2023_LaserCladdedAlCoCrFeNiTi** | Specific coating outcomes (phase constitution, hardness) | May inform experiment expectations |

## Low priority (well-established field knowledge)

| Paper | What to verify | Why |
|---|---|---|
| **Yeh2004_HEA** | Founding concept — standard reference | Low risk |
| **Cantor2004_Equiatomic** | Founding concept — standard reference | Low risk |
| **Li2016_TRIPHEA** | Well-known TRIP-DP HEA paper | Low risk |
| **Rao2022_MLHEADiscovery** | Landmark ML discovery paper | Low risk |

## Current PDFs or full-text files in project?

A search for locally available full-text PDFs should be performed. Check:
- `manuscript/latex/drafts/ch01_introduction_audit/` — prior audits may have notes
- Any `papers/` or `references/` directory
- User's local reference manager

No full-text PDFs were found in the scanned project directories.

## Recommendation

Before submission:
1. Obtain full-text for the 3 HIGH priority papers
2. Verify exact claims against the papers' results sections
3. Update evidence classifications from TITLE_METADATA_ONLY to FULLTEXT_CONFIRMED where verified
4. Adjust prose if any claim-Reference mismatch is found
