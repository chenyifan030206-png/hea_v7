# Build Recipe Confirmation

## Build action in this takeover

No build was run during this takeover audit, per user instruction.

## Recommended project build command

Working directory:

```bash
cd manuscript/latex
```

Preferred full citation refresh route from project governance:

```bash
xelatex main_elsevier.tex
bibtex main_elsevier
xelatex main_elsevier.tex
xelatex main_elsevier.tex
```

Alternative project recipe when `latexmk` is used:

```bash
latexmk -xelatex -interaction=nonstopmode -halt-on-error main_elsevier.tex
```

## Engine

XeLaTeX is required for current Chinese draft text and `xeCJK`.

## Output PDF name

Default output must remain:

- `main_elsevier.pdf`

No new named PDF should be retained after final build.

## Log checks to run after a future build

```bash
grep -n "Fatal" main_elsevier.log || true
grep -n "undefined" main_elsevier.log || true
grep -n "Undefined" main_elsevier.log || true
grep -n "Duplicate" main_elsevier.log || true
grep -n "Overfull \\hbox" main_elsevier.log || true
grep -n "Underfull \\hbox" main_elsevier.log || true
```

## Current observed build state from existing files

- Existing `main_elsevier.pdf`: present, timestamp 2026-06-11 16:41:12, size 65,591,538 bytes.
- Existing `main_elsevier.log` reports: `Output written on main_elsevier.pdf (20 pages).`
- Existing log scan observed no fatal error lines, no undefined citation/reference lines in the sampled warning scan, and underfull hbox warnings are present.
- Existing log contains `Label(s) may have changed. Rerun to get cross-references right.`
- Extra PDFs already present before this takeover:
  - `main_elsevier_audit.pdf`
  - `main_elsevier_build2.pdf`

This takeover did not update `main_elsevier.pdf` and did not create any extra PDF.
