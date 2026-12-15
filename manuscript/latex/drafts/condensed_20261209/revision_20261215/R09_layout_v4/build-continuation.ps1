$ErrorActionPreference='Stop'
# Run from manuscript/latex. Layout V4 reuses the V3 image map unchanged.
$d='drafts/condensed_20261209'
$b="$d/build/review_400dpi_layout_v4"
$v="$d/build/review_400dpi_layout_v3"
$main='HEA_v7_review_400dpi_layout_v4'
$si='HEA_v7_SI_400dpi_layout_v4'
New-Item -Force -ItemType Directory $b | Out-Null
if (!(Test-Path "$b/$si.aux")) { Copy-Item "$v/HEA_v7_SI_400dpi_layout_v3.aux" "$b/$si.aux" }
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
pdftoppm -r 100 -jpeg "$b/$main.pdf" "$b/page"
if ($LASTEXITCODE) {throw 'Review rendering failed.'}
