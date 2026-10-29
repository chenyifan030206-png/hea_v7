# Protected-artifact confirmation

Local SHA256 comparison: **1482/1482 unchanged**, including original presentation, current formal sources/PDF, frozen artifacts, inherited experimental/source inventories and active figures. See before/after CSVs; hash comparison is against this task's starting state, not against an old clean checkout. Pre-existing dirty/deleted files in the author's master checkout were not restored or included as new deletions.

Formal PDF unchanged: `da608b49525d91e2d3d1d3ba078ba8d56335229be9a31287bf9deb464b74fd98`.

- No datasets modified.
- No frozen model pipeline or feature-selection output modified.
- No candidate prediction, T1–T5 score, Pareto rank, reference profile or validation composition modified.
- No SHAP source or result modified; no SHAP recomputation.
- No model retraining, candidate screening, hardness recount or new tensile-curve computation.
- No original experiment, PPT, image, formal figure, table source or formal PDF modified.
- No formal LaTeX subsection or active bibliography modified; no manuscript build run.
- No old audit baseline edited. PR14 evidence is reused by reference, not rewritten.
- New files are planning/evidence records and retrieval/validation/publication helpers only. One administrative handoff bullet and a scoped static CI workflow accompany them.
- Local article caches and copyrighted figure renderings are excluded from publication.

The publication helper separately checks that the author's working HEAD and staged-index logical contents do not change. It constructs a commit against the pinned planning branch in the pre-existing isolated object store; it does not switch the dirty checkout, pull, merge, rebase, reset, clean, force-push or merge a PR.
