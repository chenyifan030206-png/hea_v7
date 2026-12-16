param([Parameter(Mandatory=$true)][string]$ChineseLatex)
$ErrorActionPreference='Stop'
# Run from manuscript/latex. Reuse the verified 400 DPI assets; isolate all outputs.
$d='drafts/english_final'
$b="$d/build/semantic_review"
New-Item -ItemType Directory -Force $b | Out-Null
$recipe=Get-Content -Raw "$d/build.ps1"
& ([scriptblock]::Create($recipe.Replace('$b="$d/build"','$b="$d/build/semantic_review"'))) -ChineseLatex $ChineseLatex
