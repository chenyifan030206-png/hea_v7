$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

$partyExe = 'D:\Program Files\Mihomo Party\Mihomo Party.exe'
$photoshopExe = 'D:\Program Files\PS2024\Adobe Photoshop 2024\Photoshop.exe'
$dataRoot = Join-Path $env:APPDATA 'mihomo-party'
$profileIndex = Join-Path $dataRoot 'profile.yaml'
$overrideIndex = Join-Path $dataRoot 'override.yaml'
$overrideDir = Join-Path $dataRoot 'override'
$workConfig = Join-Path $dataRoot 'work\config.yaml'
$overrideId = 'photoshop_process_reject_20260714'
$overrideFile = Join-Path $overrideDir ($overrideId + '.yaml')
$rule = 'PROCESS-NAME,Photoshop.exe,REJECT'
$utf8NoBom = New-Object System.Text.UTF8Encoding($false)

foreach ($required in @($partyExe, $photoshopExe, $profileIndex, $overrideIndex, $workConfig)) {
    if (-not (Test-Path -LiteralPath $required)) {
        throw "Required path not found: $required"
    }
}

$profileText = [System.IO.File]::ReadAllText($profileIndex)
$currentMatch = [regex]::Match($profileText, '(?m)^current:\s*(\S+)\s*$')
if (-not $currentMatch.Success) {
    throw 'Could not determine the active Mihomo Party profile.'
}
$currentProfile = $currentMatch.Groups[1].Value

$timestamp = Get-Date -Format 'yyyyMMdd_HHmmss'
Copy-Item -LiteralPath $profileIndex -Destination ($profileIndex + '.bak_' + $timestamp) -Force
Copy-Item -LiteralPath $overrideIndex -Destination ($overrideIndex + '.bak_' + $timestamp) -Force

$overrideContent = "+rules:`r`n  - '$rule'`r`n"
[System.IO.File]::WriteAllText($overrideFile, $overrideContent, $utf8NoBom)

$overrideText = [System.IO.File]::ReadAllText($overrideIndex)
if ($overrideText -notmatch "(?m)^\s*-\s+id:\s*$([regex]::Escape($overrideId))\s*$") {
    $epochMs = [DateTimeOffset]::Now.ToUnixTimeMilliseconds()
    $itemText = @"
  - id: $overrideId
    type: local
    ext: yaml
    name: Photoshop process reject
    updated: $epochMs
    global: false
"@
    if ($overrideText -match '(?m)^items:\s*\[\]\s*$') {
        $overrideText = [regex]::Replace($overrideText, '(?m)^items:\s*\[\]\s*$', "items:`r`n" + $itemText.TrimEnd())
    } else {
        $overrideText = $overrideText.TrimEnd() + "`r`n" + $itemText.TrimEnd() + "`r`n"
    }
    [System.IO.File]::WriteAllText($overrideIndex, $overrideText.TrimEnd() + "`r`n", $utf8NoBom)
}

$profileText = [System.IO.File]::ReadAllText($profileIndex)
if ($profileText -notmatch "(?m)^\s+-\s*$([regex]::Escape($overrideId))\s*$") {
    $activeIdPattern = [regex]::Escape($currentProfile)
    $activeBlockPattern = "(?ms)(^\s{2}-\s+id:\s*$activeIdPattern\s*\r?\n.*?)(?=^\s{2}-\s+id:|^current:|\z)"
    $activeBlockMatch = [regex]::Match($profileText, $activeBlockPattern)
    if (-not $activeBlockMatch.Success) {
        throw "Could not locate active profile block: $currentProfile"
    }
    $activeBlock = $activeBlockMatch.Groups[1].Value
    if ($activeBlock -match '(?m)^\s{4}override:\s*\[\]\s*$') {
        $updatedBlock = [regex]::Replace(
            $activeBlock,
            '(?m)^\s{4}override:\s*\[\]\s*$',
            "    override:`r`n      - $overrideId"
        )
    } elseif ($activeBlock -match '(?m)^\s{4}override:\s*$') {
        $updatedBlock = [regex]::Replace(
            $activeBlock,
            '(?m)^(\s{4}override:\s*)$',
            "`$1`r`n      - $overrideId",
            1
        )
    } else {
        throw 'The active profile has an unsupported override field format.'
    }
    $profileText = $profileText.Remove($activeBlockMatch.Index, $activeBlockMatch.Length).Insert($activeBlockMatch.Index, $updatedBlock)
    [System.IO.File]::WriteAllText($profileIndex, $profileText, $utf8NoBom)
}

Get-Process | Where-Object { $_.ProcessName -eq 'Mihomo Party' -or $_.ProcessName -eq 'mihomo' } |
    Stop-Process -Force -ErrorAction SilentlyContinue
Start-Sleep -Seconds 2
Start-Process -FilePath $partyExe -WindowStyle Hidden

$loaded = $false
for ($i = 0; $i -lt 20; $i++) {
    Start-Sleep -Milliseconds 500
    if (Test-Path -LiteralPath $workConfig) {
        $runtimeText = [System.IO.File]::ReadAllText($workConfig)
        if ($runtimeText -match "(?m)^\s*-\s*$([regex]::Escape($rule))\s*$") {
            $loaded = $true
            break
        }
    }
}
if (-not $loaded) {
    throw 'The override was saved, but the generated runtime config did not show the Photoshop rule after restart.'
}

$runtimeText = [System.IO.File]::ReadAllText($workConfig)
$rulesMatch = [regex]::Match($runtimeText, '(?m)^rules:\s*\r?\n\s*-\s*([^\r\n]+)')
$firstRule = $rulesMatch.Groups[1].Value.Trim().Trim("'").Trim('"')
if (-not $rulesMatch.Success -or $firstRule -ne $rule) {
    throw 'The Photoshop rule exists but is not the first runtime rule.'
}

Write-Output "ACTIVE_PROFILE=$currentProfile"
Write-Output "OVERRIDE_ID=$overrideId"
Write-Output "RULE=$rule"
Write-Output 'RUNTIME_FIRST_RULE=PASS'
Write-Output 'RESTART_AND_LOAD=PASS'
