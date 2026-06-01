# 03_MANUSCRIPT_LOGIC_AND_SECTION_STRATEGY.md — Part C: Questions 18-25

Source: `manuscript/latex/sections/01_introduction.tex`, `manuscript/latex/planning/final_manuscript_framework_vc_mainline.md`, `HEA_V7_TOP_JOURNAL_WRITING_RULEBOOK.md`

---

### Q18. 5-paragraph Introduction logic progression

P1 opens with the field-level problem: ultra-high-strength structural alloys (2 GPa steels) achieve strength through dense obstacles, but obstacle stacking risks ductility loss. P2 narrows to HEAs as a platform where local chemical fluctuations, short-range order, and variable SFE offer new plastic stability mechanisms, introducing FeCoNiCrAlTi as the Al/Ti-regulated system. P3 sharpens to the Al/Ti opportunity-risk: L1_2/gamma-prime strengthening window vs. B2 competing phase, establishing that Al/Ti is a window variable, not a monotonic strengthening knob. P4 introduces the methodological gap: single-target ML ranking cannot preserve tensions among strengthening, ductility, and phase compatibility — motivating the multi-objective collaborative screening framework with evidence lines. P5 closes with the experimental validation path: laser-cladding as non-equilibrium processing, composition transfer, and coherent nanoprecipitation-mediated strengthening as the targeted mechanism closure.

Progression: **field problem → system narrowing → mechanism opportunity/risk → framework necessity → experimental closure**. This is Nature-style logic.

Source: `01_introduction.tex` lines 4-13; `PROJECT_HANDOFF_LOG.md` Section 8, line 214-218.

---

### Q19. Why Section 2 cannot be written immediately after Introduction

The handoff log Section 10 documents known old-route residues throughout the manuscript: old CAND Table 2 placeholder, `Applicability-aware CAND discovery` text, section-title mismatches, and candidate-space wording. Writing Section 2 (the conceptual framework chapter) before cleaning these residues would:
- Risk reviving old CAND/REP-CAND logic in the framework definition.
- Create terminology inconsistency between Introduction (VC mainline) and later sections (still containing old-route placeholders).
- Make Section 2's evidence-line definitions inconsistent with section titles that still reference old routes.
- Violate the rule that every section must use the current mainline terminology.

Source: `PROJECT_HANDOFF_LOG.md` Section 10, line 261-271; Section 12, line 303-310.

---

### Q20. Section 2's main purpose in current architecture

Section 2 should **define the conceptual architecture of the multi-objective collaborative screening framework**. It explains WHY heterogeneous model outputs can be organized as complementary evidence lines (strengthening benefit, strength threshold, ductility safety, phase compatibility, applicability domain) rather than a single black-box score. It should introduce the logic of Pareto-guided prioritization and reference-profile consensus without reporting any results, metrics, or candidate rankings. It is a **conceptual framework chapter**, not a methods or results chapter.

Source: Framework plan Section 2, line 48-88; Title map Section 2, "定义强化收益、强度阈值、延性安全、相兼容性和适用域证据如何组成协同筛选框架。"

---

### Q21. What Section 2 should avoid saying

- No model performance metrics or benchmark results.
- No VC candidate tables or rankings.
- No claims about which VC is "best."
- No old CAND/REP-CAND terminology.
- No "global optimum" or "AI-discovered" language.
- No experimental claims (experiments belong in later sections).
- No detailed Methods protocol (that's Section 3).
- No SHAP or descriptor interpretation as mechanism proof.

Source: Framework plan Section 2, "Claim boundary" and "Section positioning."

---

### Q22. Evidence lines in the multi-objective collaborative screening framework

1. **Strengthening benefit** — HV regression + HV-high classification, identifies hardness/strengthening potential.
2. **Strength threshold** — YS-high + UTS-high classification, identifies whether candidate meets strength sufficiency.
3. **Ductility safety** — EL-good classification, used as ductility-informed safety signal (not direct elongation prediction).
4. **Phase compatibility** — phase-risk signal, controls B2/Laves/Sigma risk (not quantitative phase fraction prediction).
5. **Applicability domain** — OOD, calibration, uncertainty flags, marks extrapolation boundaries.

These are NOT independent models; they are complementary evidence types organized from heterogeneous task outputs.

Source: Framework plan Section 2, logic chain points 3-7; `CLAUDE.md` line 40-45.

---

### Q23. How to explain Pareto-guided prioritization and reference-profile consensus

**Pareto-guided prioritization:** Present it as a multi-objective conflict-resolution method, not a black-box scorer. Explain that in FeCoNiCrAlTi space, strengthening benefit, strength threshold, ductility safety, and phase compatibility naturally conflict — improving one often degrades another. Pareto front assignment identifies the non-dominated region where no objective can be improved without worsening another. This is the first filter, not the final answer.

**Reference-profile consensus:** Present it as a robustness check against arbitrary weighting. Different experimental strategies (balanced, high-strength, ductility-preserving, phase-conservative, exploration) define different reference profiles. A candidate that appears consistently across multiple profiles is more robust to weighting assumptions than one that only appears under a single profile. This reduces dependence on any single weighting scheme without claiming optimality.

Source: Framework plan Section 2 logic chain points 8-9; Section 3.3 logic chain points 5-8; key sentences.

---

### Q24. How to handle SHAP/descriptor interpretation

SHAP and descriptor importance analysis should be presented as **model-behavior interpretation tools**, not physical mechanism proof. They answer: "Is the model relying on materials-physics-relevant features?" — not "What is the physical mechanism?"

**Allowed:** "Descriptor importance analysis shows the model predominantly relies on VEC, atomic size mismatch, and modulus mismatch, which is consistent with known solid-solution strengthening and phase stability heuristics."

**Forbidden:** "SHAP analysis proves that Al/Ti ratio controls L1_2 formation" or "The model discovered that Cr content determines B2 precipitation."

Descriptor interpretation is a **model-sanity check**, not a mechanism discovery tool. Physical proof requires TEM/XRD/experimental evidence.

Source: `HEA_V7_FORBIDDEN_AND_ALLOWED_CLAIM_LANGUAGE.md` Section A ("SHAP proves mechanism" forbidden), Section B (preferred: "descriptor interpretation / model-behavior evidence"); Framework plan Section 4.3.

---

### Q25. Connecting ML screening to laser-cladding validation without overclaiming

The connection must be framed as: **ML screening provides evidence for candidate prioritization; laser cladding provides experimental validation of the prioritized candidates.** ML outputs are screening evidence, not experimental facts. The correct narrative:

1. ML identifies promising composition regions where strengthening, ductility safety, and phase compatibility signals converge.
2. VC compositions are selected from these regions for experimental testing.
3. Laser cladding tests whether the ML-prioritized compositions produce the expected phase constitution, mechanical response, and (if supported) nanoprecipitation.
4. The experimental outcome validates (or does not validate) the screening logic — it does not validate the ML model as a discovery engine.

**Avoid:** "ML discovered the alloy and experiments confirmed it." **Use:** "The screening framework identified VC compositions that were subsequently examined through laser-cladding validation."

Source: `HEA_V7_TOP_JOURNAL_WRITING_RULEBOOK.md` Section B; Framework plan Section 3.3-3.4 boundaries.
