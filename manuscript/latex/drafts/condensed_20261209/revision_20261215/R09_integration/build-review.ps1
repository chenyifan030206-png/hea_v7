$ErrorActionPreference = 'Stop'
# Run from manuscript/latex, or from the root of the local source package.
$draft = 'drafts/condensed_20261209'
$build = "$draft/build/review_400dpi_20261215"
New-Item -Force -ItemType Directory $build | Out-Null
$opts = @('-cd-', '-xelatex', '-interaction=nonstopmode', '-file-line-error',
          '-halt-on-error', "-outdir=$build")
foreach ($i in 1..5) {
    latexmk @opts -jobname=HEA_v7_review_400dpi "$draft/main_elsevier.tex" *> "$build/main-$i.console"
    if ($LASTEXITCODE) { throw "Main build failed; see main-$i.console" }
    latexmk @opts -jobname=HEA_v7_SI_400dpi "$draft/supplementary_information.tex" *> "$build/si-$i.console"
    if ($LASTEXITCODE) { throw "SI build failed; see si-$i.console" }
    if ($i -ge 2 -and -not (Select-String -Quiet -Path "$build/HEA_v7_review_400dpi.log",
          "$build/HEA_v7_SI_400dpi.log" -Pattern 'undefined|Rerun to get|Package xr Warning')) {
        return
    }
}
throw 'Main/SI cross-references did not converge within five cycles.'
