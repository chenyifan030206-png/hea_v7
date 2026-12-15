$ErrorActionPreference = 'Stop'
# Run from manuscript/latex. The validated R09 asset cache and SI AUX are inputs.
$d = 'drafts/condensed_20261209'
$q = "$d/revision_20261215/R09_layout_v2"
$b = "$d/build/review_400dpi_layout_v2"
$v = "$d/build/review_400dpi_20261215"
$j = 'HEA_v7_review_400dpi_layout_v2'
New-Item -Force -ItemType Directory $b | Out-Null
Copy-Item "$v/HEA_v7_review_400dpi.bbl" "$b/measure_main.bbl"
$env:max_print_line='1000'
xelatex -no-pdf -interaction=nonstopmode -halt-on-error "-output-directory=$b" -jobname=measure_main "\def\Rmeasure{1}\input{$d/main_elsevier.tex}" *> "$b/measure.console"
if ($LASTEXITCODE) { throw 'Layout measurement failed.' }
python -B -c "import sys; from pathlib import Path; sys.path.insert(0,sys.argv[1]); import make_images as m; m.B=Path(sys.argv[2]); m.Q=Path(sys.argv[3]); m.main((('main',13),),'graphics_map_layout_v2.tex')" "$d/revision_20261215/R09_integration" $b $q
if ($LASTEXITCODE) { throw '400 DPI asset creation failed.' }
latexmk -cd- -xelatex -interaction=nonstopmode -file-line-error -halt-on-error "-outdir=$b" "-jobname=$j" "$d/main_elsevier.tex" *> "$b/build.log"
if ($LASTEXITCODE) { throw 'Main layout-v2 build failed.' }
pdfinfo "$b/$j.pdf" > "$b/pdfinfo.txt"
pdfimages -list "$b/$j.pdf" > "$b/pdfimages.txt"
pdftotext -enc UTF-8 -layout "$b/$j.pdf" "$b/$j.txt"
pdftoppm -r 110 -jpeg "$b/$j.pdf" "$b/page"
if ($LASTEXITCODE) { throw 'Render failed.' }
