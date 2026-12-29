# JAC submission source, 29 December 2026

Use the two files in `manuscript/submission/jac/` with the figure files and bibliography style from the existing submission source ZIP. Extract the ZIP in a fresh working directory and replace main.tex and references.bib there. Keep the earlier package intact.

The Introduction retains the review through Liu et al., moves “More recently” to Liao et al. (10.1016/j.jallcom.2026.187111) and closes with the six prediction tasks, four objectives and comparison of B and C. The availability statement links to [the data used for this version](https://github.com/chenyifan030206-png/DATABASE/tree/8e3782c9854fd503436a6b5a6a9b08b91b32443d). The CRediT and AI declarations follow the submitted PDF. The journal metadata and footer were adjusted for JAC.

## Rebuild and review

Run pdfLaTeX, BibTeX, then pdfLaTeX twice on main. Check Liu [22], Liao [23], the four nominal compositions, and the link in Data availability. Keep training tables, fitted models and full rankings out of the data release. Do not change the protected manuscript or merge automatically.

Local verification used the figures embedded in the supplied manuscript PDF and locally available fonts. The resulting proof had 22 pages, 13 figures and 50 bibliography entries. This checks the source and cross-references. Rebuild with the original assets before submission.
