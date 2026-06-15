# Section-Order Fix

## Problem
FloatBarrier between S4.1 and S4.2 forced Fig.4 to occupy its own page, visually separating S4.1 from S4.2.

## Fix
Removed \FloatBarrier between S4.1 closing paragraph and S4.2 \subsection header.
Fig.4 wrapper already used [!t] (no page barriers inside wrapper).

## Before
```
...applicability evidence 展开。

\FloatBarrier

\subsection{Task-wise surrogate performance and screening readiness}
```

## After
```
...applicability evidence 展开。

\subsection{Task-wise surrogate performance and screening readiness}
```

## Fig.4 wrapper
- Path: manuscript/latex/figures/fig4/fig4_data_task_role.tex
- Placement: [!t] (was [!t], unchanged)
- No \clearpage, \newpage, \FloatBarrier, or \afterpage in wrapper

## Result
S4.2 now follows S4.1 directly in source. Fig.4 floats to top of page as [!t].
