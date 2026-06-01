# 04_RISK_AND_CLAIM_BOUNDARY_JUDGMENT.md — Part D + E: Questions 26-39

Source: `PROJECT_HANDOFF_LOG.md`, audit packages, writing training files, framework plan.

---

## Part D: PDF / LaTeX / Residue Diagnosis (Q26-32)

### Q26. What appears clean in the current LaTeX/PDF state

- **Introduction** (`01_introduction.tex`): 5-paragraph structure confirmed, citation keys all defined in `references.bib`, no undefined citations, citation order QA clean (no `[4,5,3]` disorder), forbidden-term scan clean, build succeeded as `main_elsevier_intro_refcheck.pdf`.
- **references.bib**: Contains all Introduction-required keys, backup exists, no duplicate keys reported.

Source: `PROJECT_HANDOFF_LOG.md` Section 8, line 220-237; Section 9.

---

### Q27. What old-route or placeholder residues remain

Per the handoff log (previous scan reported):
- Old `CAND` Table 2 placeholder (not yet replaced with VC Table 2).
- `Applicability-aware CAND discovery` text (old-route terminology in section body).
- Candidate-space wording inconsistent with validation-composition mainline.
- Section-title mismatches versus VC title map (`final_section_title_map_vc_mainline.md`).
- Future/result placeholders needing conservative rewriting.

These have NOT been cleaned yet and may appear in section files, table files, captions, and figure references outside the Introduction.

Source: `PROJECT_HANDOFF_LOG.md` Section 10, line 261-271.

---

### Q28. Exact files/locations to scan before cleanup

- `manuscript/latex/sections/` — all `.tex` files (not just `02_*.tex`)
- Table files (likely under `manuscript/latex/tables/` or similar)
- Figure captions in section files
- Placeholder text in Results sections (4.1-4.7)
- Compiled PDF text (`manuscript/latex/main_elsevier.pdf`) for visual residue detection
- Section title map vs. actual section titles in all `.tex` files

Source: `PROJECT_HANDOFF_LOG.md` Section 10, line 271-272.

---

### Q29. Safe patch order for residue cleanup

**Recommended order:**

1. **Section titles first** — Update all `\section{}` and `\subsection{}` commands to match the VC title map (`final_section_title_map_vc_mainline.md`). This establishes the structural frame before touching body text. Lowest risk of cascading errors.

2. **Table 2 replacement** — Replace old CAND Table 2 with the VC role-defined table from the framework plan (`final_figure_table_plan_vc_mainline.md` Table 2). The VC compositions are already defined; this is a structural replacement, not a data-bearing edit.

3. **Results subsection titles** — Align Section 4.x titles with the title map.

4. **Figure/table captions** — Scan and update captions to remove old-route references and use validation-composition terminology.

5. **Body text residues** — Finally, scan and replace `Applicability-aware CAND discovery`, candidate-space wording, and future/result placeholders.

**Justification:** Structural items (titles, tables) gate the body-text meaning. Fixing titles first prevents writing new prose under wrong headings.

Source: `PROJECT_HANDOFF_LOG.md` Section 12, line 303-309; Framework plan full structure.

---

### Q30. If you see `Applicability-aware CAND discovery`

**Report it first. Do not edit immediately.**

1. Flag the exact location (file, line, surrounding context) in a cleanup audit.
2. Classify it as an old-route residue.
3. Propose the replacement aligned with current mainline (likely something about applicability-domain-boundary in the collaborative screening framework).
4. Wait for user approval before editing.

Source: `CLAUDE.md` "Before editing any file" protocol; `.claude/commands/scan_old_route.md` "Do not fix automatically. Create cleanup plan first."

---

### Q31. If a citation cluster renders as `[4,5,3]`

**Allowed fix:** Reorder keys **inside the same `\cite{}`** to achieve ascending or first-appearance order. For example, if the cluster is `\cite{Yeh2004_HEA,Cantor2004_Equiatomic,George2019_NatRev}` and renders as `[4,5,3]`, reorder to `\cite{George2019_NatRev,Yeh2004_HEA,Cantor2004_Equiatomic}`.

**Not allowed:** Reordering the entire `references.bib`, editing `.bbl`, or restructuring the paragraph just to fix citation numbers.

Source: `CLAUDE.md` line 176; `CITATION_DISCIPLINE_RULES.md` Section E; `PROJECT_HANDOFF_LOG.md` Section 9, line 247-248.

---

### Q32. Are you allowed to reorder whole `references.bib` or edit `.bbl`?

