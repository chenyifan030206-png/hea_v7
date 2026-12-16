param([Parameter(Mandatory=$true)][string]$ChineseLatex)
$ErrorActionPreference='Stop'
# Run from manuscript/latex. Copy the already validated derived assets by hash.
$d='drafts/english_final'
$b="$d/build"
$a="$d/assets"
$c='drafts/condensed_20261209'
$main='HEA_v7_english'
$si='HEA_v7_english_SI'
New-Item -ItemType Directory -Force $b,$a | Out-Null
foreach($pair in @(@('main','graphics_map_layout_v5.tex'),@('si','graphics_map.tex'))) {
    $map=Get-Content -Raw -LiteralPath (Join-Path $ChineseLatex "$c/assets_400dpi/$($pair[1])")
    $matches=[regex]::Matches($map,'\{(drafts/condensed_20261209/assets_400dpi/([^{}]+\.png))\}')
    if (!$matches.Count) {throw 'Empty source map'}
    foreach ($match in $matches) {
        $src=Join-Path $ChineseLatex $match.Groups[1].Value
        $dst=Join-Path $a $match.Groups[2].Value
        if (!(Test-Path -LiteralPath $dst) -or (Get-FileHash -LiteralPath $src).Hash -ne (Get-FileHash -LiteralPath $dst).Hash) {
            Copy-Item -LiteralPath $src -Destination $dst
        }
        $map=$map.Replace($match.Value,"{$a/$($match.Groups[2].Value)}")
    }
    [IO.File]::WriteAllText((Join-Path (Get-Location).Path "$a/map-$($pair[0]).tex"),$map)
}
$opt=@('-cd-','-xelatex','-interaction=nonstopmode','-file-line-error','-halt-on-error',"-outdir=$b")
foreach($i in 1..4) {
    latexmk @opt "-jobname=$main" "$d/main_elsevier.tex" *> "$b/main-$i.console"
    if ($LASTEXITCODE) { Get-Content "$b/main-$i.console" -Tail 22; throw 'Main build failed.' }
    latexmk @opt "-jobname=$si" "$d/supplementary_information.tex" *> "$b/si-$i.console"
    if ($LASTEXITCODE) { Get-Content "$b/si-$i.console" -Tail 22; throw 'SI build failed.' }
    if ($i -ge 2 -and -not (Select-String -Quiet -Path "$b/$main.log","$b/$si.log" -Pattern 'undefined|Rerun to get|Package xr Warning')) {break}
}
foreach ($job in @($main,$si)) {
    pdfinfo "$b/$job.pdf" > "$b/$job.info"
    pdfimages -list "$b/$job.pdf" > "$b/$job.images"
    pdftotext -enc UTF-8 -layout "$b/$job.pdf" "$b/$job.txt"
    pdftoppm -r 100 -jpeg "$b/$job.pdf" "$b/$job"
    if ($LASTEXITCODE) {throw 'Rendering failed.'}
}
