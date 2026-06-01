# Format Governance — Elsevier / elsarticle

**Project:** hea_v7 (FeCoNiCrAlTi multi-objective collaborative screening)
**Date:** 2026-05-26
**Scope:** All manuscript LaTeX formatting and figure/table standards

## 1. Purpose and scope

This document defines the formatting standards for the hea_v7 manuscript. It determines how the manuscript is compiled, how figures and tables are prepared, and how the source is structured. It is binding for all future manuscript edits unless explicitly superseded by a target-journal-specific version at final submission.

## 2. Source hierarchy

When formatting rules conflict, the following hierarchy applies (highest priority first):

1. **Target journal Guide for Authors** (e.g., Acta Materialia, Materials & Design, MSEA) — not yet fixed
2. **Elsevier LaTeX instructions** (https://www.elsevier.com/researcher/author/policies-and-guidelines/latex-instructions)
3. **elsarticle documentation** from CTAN / project-local `elsarticle.dtx` / `doc/elsdoc.pdf`
4. **Real published Elsevier materials-journal papers** (Acta Materialia, Materials & Design, MSEA, J. Alloys Compd.)
5. **Local hea_v7 conventions** (Chinese drafting body, English captions, pipeline/nomenclature discipline)

## 3. Current project status

| Item | Current value |
|---|---|
| LaTeX class | `elsarticle` (project-local copy at `manuscript/latex/elsarticle/`) |
| Class options | `final,5p,times` |
| Compiler | xelatex (required for xeCJK Chinese text) |
| Build cycle | xelatex → bibtex → xelatex → xelatex |
| Citation style | `elsarticle-num` (numeric, order of appearance) |
| Bibliography | BibTeX, `bib/references.bib` |
| Figure format | PNG (raster); vector (SVG/PDF) preferred for final |
| Figure folder | `manuscript/latex/figures/` |
| Caption language | English (required for all figures, tables, schemes) |
| Body text language | Chinese (internal drafting); will be translated to English before submission |
| Template version | 2024 elsarticle bundle (project-local) |

## 4. Required LaTeX conventions

### 4.1 Class options
- Keep `final,5p,times` for current drafting (5p = two-column, times font).
- For author review: consider switching to `preprint,review,12pt` temporarily.
- Do NOT use `authoryear` unless the target journal explicitly requires it.
- Final submission option will be chosen per target journal (1p/3p/5p ± twocolumn).

### 4.2 Package policy
- Do not load packages already provided by elsarticle (graphicx, natbib, etc.)
- Required additional packages: `amssymb`, `amsmath`, `booktabs`, `xeCJK` (draft only)
- `xeCJK` and `\setCJKmainfont{SimSun}` are internal-draft only. Remove before English submission.

### 4.3 Figure/table environment rules
- Two-column (`5p`): Use `figure*` / `table*` for wide floats spanning both columns.
- Single-column (`1p`): Use `figure` / `table`.
- Place `\caption` before `\label` inside every float environment.
- Use `[t]` placement specifier by default for wide floats.

### 4.4 Label and cross-reference rules
- Figure labels: `fig:descriptive-name`
- Table labels: `tab:descriptive-name`
- Section labels: `sec:descriptive-name`
- Verify no duplicate labels before every build.

### 4.5 Bibliography rules
- Single `.bib` file: `bib/references.bib`
- `.bst` file: `elsarticle-num.bst` (project-local copy at `manuscript/latex/`)
- Verify all citation keys before submission.
- Include DOI for all references where available.
- Run `bibtex` after every citation-bearing edit.

### 4.6 Sectioning rules
- Use `\section`, `\subsection`, `\subsubsection` as needed.
- Do not use `\paragraph` as a substitute for subsection headings.
- Section labels must match `final_section_title_map_vc_mainline.md`.

## 5. Figure standards

### 5.1 File formats and resolution

| Type | Primary | Acceptable |
|---|---|---|
| Data plots | PDF (vector) or SVG | PNG ≥ 900 dpi |
| Framework schematics | SVG (vector) or PDF | PNG ≥ 1200 dpi |
| Photographs / micrographs | Not applicable yet | — |
| Combined figures | PDF (vector preferred) | PNG ≥ 900 dpi |

### 5.1A Figure file organization

Each manuscript figure must live in its own subfolder under `manuscript/latex/figures/`:

```
figures/
  fig1/
    fig1_framework.tex   % standalone figure environment + caption
    fig1.png             % image asset (or .pdf / .svg)
  fig2/
    ...
```

The figure `.tex` file contains ONLY the `\begin{figure*}...\end{figure*}` block (or `\begin{figure}...\end{figure}` for one-column). The manuscript section file includes it via `\input{figures/fig1/fig1_framework}`.

This convention ensures:
- Each figure is self-contained and auditable.
- Captions are tracked alongside their image assets.
- Image format changes (PNG → PDF/SVG) require only updating the figure folder, not the section `.tex` file.
- Preflight checks can verify figure assets by scanning figure folders.

### 5.2 Text in figures
- Figure text should use fonts consistent with the LaTeX manuscript body: Times / Times New Roman / LaTeX serif equivalent.
- Sans-serif fonts (Arial, DejaVu Sans) are not the default for current figures unless a target journal or specific graphical convention explicitly requires them.
- Minimum readable text size after scaling: 5 pt.
- All labels must resolve to real project values — no placeholder text in figures.

### 5.3 Caption style
- English only.
- Concise but self-contained — reader should understand the figure without reading the body.

### 5.3A Figure and table typography harmonization

1. All figures and tables must use fonts consistent with LaTeX manuscript body: Times / Times New Roman / LaTeX serif equivalent.
2. No default sans-serif (Arial, Calibri, DejaVu Sans), system-random fonts, or image-generator default fonts.
3. Mathematical symbols, variables, subscripts, and Greek letters must match LaTeX math formatting.
4. Model names, task labels, and body text in figures must be **upright roman**, not italic.
5. Font sizing must remain readable after scaling to column width: axis labels ≥ 7 pt, tick labels ≥ 6 pt.
6. Model abbreviations must be consistent across all figures: RF, ET, HGB, LogReg-L2, ovr-RF, ovr-ET.
7. All figure captions: English, paragraph-style, self-contained; caption below figure; label after caption.
8. Figures: PDF/SVG vector preferred; PNG only for internal draft or preview. If PNG-only, record "vector redraw required before submission" in handoff log.
9. Tables: LaTeX native table/tabular/booktabs. No screenshot tables. Caption above table per elsarticle convention.
10. After every figure/table update, record in handoff log: font family used, vector/raster status, whether axis labels are upright roman, whether final submission requires redraw.
- Framework captions: describe workflow logic without repeating full main text.
- Do NOT claim results not yet shown in Results/Discussion sections.
- Do NOT claim confirmed phases, L1_2 precipitation, mechanical superiority, or final validation unless supported.

### 5.4 Multi-panel figures
- Use (a), (b), (c)... panel labels.
- Describe all panels in order within the caption.
- Each panel must be clearly distinguishable.

## 6. Table standards

### 6.1 Caption placement
- Table captions go ABOVE the table (Elsevier convention).
- In `5p` mode this is automatically handled by elsarticle.

### 6.2 Width and alignment
- Tables must fit within column width.
- Wide tables: use `table*` environment.
- Use `booktabs` rules (`\toprule`, `\midrule`, `\bottomrule`).

### 6.3 Placeholder policy
- No placeholder tables in final manuscript sections.
- Placeholder `\placeholder{}` allowed in internal drafts only — must be resolved before submission.

### 6A. Table caption and abbreviation legend policy

1. Table captions should be concise, one-sentence summaries — not long explanatory paragraphs.
2. Method details, parameter descriptions, and abbreviation expansions should be placed in:
   - the body text immediately before or after the table;
   - a `\footnotesize` table note below the table body;
   - or Supplementary table notes if space is limited.
3. Abbreviation legends must NOT be embedded in the caption's main sentence. Use a table note:
   ```latex
   \begin{flushleft}
   \footnotesize RF, random forest; ET, ExtraTrees; ...
   \end{flushleft}
   ```
4. Table headers should be clear and readable. Use expanded nomenclature (e.g., ``Retained features'' not ``n'') unless space constraints require abbreviation.
5. Method tables (e.g., Table 2) should defer final placement lock until all manuscript sections are fully drafted. During the drafting stage, use `[!htbp]` and accept temporary float drift.

### 6B. Displayed equation numbering and annotation policy

1. All standalone mathematical expressions in Methods sections should use numbered equation environments (`\begin{equation}` or `\begin{align}`).
2. Equation numbering is automatic; never write numbers manually.
3. Every numbered equation that is cited later must have a unique `\label{eq:...}`.
4. Variable definitions must follow immediately after the equation — do not leave symbols unexplained.
5. Standard metric definitions (R², precision, recall, PR-AUC, macro PR-AUC) displayed as standalone equations should be numbered in sequence.
6. Avoid markdown-style equation syntax (``===='', ``##'', bare asterisks). All math must use LaTeX math mode.
7. In-text references: use `Eq.~\ref{eq:...}` (English) or `式~\ref{eq:...}` (Chinese draft).

### 6C. Hyperlink color policy

1. **Default build** (`\reviewlinksfalse`): `hidelinks` for clean Elsevier-style PDF. Links remain active but visually black.
2. **Temporary QA build** (`\reviewlinkstrue`): blue links for cross-reference inspection. Must be switched back after QA.
3. The presence or absence of blue color does not determine whether links are active; clickability must be verified in the PDF viewer.
4. Before submission, manually test Fig/Table/Eq/Citation/DOI jump behavior.

Implementation in preamble:
```latex
\newif\ifreviewlinks
\reviewlinksfalse
% \reviewlinkstrue  % enable only for temporary internal hyperlink QA
\ifreviewlinks
  \usepackage[colorlinks=true,linkcolor=blue,citecolor=blue,urlcolor=blue]{hyperref}
\else
  \usepackage[hidelinks]{hyperref}
\fi
```

## 7. Floating and layout standards

- No figure/table/text overlap allowed.
- Figures should appear near first textual reference.
- Use `\clearpage` only if extremely large float stacking occurs.
- Do NOT use `FloatBarrier` unless absolutely necessary.
- Overfull `\hbox` warnings should be inspected; >5 pt overfull requires fix.

## 8. Pre-submission checklist

See `FORMAT_PREFLIGHT_CHECKLIST.md` for step-by-step verification.

## 9. Known deviations and unresolved decisions

| Item | Status |
|---|---|
| Target journal | Not fixed. Final class options pending. |
| English translation | Pending. Body text currently Chinese (internal draft). |
| Figure format preference | Currently PNG; migrating to PDF/SVG for final. |
| Author block / frontmatter | Placeholder only; will be populated before submission. |
| `xeCJK` removal | Must remove before English final submission. |

## 10. Staged enforcement strategy

### Stage 1 (now)
- Format governance documents created.
- Manual preflight script available.
- Reusable CC audit prompt created.

### Stage 2 (after manuscript stabilizes)
- Optional git pre-commit or pre-export hook for mechanical checks only.

### Stage 3 (before submission)
- Full Elsevier final-format audit against chosen target journal.
- English translation completed.
- Author block and metadata finalized.
