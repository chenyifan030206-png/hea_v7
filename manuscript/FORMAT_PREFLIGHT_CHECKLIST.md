# Format Preflight Checklist — hea_v7

**Run before every major manuscript export.**

## Compilation

- [ ] Clean auxiliary files: `rm -f main_elsevier.aux main_elsevier.bbl main_elsevier.blg main_elsevier.log`
- [ ] xelatex → bibtex → xelatex → xelatex cycle completes without fatal error
- [ ] `main_elsevier.pdf` generated

## Citations and references

- [ ] No "Citation ... undefined" in `.log`
- [ ] No "There were undefined citations" in `.log`
- [ ] No `[?]` or `??` visible in PDF
- [ ] DOI present for all references where available

## Labels and cross-references

- [ ] No duplicate `\label` (check `.log`: "multiply defined")
- [ ] No undefined references (check `.log`: "Reference ... undefined")
- [ ] All `\ref{}` resolve in PDF (no `??`)

## Figures

- [ ] All `\includegraphics{}` files exist at specified paths
- [ ] All figures appear near relevant text (not stacked at end)
- [ ] No figure/table/text overlap on any page
- [ ] Figure captions are in English
- [ ] `\caption` precedes `\label` inside every float
- [ ] No placeholder figures remain

## Tables

- [ ] All tables appear appropriately placed
- [ ] Table captions in English
- [ ] No table overflow beyond column width
- [ ] No placeholder tables remain in manuscript sections

## Layout

- [ ] No overfull `\hbox` > 5 pt (check `.log`)
- [ ] No excessive whitespace on any page
- [ ] No float stacking before References section
- [ ] Section numbering is correct and sequential

## Content

- [ ] Body text language status tracked (Chinese internal draft / English final)
- [ ] No forbidden manuscript-facing terms (CAND, REP-CAND, best alloy, AI-discovered, etc.)
- [ ] Captions do not overclaim results not yet shown
- [ ] References and handoff log updated after edits

## Tool

- [ ] Run `python scripts/format_preflight.py` as mechanical first pass
- [ ] Manually inspect PDF for visual issues
