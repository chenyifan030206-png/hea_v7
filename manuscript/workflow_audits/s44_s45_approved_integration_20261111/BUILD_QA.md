# Official build

Working directory: `C:/Users/user/Desktop/科研小论文/hea_v7/manuscript/latex`.

Command: `latexmk -xelatex -interaction=nonstopmode -file-line-error -halt-on-error main_elsevier.tex`.

Actual exit0; latexmk invoked BibTeX and repeated XeLaTeX automatically, then xdvipdfmx wrote66225069 bytes. No temporary jobname, no manual BBL edit, no package/global layout changes, no simultaneous VS Code build. Full final logs: `build_main_elsevier.log`, `build_main_elsevier.blg`; dependency/run-state files are included. Output: official `main_elsevier.pdf`,21 physical pages, SHA256 `df13eb679e83428bb864d9a18c842d47bcdd462340b8507125e60dadf27cd355`.

Warning comparison and counts: `BUILD_QA.json`. Fatal0; undefined citations0; undefined references0; duplicate labels0; missing characters0; overfull hbox0. Underfull hbox17 (before18); overfull vbox2 (before2; existing Fig4 float page). Existing CJKttdefault and duplicate frontmatter destinations unchanged. No unrelated repairs.

Baseline/source protection checks and numeric source comparisons are separate from successful typesetting; build success does not close hardness raw-provenance or partial citation-evidence issues.
