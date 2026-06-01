# Full Manuscript Residue Scan

## Scope

Scanned:

- `manuscript/latex/sections/`
- `manuscript/latex/tables/`
- compiled PDF text from `main_elsevier_intro_final.pdf`

## Urgent Introduction findings

- No forbidden old-route terms were found in the current Introduction text.
- The word `候选` appears in P4 in a general literature context: "潜在高硬度或高强度候选". This is not an old CAND ID residue, but should be reviewed during final style polish if strict validation-composition terminology is desired.
- The Introduction currently has missing BibTeX keys, causing visible citation `?` markers in the PDF.

## Later-section residues

### Old CAND / candidate residues

- `tables/table2_cand_shortlist.tex` caption: `CAND validation-priority shortlist.`
- `tables/table2_cand_shortlist.tex` label: `tab:cand-shortlist`
- `tables/table2_cand_shortlist.tex` body: `Candidate`, `CAND ID`, `Nominal composition`
- `sections/04_results_discussion.tex`: subsection `Applicability-aware CAND discovery`
- `sections/03_materials_methods.tex`: subsection/label still uses candidate-space wording.

### Old Table 2 placeholder

`table2_cand_shortlist.tex` is inconsistent with the final table plan. It should become `Table 2. Role-defined validation compositions` with VC ID, nominal at.% composition, validation role, evidence-line support, precipitation-readiness tag, chemistry-plausibility note, applicability-domain flag and validation objective.

### Section-title mismatch

Several placeholder section titles do not match `final_section_title_map_vc_mainline.md`; see `03_CURRENT_LATEX_STRUCTURE_SCAN.md`.

### Experimental result language

Later sections contain placeholder phrases such as:

- `Experimental validation results placeholder.`
- `Actual composition and phase constitution validation`
- `Mechanical response and strength--toughness validation`

These are placeholders, not unsupported results, but the future rewrite should avoid implying completed experimental validation unless data are available.

### Compiled PDF layout residue

The compiled PDF interleaves tables and references with placeholder section text because the manuscript is still skeletal. This is expected at this stage but should be cleaned during full-manuscript preparation.

## Forbidden-term scan summary

Scanned terms:

- old CAND
- REP-CAND
- final innovation seal
- benefit-forward comparator
- old route
- global optimum
- best alloy
- optimum alloy
- AI-discovered alloy
- bridge data
- NanoIndent
- trial-only
- DISMA
- CALPHAD prior-only
- DFT prior-only
- OQMD
- AFLOW

Findings:

- Introduction: no urgent forbidden-term hit.
- Later LaTeX/table placeholders: CAND/candidate residues remain and should be fixed in the next full-manuscript consistency pass.

