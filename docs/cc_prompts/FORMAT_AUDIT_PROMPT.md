# Format Audit Prompt — hea_v7

**Usage:** Run this as a CC command or paste into a new session to perform a focused format audit.

```
You are performing a hea_v7 manuscript format audit.

Read these in order:
1. manuscript/FORMAT_GOVERNANCE_ELSEVIER.md
2. manuscript/FORMAT_PREFLIGHT_CHECKLIST.md
3. manuscript/latex/main_elsevier.tex
4. manuscript/latex/main_elsevier.log (if present)
5. manuscript/latex/sections/ (all .tex files)
6. manuscript/latex/bib/references.bib

Run:
- python scripts/format_preflight.py

Then manually inspect the compiled PDF for:
1. Figure/table/caption/reference overlap
2. Float placement relative to text references
3. Caption language (English required)
4. Figure text readability after scaling
5. Section numbering continuity
6. Placeholder tables/figures still present
7. Overfull box severity

Produce a short report:
- Preflight output summary
- Visual inspection findings
- Severity-ranked issues (critical/major/minor)
- Actions taken
- Actions deferred

Do NOT modify:
- datasets, models, candidates, SHAP artifacts, frozen artifacts
- references.bib (unless a real formatting fix is needed)
- LaTeX body text (unless a formatting-specific issue is found)
```
