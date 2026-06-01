# Overleaf Full Learning Notes — HEA_v7

**Date:** 2026-05-29
**Source inventory:** `docs/latex_governance/OVERLEAF_ELSEVIER_SOURCE_INVENTORY.md` (32 sources)
**Issue map:** `docs/latex_governance/CURRENT_MANUSCRIPT_LATEX_ISSUE_MAP.md`

## 1. Purpose and scope

Systematic LaTeX/Elsevier learning for HEA_v7 manuscript writing, figure/table/math formatting, citation management, and final submission.

## 2. Source inventory summary

32 sources catalogued: Overleaf Learn (26 topics), Elsevier instructions (1), CTAN packages (3), elsarticle documentation (1), real-paper reference (1).

## 3. Topic-by-topic learning notes

### 3.1 Introduction to LaTeX
- **General:** `\documentclass`, preamble, `\begin{document}`, body, `\end{document}`.
- **Project:** `elsarticle` with `final,5p,times`. Packages ordered: amsmath → booktabs → stfloats → placeins → hyperref → caption. xeCJK for Chinese draft only.
- **Wrong:** Packages after `\begin{document}`.
- **Right:** All packages in preamble. **Applied now.**

### 3.2 LaTeX basics
- **General:** Blank lines separate paragraphs. Special chars escaped. `\textbf`, `\emph`.
- **Project:** Never bare `_` in prose; use `\(...\)`. Lists via `itemize`.
- **Wrong:** `P_m` in plain text → "Missing $".
- **Right:** `\(P_m\)` in prose. **Applied now.**

### 3.3 Mathematics
- **General:** `\(...\)` inline, `\begin{equation}` display. `\mathrm` for multi-letter subscripts. `\text` for text in math. Variables defined after equation.
- **Project:** All Methods equations numbered via `\begin{equation}\label{eq:...}`. PR-AUC uses average-precision summation. No markdown artifacts.
- **Wrong:** `R^2 === 1 - ...` with `===`.
- **Right:** `R^2 = 1 - \frac{...}{...}`. **Applied now.**

### 3.4 Figures and tables
- **General:** `\includegraphics` in `figure`/`figure*`. `tabular`+`booktabs` in `table`/`table*`. `\caption` before `\label`.
- **Project:** Each figure in `figures/figN/`. Figure `.tex` = only float env. Vector preferred. Table caption: one sentence; abbrev legend in `\footnotesize` note.
- **Wrong:** Screenshot table. `\label` before `\caption`.
- **Right:** LaTeX tabular + booktabs + short caption + table note. **Applied now.**

### 3.5 Float placement
- **General:** `[h]` not exact. `[t]` top, `[b]` bottom, `[!]` override. `[H]` from float package (avoid overuse).
- **Project:** `figure*[!t]` for wide figs. `table*[!htbp]` for Table 2. Table 2 drift from S3.4/S4 placeholders = expected. Final pass after all sections written.
- **Wrong:** Force `[H]` everywhere.
- **Right:** Specifier + final layout pass. **Applied now; Table 2 deferred.**

### 3.6 Document structure
- **General:** `\input{file}` includes content. `\include{file}` adds `\clearpage`. Labels cross-file.
- **Project:** `\input{sections/...}`, `\input{figures/figN/...}`, `\input{styles/...}`.
- **Applied now.**

### 3.7 Cross-references and hyperlinks
- **General:** `\label{type:name}`, `\ref{}`, `\eqref{}`. `hyperref` = clickable links.
- **Project:** `\usepackage[hidelinks]{hyperref}` — active, black. Macros: `\Figref`, `\Tabref`, `\Eqref` in `journal_macros.tex`. Chinese: `图~\ref{}`, `式~\eqref{}`. No hand-written numbers.
- **Wrong:** "Figure 3 shows..."
- **Right:** `\Figref{fig:model_benchmark}` or `图~\ref{fig:model_benchmark}`. **Applied now.**

### 3.8 References and citations
- **General:** BibTeX + `\bibliographystyle` + `\bibliography`. latex→bibtex→latex→latex.
- **Project:** `elsarticle-num`, numeric order-of-appearance. `\cite{key}` only. DOI for all entries.
- **Wrong:** `[23] showed...`
- **Right:** `\cite{Saito2015_PrecisionRecall}`. **Applied now.**

### 3.9 Formatting
- **General:** Class controls fonts/margins/columns. `\small` for table notes.
- **Project:** `5p` = two-column. `\footnotesize` for abbreviation legends. CJK overfull = expected draft warning.
- **Applied now.**

### 3.10 Fonts and typography
- **General:** Class sets body font. Figures consistent with body.
- **Project:** Times/serif for all figures. Upright roman for model names, axis labels. No random system fonts.
- **Wrong:** Arial/Calibri in figures.
- **Right:** Times New Roman serif, upright roman. **Applied now.**

### 3.11 Commands and environments
- **General:** `\newcommand` for reusable macros.
- **Project:** Macros in `styles/journal_macros.tex`. `\DeclareRobustCommand{\placeholder}`.
- **Applied now.**

### 3.12 Languages and CJK
- **General:** xeCJK/ctex for Chinese with xelatex.
- **Project:** Draft: Chinese body + English captions. Final: English, remove xeCJK.
- **Applied now (draft); final deferred.**

### 3.13 Class files and packages
- **General:** Package order matters. `hyperref` loads late. Option clashes from duplicate loading.
- **Project:** `elsarticle` final,5p,times. Order: amsmath → booktabs → stfloats → placeins → hyperref → caption. `caption` compatible.
- **Applied now.**

### 3.14 Errors, warnings and debugging
- **General:** Read `.log`. "undefined" on pass 1 = normal. "overfull hbox" = margin excess. "Missing $" = math outside math mode.
- **Project:** CJK overfull = expected. Bare `_` in prose = error. Check `.log` after every build.
- **Applied now.**

### 3.15 Elsevier / elsarticle-specific
- **General:** `5p`/`3p`/`1p`/`preprint`/`review` options. `natbib` auto-loaded. Graphical abstract + highlights.
- **Project:** Current `5p,times`. `caption` overrides class style. Target journal final audit deferred.
- **Applied now; final journal pass deferred.**

### 3.16 Field-specific
- **General:** PGFPlots/TikZ for programmatic figures. Only if needed.
- **Project:** Current: matplotlib with serif fonts. No additional packages needed.
- **Reserved.**

## 4. Issue map
See `docs/latex_governance/CURRENT_MANUSCRIPT_LATEX_ISSUE_MAP.md`. 6 DONE, 9 DEFERRED/PENDING.

## 5. Do-not-do list
1. No hand-written Fig/Table/Eq/citation numbers
2. No `\label` before `\caption`
3. No random fonts in figures
4. No screenshot tables
5. No universal `[H]` or `FloatBarrier`
6. No ignoring compile errors
7. No bare `_` or `\mathrm` outside math mode
8. No markdown separators in LaTeX equations
9. No scientific content changes during formatting tasks
