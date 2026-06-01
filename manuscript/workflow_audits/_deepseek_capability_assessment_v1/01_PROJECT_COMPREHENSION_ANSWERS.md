# 01_PROJECT_COMPREHENSION_ANSWERS.md — Part A: Questions 1-8

Source: `manuscript/PROJECT_HANDOFF_LOG.md`, `CLAUDE.md`, `manuscript/latex/sections/01_introduction.tex`

---

### Q1. Current manuscript-facing mainline as a causal chain

Multi-objective collaborative screening framework  
→ feature-optimized surrogate evidence  
→ validation-composition prioritization  
→ validation compositions (VC-1 through VC-6, VC-S1)  
→ laser-cladding validation (non-equilibrium processing on 316L substrate)  
→ coherent nanoprecipitation-mediated strengthening path (L1_2/gamma-prime targeted, TEM required)

Source: `manuscript/PROJECT_HANDOFF_LOG.md` Section 1, line 15-20; `CLAUDE.md` line 25-31.

---

### Q2. Forbidden internal route names and why

**Forbidden in manuscript prose:** old CAND, REP-CAND, final innovation seal, benefit-forward comparator, old route, bridge data, NanoIndent, trial-only, DISMA, CALPHAD prior-only, DFT prior-only, OQMD, AFLOW.

**Why:** These are internal project route names, historical exploration labels, or prior-only data source labels. REP-CAND was the internal candidate-prioritization that produced the validation compositions — the collaborative screening logic was adopted into the current mainline, but manuscript-facing prose uses "validation compositions / 验证成分", not internal route names. Using old CAND/REP-CAND in manuscript would confuse readers with internal development history and undercut the current narrative architecture.

Source: `PROJECT_HANDOFF_LOG.md` Section 1 line 22-23, Section 3 line 49-69; `CLAUDE.md` line 52-70.

---

### Q3. "Validation compositions / 验证成分" meaning

Validation compositions are **role-defined experimental validation targets**, not best alloys, not global optima, not AI-discovered winners. They are compositions selected through a multi-objective collaborative screening framework where each VC serves a specific experimental role (L1_2-targeted, phase-conservative, ductility-preserving, etc.). They are designed for experimental closure via laser cladding — their value is judged by experimental results, not computational scores alone.

**Not the same as "best alloy" or "global optimum"** — those terms are forbidden. VC numbering (VC-1, VC-2...) is a manuscript-facing label system, not a best-to-worst ranking.

Source: `PROJECT_HANDOFF_LOG.md` Section 6, line 158-189; Section 4, line 71-85.

---

### Q4. Introduction status

The Introduction is a **Chinese logical draft that is structurally sealed and citation-clean**. It has 5 paragraphs (P1: ultra-high-strength alloys/2 GPa steels, P2: HEA platform, P3: Al/Ti opportunity-risk, P4: ML collaborative screening framework, P5: laser-cladding validation + coherent nanoprecipitation). Build succeeded. Undefined citations resolved. Forbidden-term scan clean.

**It is NOT:** final English translation, final journal-language polishing, or submission-ready prose.

Source: `PROJECT_HANDOFF_LOG.md` Section 8, line 207-240.

---

### Q5. Next gate before Section 2 rewriting

**Full-manuscript old-route residue cleanup.** Specifically: clean old CAND Table 2 placeholder, `Applicability-aware CAND discovery`, section-title mismatches versus the VC title map, figure/table captions inconsistent with validation-composition mainline, and future/result placeholders. Only after all sections are consistency-clean should Section 2 begin.

Source: `PROJECT_HANDOFF_LOG.md` Section 10, line 261-279; Section 12, line 299-317; Section 13, line 345-349.

---

### Q6. Highest-risk claim currently assumed

The claim that **laser-cladding experiments reveal a coherent nanoprecipitation-mediated strengthening path** (L1_2/gamma-prime). This is stated in the final paragraph of the Introduction and is a high-competition narrative assumption. It requires direct microscopy evidence (TEM/SAED/HRTEM/STEM-EDS) that may not yet exist.

Source: `PROJECT_HANDOFF_LOG.md` Section 7, line 193-198; `CLAUDE.md` line 97-99.

---

### Q7. Downgrade path if coherent nanoprecipitation is not supported

If TEM/SAED/HRTEM/STEM-EDS does not resolve L1_2/gamma-prime:

1. **Introduction final paragraph** must be downgraded — remove or weaken the coherent nanoprecipitation claim.
2. **Results/Discussion Section 4.7** (Mechanistic interpretation) must shift from "L1_2-targeted mechanism closure" to "transferability validation."
3. **Conclusions** must reflect the actual experimental outcome.
4. The fallback narrative becomes: composition transfer, phase constitution, coating integrity, mechanical response, and transferability/generalization evidence — without claiming L1_2 formation.

Source: `PROJECT_HANDOFF_LOG.md` Section 7, line 199-204; Framework plan Section 4.7.

---

### Q8. Why nominal composition ≠ actual coating composition

Laser cladding involves substrate dilution, melt pool flow, and repeated thermal cycling. The actual coating composition after laser cladding differs from the nominal powder recipe due to dilution from the 316L substrate and elemental redistribution during non-equilibrium solidification. Only EDS/EPMA measurement can establish the actual coating composition. Equating nominal with actual would be scientifically false and would invalidate composition-property correlations.

Source: `PROJECT_HANDOFF_LOG.md` Section 7, line 202; `CLAUDE.md` line 101; Framework plan Section 3.3 logic point 11, Section 3.4 logic point 3.
