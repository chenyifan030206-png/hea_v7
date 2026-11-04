# Real formal build

Commands: xelatex -interaction=nonstopmode -file-line-error -halt-on-error main_elsevier.tex -> bibtex main_elsevier -> xelatex -> xelatex. All4 final_serial steps exit0. Complete command stdout and final.log/blg/aux/bbl are saved in build_logs/. No bbl manual edits.

PDF 21 physical pages; 65 printed references; 118 BibTeX pool entries; SHA256 23f95c9be70f63b4a8abe758e23606b4ace34c3ec5d2d4fa7e0b2d3db1a94c88.

Final warning counts: {"fatal": 0, "undefined_citations": 0, "undefined_references": 0, "duplicate_labels": 0, "overfull_hbox": 0, "underfull_hbox": 20, "overfull_vbox": 2, "missing_characters": 0}. Baseline: {"fatal": 0, "undefined_citations": 0, "undefined_references": 0, "duplicate_labels": 0, "overfull_hbox": 0, "underfull_hbox": 18, "overfull_vbox": 2, "missing_characters": 0}. Exact final log lines are in WARNING_LINES.csv. Underfull hboxes reflect narrow justified English/reference lines; no new overfull hbox. Two existing5.6866pt overfull vboxes unchanged. Source prose/layout was not globally squeezed to remove warnings.

## Actual encountered failure and recovery
One intermediate final_1 attempt exited1 because VS Code onFileChange build overlapped and temporarily truncated aux (runaway citation argument), not because of approved prose. That failed command log is retained. Waited until latexmk/xelatex/xdvipdfmx processes ended; then final_serial completed with no concurrent source edits. Final aux is complete. No process killed, no editor settings changed, no auxiliary source data fabricated, no temporary jobname or extra final PDF used.

Bibliography formatting: omitted redundant URL fields from only the13 newly added DOI-bearing entries, keeping the original DOI-based reference style. No whole-BibTeX reorder.

Two descending groups remain in protected4.4 (60,18,61 and64,61); recorded, not silently edited outside scope.
