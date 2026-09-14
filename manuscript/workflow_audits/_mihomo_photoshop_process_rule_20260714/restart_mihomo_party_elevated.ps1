$ErrorActionPreference = 'Continue'
$partyExe = 'D:\Program Files\Mihomo Party\Mihomo Party.exe'

taskkill.exe /F /T /IM 'Mihomo Party.exe' | Out-Null
Start-Sleep -Seconds 2
taskkill.exe /F /IM 'mihomo.exe' | Out-Null
Start-Sleep -Seconds 1
Start-Process -FilePath $partyExe -WindowStyle Hidden
