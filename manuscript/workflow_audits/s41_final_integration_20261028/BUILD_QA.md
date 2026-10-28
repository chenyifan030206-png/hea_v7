# Complete build QA

Formal source-first root: C:/Users/user/Desktop/科研小论文/hea_v7/manuscript/latex.
Exact PR baseline:17ec2eef80a209b430c0e2909d0ed045953dc238, branch codex/methods-s41-final-integration-20261028 is NOT used; actual branch codex/s41-final-integration-20261028, stacked on codex/methods-s35-final-sync-20261028. Older original-repository Intro/Methods3.1-3.3 differ from formal source and were deliberately not overwritten. The PR PDF is separately built from its matching27-dependency source manifest; do not present it as byte-identical to the formal source PDF.

Executed pipeline in each root: xelatex -no-pdf -interaction=nonstopmode -file-line-error -halt-on-error main_elsevier.tex; bibtex main_elsevier; xelatex -no-pdf twice; latexmk -xelatex -interaction=nonstopmode -file-line-error -halt-on-error main_elsevier.tex (final xdvipdfmx conversion). All five commands exit0 in both accepted builds. No manual .bbl edit, temporary final jobname, global style or editor-setting changes.

| Check | Formal | Exact PR |
|---|---:|---:|
| Physical pages |20|20|
| Fatal |0|0|
| Undefined citations |0|0|
| Undefined references |0|0|
| Duplicate labels |0|0|
| Overfull hbox |0|0|
| Underfull hbox |19|25|
| Overfull vbox |2|2|
| Missing glyphs |0|0|
| Active cited keys |59|57|

Baseline formal21pages/19underfull/2overfullvbox; new20pages/19/2. Prior exact-PR21pages/27underfull/2vbox; new20pages/25/2. No new overfull hbox. Vbox output warnings5.6866pt twice and float-only page warnings pre-existed; no image/caption clipping observed. Existing xeCJK CJKttdefault and xdvipdfmx duplicate front-matter page-destination warnings are NOT duplicate scientific labels. No unrelated fixes attempted.

Full build logs and warning source/log line numbers: formal_BUILD_FULL.log, remote_BUILD_FULL.log, *_WARNING_LINES.txt and *_command_1..5.log. Main formal PDF updated,20pages,SHA256 abdcc09d9d1047131b87a10dcee8a49478b64e94b4989414270eb7dbcb5b0b17. Exact PR PDF20pages,SHA256 3bdcdb99fe3c8373fa027b72f2fc8a14490d28f45d92799763343edb072f26f1. No reader lock encountered. Existing desktop extract was not touched.