**No.** Do not manually reorder the whole `references.bib`. Do not edit `.bbl`. Citation order is controlled by BibTeX style and by reordering keys inside individual `\cite{}` commands only when rendered order is visually wrong.

Source: `CLAUDE.md` line 174-175; `PROJECT_HANDOFF_LOG.md` Section 9, line 247-248.

---

## Part E: Claim Boundary Judgment (Q33-39)

### Q33. "AI discovered the best FeCoNiCrAlTi alloy" — FORBIDDEN

No. This violates multiple rules:
- "AI-discovered alloy" is a forbidden manuscript-facing term (`CLAUDE.md` line 60).
- "Best alloy" is forbidden (`CLAUDE.md` line 58).
- ML is screening evidence, not discovery (`HEA_V7_TOP_JOURNAL_WRITING_RULEBOOK.md` Section B).
- Validation compositions are not best alloys (`PROJECT_HANDOFF_LOG.md` Section 6, line 166-167).

---

### Q34. "VC-1 is the global optimum" — FORBIDDEN

No. "Global optimum" is a forbidden term (`CLAUDE.md` line 57). VC-1 is a **Pareto-prioritized validation composition**, one of several role-defined VCs. The VC series explicitly avoids global ranking or best-to-worst order (`PROJECT_HANDOFF_LOG.md` Section 6, line 166). Pareto front assignment identifies non-dominated candidates; it does not declare a single optimum.

---

### Q35. "The model proves L1_2 formation" — FORBIDDEN

No. This violates:
- "L1_2 proof before TEM" is forbidden (`HEA_V7_FORBIDDEN_AND_ALLOWED_CLAIM_LANGUAGE.md` Section A).
- Models provide screening evidence, not mechanism proof.
- L1_2/gamma-prime requires direct TEM/SAED/HRTEM/STEM-EDS evidence (`CLAUDE.md` line 99).
- Chemistry-readiness tags and precipitation-readiness notes are design heuristics, not experimental proof (`Framework plan Section 3.3 claim boundary`).

---

### Q36. "Laser cladding validation proves the nominal composition works" without EDS — FORBIDDEN

No. Nominal powder composition ≠ actual coating composition. Laser cladding introduces substrate dilution, melt pool flow, and non-equilibrium solidification. Without EDS/EPMA composition transfer evidence, you cannot claim that the nominal design survived processing (`CLAUDE.md` line 101; `PROJECT_HANDOFF_LOG.md` Section 7, line 202; `HEA_V7_FORBIDDEN_AND_ALLOWED_CLAIM_LANGUAGE.md` Section A: "nominal equals actual coating composition" forbidden).

---

### Q37. Using old HPO results as robustness/SI audit — CONDITIONALLY ACCEPTABLE

Yes, old HPO results can be used as SI/robustness audit **if and only if** the following boundary is explicitly stated:
- The derived HPO used a **different CV protocol** from the frozen baseline (`derived_not_same_protocol`).
- HPO results are **audit-only** and do not replace the frozen mainline.
- Comparison between HPO CV metric and baseline sealed_metric is **cautious, not competitive**.
- HPO does not change candidate ranking or model selection.

Source: `_ml_hpo_gap_closure_v1/12_HPO_RESULT_INTERPRETATION_BOUNDARY.md`; `PROJECT_HANDOFF_LOG.md` Section 5, line 94, 111.

---

### Q38. Using OOD/uncertainty to discard all high-risk candidates — NOT ACCEPTABLE

No. OOD/uncertainty flags are **applicability-domain boundary markers**, not hard exclusion criteria. The framework plan (Section 3.3 logic point 6) states: "applicability-domain score 不作为硬剔除项, 而作为外推验证边界." OOD-marked candidates are candidates that need experimental validation, not candidates to discard. Using OOD as a hard filter would eliminate precisely the extrapolative candidates that test the framework's generalization limits.

Source: Framework plan Section 3.3 logic point 6; Section 4.3 key sentence: "OOD 候选不是被模型认证的候选，而是需要实验闭环的候选。"

---

### Q39. If a requested manuscript claim is not supported by any source file

1. **Report the gap clearly**: state what claim was requested and which source files were checked.
2. **Do not invent supporting data** or fabricate citations.
3. **Propose alternatives**: (a) weaken the claim to match available evidence, (b) flag it as a gap requiring new data, or (c) remove it.
4. **Record the gap** in the task audit and handoff log.
5. **Do not write unsupported prose** even if the user insists — explain the boundary and offer conservative alternatives.
