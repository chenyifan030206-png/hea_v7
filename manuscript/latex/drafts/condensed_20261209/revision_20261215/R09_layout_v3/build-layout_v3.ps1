$ErrorActionPreference='Stop'
# Run from manuscript/latex after applying the V3 source changes.
$d='drafts/condensed_20261209'
$q="$d/revision_20261215/R09_layout_v3"
$v="$d/build/review_400dpi_layout_v2"
$s="$d/build/review_400dpi_20261215"
$b="$d/build/review_400dpi_layout_v3"
$main='HEA_v7_review_400dpi_layout_v3'
$si='HEA_v7_SI_400dpi_layout_v3'
New-Item -Force -ItemType Directory $b | Out-Null
Copy-Item "$v/HEA_v7_review_400dpi_layout_v2.bbl" "$b/measure_main.bbl"
if (!(Test-Path "$b/$si.aux")) { Copy-Item "$s/HEA_v7_SI_400dpi.aux" "$b/$si.aux" }
$env:max_print_line='1000'
xelatex -no-pdf -interaction=nonstopmode -halt-on-error "-output-directory=$b" -jobname=measure_main "\def\Rmeasure{1}\input{$d/main_elsevier.tex}" *> "$b/measure.console"
if ($LASTEXITCODE) {throw 'Measurement failed.'}
python -B -c "import sys; from pathlib import Path; sys.path.insert(0,sys.argv[1]); import make_images as m; m.B=Path(sys.argv[2]); m.Q=Path(sys.argv[3]); m.main((('main',13),),'graphics_map_layout_v3.tex')" "$d/revision_20261215/R09_integration" $b $q
if ($LASTEXITCODE) {throw 'Image cache preparation failed.'}
$opt=@('-cd-','-xelatex','-interaction=nonstopmode','-file-line-error','-halt-on-error',"-outdir=$b")
foreach($i in 1..3) {
    latexmk @opt "-jobname=$main" "$d/main_elsevier.tex" *> "$b/main-$i.console"
    if ($LASTEXITCODE) {throw 'Main build failed.'}
    latexmk @opt "-jobname=$si" "$d/supplementary_information.tex" *> "$b/si-$i.console"
    if ($LASTEXITCODE) {throw 'SI cross-reference build failed.'}
    if ($i -ge 2 -and -not (Select-String -Quiet -Path "$b/$main.log","$b/$si.log" -Pattern 'undefined|Rerun to get|Package xr Warning')) {break}
}
foreach ($job in @($main,$si)) {
    pdfinfo "$b/$job.pdf" > "$b/$job.info"
    pdfimages -list "$b/$job.pdf" > "$b/$job.images"
    pdftotext -enc UTF-8 -layout "$b/$job.pdf" "$b/$job.txt"
}
pdftoppm -r 110 -jpeg "$b/$main.pdf" "$b/page"
if ($LASTEXITCODE) {throw 'Review rendering failed.'}
