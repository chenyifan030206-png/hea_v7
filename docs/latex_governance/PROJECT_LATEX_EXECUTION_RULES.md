# Project LaTeX Execution Rules — HEA_v7

## 1. Build and links

1. Default build uses `\usepackage[hidelinks]{hyperref}` — links active, visually black.
2. Blue-link QA mode: uncomment `\reviewlinkstrue` temporarily, rebuild, inspect, revert.
3. Compile: `xelatex → bibtex → xelatex → xelatex`.
4. Close PDF viewer before rebuilding; use alternate jobname if locked.

## 2. Caption style

1. `\captionsetup[figure]{name=Fig.,labelsep=period}` → "Fig. 1."
2. `\captionsetup[table]{name=Table,labelsep=period}` → "Table 1."
3. No colon after label. No "Figure" spelled out.

## 3. Cross-references

1. No hand-written "Fig. 3", "Table 2", "式 2", "[23]".
2. Chinese: `图~\ref{...}`, `表~\ref{...}`, `式~\eqref{...}`.
3. English: `\Figref{...}`, `\Tabref{...}`, `\Eqref{...}`.
4. Citations: `\cite{...}` only.

## 4. Equations

1. Displayed Methods equations: `\begin{equation}...\end{equation}` with `\label{eq:...}`.
2. Variables defined in prose immediately after equation.
3. `\mathrm` for multi-letter subscripts; `\text{-}` for dashes in math labels.
4. All inline math with `\mathrm` or subscripts must use `\(...\)`.

## 5. Figures

1. Each figure in own folder: `figures/figN/`.
2. Figure `.tex` file contains only float environment + `\includegraphics` + `\caption` + `\label`.
3. `\caption` before `\label` inside every float.
4. Vector (PDF/SVG) preferred; PNG acceptable for draft with "vector redraw required" in log.
5. Font: Times/serif, upright roman for model names, panel labels.
6. Panel labels: `(a)`, `(b)`, `(c)` — upright, consistent.

## 6. Tables

1. Native LaTeX `tabular` with `booktabs`.
2. Table caption: one-sentence summary.
3. Abbreviation legend: `\footnotesize` table note, not in caption.
4. Table 2 final placement deferred until S3/S4 completion.

## 7. Float placement

1. Float source after first text reference.
2. `figure*` / `table*` with `[!t]` / `[!b]` / `[!htbp]`.
3. No universal `[H]` or `FloatBarrier` until final layout pass.

## 8. Draft vs. final submission

1. Now: Chinese body text (xeCJK, SimSun). English captions.
2. Before submission: translate to English; remove xeCJK; final target journal class options.
3. CJK overfull hbox warnings: expected in draft, not errors.

## 9. Preflight

1. Run `python scripts/format_preflight.py` after every LaTeX edit.
2. Check: no undefined citations/refs, no duplicate labels, `\caption` before `\label`.
