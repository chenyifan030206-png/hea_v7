$ErrorActionPreference='Stop'
# Run from manuscript/latex. Reuse the existing V5 graphic map and image cache.
$d='drafts/condensed_20261209'
$b="$d/build/review_400dpi_text_v2"
$v="$d/build/review_400dpi_layout_v5"
$main='HEA_v7_review_400dpi_layout_v3_text_v2'
$si='HEA_v7_SI_400dpi_layout_v3_text_v2'
New-Item -Force -ItemType Directory $b | Out-Null
if (!(Test-Path "$b/$si.aux")) { Copy-Item "$v/HEA_v7_SI_400dpi_layout_v5.aux" "$b/$si.aux" }
$opts=@('-cd-','-xelatex','-interaction=nonstopmode','-file-line-error','-halt-on-error',"-outdir=$b")
foreach($i in 1..3) {
    latexmk @opts "-jobname=$main" "$d/main_elsevier.tex" *> "$b/main-final-$i.console"
    if ($LASTEXITCODE) {throw 'Main build failed.'}
    latexmk @opts "-jobname=$si" "$d/supplementary_information.tex" *> "$b/si-final-$i.console"
    if ($LASTEXITCODE) {throw 'SI build failed.'}
    if ($i -ge 2 -and -not (Select-String -Quiet -Path "$b/$main.log","$b/$si.log" -Pattern 'undefined|Rerun to get|Package xr Warning')) {break}
}
foreach ($job in @($main,$si)) {
    pdfinfo "$b/$job.pdf" > "$b/$job.info"
    pdfimages -list "$b/$job.pdf" > "$b/$job.images"
    pdftotext -enc UTF-8 -layout "$b/$job.pdf" "$b/$job.txt"
}
pdftoppm -r 90 -jpeg "$b/$main.pdf" "$b/final-page"
if ($LASTEXITCODE) {throw 'Rendering failed.'}
