# Actual build and page review - 2026-11-10

Command: `latexmk -xelatex -interaction=nonstopmode -file-line-error -halt-on-error main_elsevier.tex`, official manuscript/latex directory.

First terminal invocation encountered an incomplete auxiliary citation because VS Code onFileChange had already triggered its own latexmk build. Process inspection confirmed the concurrent LaTeX Workshop command and its xdvipdfmx child. No processes were killed, no source workaround or global setting change was made. Waited for that build to finish; the serial terminal invocation returned exit 0 with all PDF/XDV targets up to date. The actual newly generated PDF was then inspected, not the previous PDF. No auxiliary deletion or temporary jobname was required.

20 pages. Fatal errors, undefined citations, undefined references, duplicate labels, missing characters and overfull hbox: 0 each. Underfull hbox 18 (previous 17); overfull vbox 2 (previous 2). Existing font/locale and xdvipdfmx destination warnings are not claimed absent.

Physical page 15 rendered to page-15.png and visually inspected: English S4.4 title fits two lines; response paragraph contains the exact author-approved replacement; no separate mean equation remains; citations, columns and paragraph continuity are readable. No figure pixel or data changes.

During this task an external editor saved Introduction with trailing whitespace. Normalized text equals the published parent; no scientific text change. This task did not edit, revert or upload that file. Results bytes outside S4.4 are identical to the backup. Protection details are in PROTECTION.json.

GitHub default branch is not the working Draft PR branch. Prior integration was already in official local source and PR43. Default-branch visibility requires a separately authorized merge, which was not performed. Existing historical whole-Results-file hash CI failure remains a known upstream issue; no workflow or historical expected hash was relaxed.
