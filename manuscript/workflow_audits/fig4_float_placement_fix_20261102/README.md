# Supplied Figure4 placement repair (2026-11-02)

User explicitly requested using the attached existing Figure4 and placing it near Section4.1. The actual file is `manuscript/latex/figures/fig4/fig4.png`; the typed shorter `figures/fig4.png` does not exist. Active input and label were already present. The full figure had been delayed tophysical18 because its image plus caption exceeded available float height.

Only wrapper option changed: `width=\textwidth,height=0.85\textheight,keepaspectratio`. The original image pixels, caption, label, input, author-approved text and bibliography were preserved. SHA256 of supplied image remains ae7c8a3c7b6148e145357673687bb0a80a7df2bd30cbd3f7c5417898137e1792.

Actual successful forced serial XeLaTeX/BibTeX build after PDF reader closed:21 physical pages. Section4.1physical10 -> Figure4physical11 (printed9); Figure5/6physical12/13, Table3/4physical9. All64 bibliography numbers unchanged. Figure4/caption and surrounding pages10–13 rendered and visually checked; no cropping, overlap or missing Figure4. The oversized-float warning is removed. Exact remaining warnings are in WARNINGS.csv; unrelated existing float-page diagnostics are not hidden.

1491 hashes checked:1489 unchanged, only wrapper/PDF changed locally. Source data, frozen models, candidate scores, Pareto/profile/VC/SHAP and all experiment/figure pixels remain unchanged. Latest supplied image is copied to the remote formal image path with identical bytes under the new authorization; no figure redraw. Draft PR25 remains unmerged.

Files read: project handoff, active Section4.1 input, Figure4 wrapper/image, prior integration/publishing records, original and newly built PDF/logs. Local reversible backups reside under ignored .local_backup/. Temporary layout preview is local-only and excluded from publication. Source/citation science gates from the prior audit remain separate from this layout repair.

Build command: `latexmk -g -xelatex -interaction=nonstopmode -file-line-error -halt-on-error main_elsevier.tex` from the formal local manuscript/latex directory. BUILD_CONSOLE.log and real auxiliary/log files accompany this audit. First attempt was blocked by PDF lock; success occurred only after user confirmed closing the reader.
