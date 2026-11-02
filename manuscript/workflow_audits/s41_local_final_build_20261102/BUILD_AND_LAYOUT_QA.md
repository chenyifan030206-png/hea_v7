# Actual formal build and warning comparison

Actual directory: `C:/Users/user/Desktop/科研小论文/hea_v7/manuscript/latex`.
Command: `latexmk -g -xelatex -interaction=nonstopmode -file-line-error -halt-on-error main_elsevier.tex`.
Exit:0. Fresh output:20 pages;54,890,384 bytes. SHA256 `8f42b92e345c3dd04d1c01b2432b574c943b68fb1e3fe865db7b5a33df24aeef`.

The initial output handle was reader-locked and VS Code's automatic build was active. The author confirmed closure of the formal reader. The controlled builder waited34seconds for the editor TeX processes to end, then ran its own87second forced serial recipe. No compiler was killed and no reader/application was forcibly closed. No concurrent terminal/editor build was started; no alternative jobname/PDF was retained.

`BUILD_EXIT.json` records actual command/start/end/exit, pre-forced-build and final SHA/mtime/size. The initial task PDF hash (`BASELINE.json`) was `da608b49525d91e2d3d1d3ba078ba8d56335229be9a31287bf9deb464b74fd98`; the intervening editor build is distinguished from the final independent run. The final mtime is after the forced command's start. Complete console and unmodified generated auxiliary files are archived; BBL is compiled, not manually authored.

| Log check | Actual before | Actual after |
|---|---:|---:|
| Fatal errors |0|0|
| Undefined citations |0|0|
| Undefined references |0|0|
| Duplicate labels |0|0|
| Missing glyphs |0|0|
| Overfull hbox |0|0|
| Underfull hbox |20|18|
| Overfull vbox |2|2|
| Other LaTeX/package warnings |3|3|
| BibTeX warnings/errors |0|0|

Two existing output-active5.6866pt vbox warnings and float-only text-page warnings remain associated with a large diagnostic figure page. The existing xeCJK unknown monospace family warning is unchanged. PDF frontmatter page-object notices from xdvipdfmx remain in the console; they are not undefined references. All warning lines/contexts are listed in `WARNINGS_BEFORE_AFTER.csv`. There was no new overfull hbox or visual clipping; no unrelated layout fix was attempted.

Actual final bibliography:62 printed references,103 pool entries. Six relevant printed references35–40 appear on physical p19; citations appear in4.1 on p10. Full first-use order matches generated AUX/BBL. Other protected Section4 groups may still reuse earlier numbers in nonascending source order; this task does not reorder their unchanged citation commands.

All20 pages were rasterized at110dpi; five contact sheets and the individual pages were inspected. Physical S4.1 p10; Fig4 p11; Fig5 p12; Fig6 p13; Table3/Table4 p9; references p17–20. These positions match the actual saved old formal PDF. The table width/caption arrangement and existing float strategy were preserved. See `PDF_VISUAL_QA.md` for detailed observation, not a blanket scientific sign-off.
