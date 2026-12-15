# Gmail Offline v73 – instalace jako běžná aplikace Windows (bez nepodepsaného .exe)
# Spuštění: dvojklik na Instalovat.bat ve stejné složce
$ErrorActionPreference = "Stop"
$zdroj = Split-Path -Parent $MyInvocation.MyCommand.Path
$cil = Join-Path $env:LOCALAPPDATA "Programs\Gmail Offline"
function Krok($t) { Write-Host "`n=== $t ===" -ForegroundColor Cyan }

Krok "1/5 Hledám Python"
$exe = $null
foreach ($k in @("py -3", "python")) {
    try {
        $p = Invoke-Expression "$k -c `"import sys; print(sys.executable)`"" 2>$null
        if ($p -and (Test-Path $p) -and ($p -notmatch "WindowsApps")) { $exe = $p.Trim(); break }
    } catch {}
}
if (-not $exe) {
    Write-Host "Instaluji Python 3.12..."
    winget install -e --id Python.Python.3.12 --accept-package-agreements --accept-source-agreements
    $env:Path = [Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [Environment]::GetEnvironmentVariable("Path","User")
    $exe = (Invoke-Expression "py -3 -c `"import sys; print(sys.executable)`"").Trim()
}
$pythonw = Join-Path (Split-Path $exe) "pythonw.exe"
if (-not (Test-Path $pythonw)) { throw "Nenašel jsem pythonw.exe vedle $exe" }
& $exe -c "import tkinter" 2>$null
if ($LASTEXITCODE -ne 0) { throw "Tento Python nemá tkinter (okna). Nainstalujte Python z python.org nebo winget Python.Python.3.12." }
Write-Host "Python: $pythonw"
Write-Host "Doinstalovávám knihovnu Pillow (obrázky přes Ctrl+V, ikona u hodin a oznámení)..."
& $exe -m pip install --user --quiet --disable-pip-version-check pillow pystray 2>$null
if ($LASTEXITCODE -ne 0) { Write-Host "Pillow se nepodařilo nainstalovat – vkládání výstřižků nebude fungovat, zbytek programu ano." -ForegroundColor Yellow }

Krok "2/5 Kopíruji program"
# zavřít všechna běžící okna Gmail Offline (hlavní účet i další účty), jinak by dál běžela stará verze
try {
    Get-CimInstance Win32_Process -Filter "Name='pythonw.exe' OR Name='python.exe'" -ErrorAction Stop |
        Where-Object { $_.CommandLine -like "*gmail_klient*" } |
        ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }
    Start-Sleep -Seconds 1
} catch { Write-Host "Běžící okna se nepodařilo zavřít automaticky – zavřete je prosím ručně." -ForegroundColor Yellow }
New-Item -ItemType Directory -Force -Path $cil | Out-Null
Get-ChildItem $cil -Filter "gmail_klient_v*.py" -ErrorAction SilentlyContinue | Remove-Item -Force
Copy-Item (Join-Path $zdroj "gmail_klient_v73.py") (Join-Path $cil "gmail_klient.py") -Force
Copy-Item (Join-Path $zdroj "gmail_offline.ico") $cil -Force
Get-ChildItem $zdroj -Filter "gmail_offline_*.ico" -ErrorAction SilentlyContinue | Copy-Item -Destination $cil -Force
$ikona = Join-Path $cil "gmail_offline.ico"
$skript = Join-Path $cil "gmail_klient.py"

Krok "3/5 Zástupci na ploše a v nabídce Start"
$ws = New-Object -ComObject WScript.Shell
$start = Join-Path ([Environment]::GetFolderPath("Programs")) "Gmail Offline.lnk"
$plocha = Join-Path ([Environment]::GetFolderPath("Desktop")) "Gmail Offline.lnk"
foreach ($cesta in @($start, $plocha)) {
    $l = $ws.CreateShortcut($cesta)
    $l.TargetPath = $pythonw
    $l.Arguments = "`"$skript`""
    $l.WorkingDirectory = $cil
    $l.IconLocation = "$ikona,0"
    $l.Description = "Gmail Offline"
    $l.Save()
}
# starý zástupce z verze v01/v02
$stary = Join-Path ([Environment]::GetFolderPath("Desktop")) "Gmail Offline.lnk"

Krok "4/5 Registrace pro odkazy mailto: (klik na e-mail v prohlížeči)"
function Klic($cesta) { if (-not (Test-Path $cesta)) { New-Item -Path $cesta -Force | Out-Null } }
$cmd = "`"$pythonw`" `"$skript`" `"%1`""
$pt = "HKCU:\Software\Classes\GmailOffline.Url.mailto"
Klic $pt; Klic "$pt\DefaultIcon"; Klic "$pt\shell\open\command"
Set-ItemProperty -Path $pt -Name "(default)" -Value "URL:MailTo Protocol"
New-ItemProperty -Path $pt -Name "URL Protocol" -Value "" -Force | Out-Null
Set-ItemProperty -Path "$pt\DefaultIcon" -Name "(default)" -Value "$ikona,0"
Set-ItemProperty -Path "$pt\shell\open\command" -Name "(default)" -Value $cmd
Klic "$pt\Application"
Set-ItemProperty -Path "$pt\Application" -Name "ApplicationName" -Value "Gmail Offline"
Set-ItemProperty -Path "$pt\Application" -Name "ApplicationIcon" -Value "$ikona,0"
Set-ItemProperty -Path "$pt\Application" -Name "ApplicationCompany" -Value "Michal Opletal"
Set-ItemProperty -Path "$pt\shell\open" -Name "FriendlyAppName" -Value "Gmail Offline"
$cap = "HKCU:\Software\GmailOffline\Capabilities"
Klic $cap; Klic "$cap\URLAssociations"
Set-ItemProperty -Path $cap -Name "ApplicationName" -Value "Gmail Offline"
Set-ItemProperty -Path $cap -Name "ApplicationDescription" -Value "Poštovní program pro Gmail"
Set-ItemProperty -Path $cap -Name "ApplicationIcon" -Value "$ikona,0"
Set-ItemProperty -Path "$cap\URLAssociations" -Name "mailto" -Value "GmailOffline.Url.mailto"
Klic "HKCU:\Software\RegisteredApplications"
New-ItemProperty -Path "HKCU:\Software\RegisteredApplications" -Name "Gmail Offline" -Value "Software\GmailOffline\Capabilities" -Force | Out-Null

Krok "4b Pravé tlačítko na souboru a složce: Odeslat e-mailem (Gmail Offline)"
$prilohaCmd = "`"$pythonw`" `"$skript`" --attach `"%1`""
# hvězdička (*) je v PowerShellu zástupný znak – proto všude -LiteralPath
foreach ($typ in @("*", "Directory")) {
    $k = "HKCU:\Software\Classes\$typ\shell\GmailOffline"
    foreach ($cesta in @($k, "$k\command")) {
        if (-not (Test-Path -LiteralPath $cesta)) { New-Item -Path $cesta -Force | Out-Null }
    }
    Set-ItemProperty -LiteralPath $k -Name "(default)" -Value "Odeslat e-mailem (Gmail Offline)"
    New-ItemProperty -LiteralPath $k -Name "Icon" -Value "$ikona,0" -Force | Out-Null
    Set-ItemProperty -LiteralPath "$k\command" -Name "(default)" -Value $prilohaCmd
}
# Odeslat do → Gmail Offline (více souborů najednou do jedné zprávy)
$sendTo = Join-Path ([Environment]::GetFolderPath("SendTo")) "Gmail Offline.lnk"
$l = $ws.CreateShortcut($sendTo)
$l.TargetPath = $pythonw
$l.Arguments = "`"$skript`" --attach"
$l.WorkingDirectory = $cil
$l.IconLocation = "$ikona,0"
$l.Description = "Odeslat soubory e-mailem v Gmail Offline"
$l.Save()
Write-Host "Hotovo: pravé tlačítko -> (Zobrazit další možnosti) -> Odeslat e-mailem (Gmail Offline) / Odeslat do -> Gmail Offline"

Krok "5/5 Registrace v Nastavení → Aplikace"
$odin = Join-Path $cil "odinstalovat.ps1"
@"
`$ErrorActionPreference = 'SilentlyContinue'
Remove-Item '$start','$plocha','$sendTo' -Force
Remove-Item -LiteralPath 'HKCU:\Software\Classes\*\shell\GmailOffline' -Recurse -Force
Remove-Item -LiteralPath 'HKCU:\Software\Classes\Directory\shell\GmailOffline' -Recurse -Force
Remove-Item 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\GmailOffline' -Recurse -Force
Remove-Item 'HKCU:\Software\Classes\GmailOffline.Url.mailto' -Recurse -Force
Remove-Item 'HKCU:\Software\GmailOffline' -Recurse -Force
Remove-ItemProperty 'HKCU:\Software\RegisteredApplications' -Name 'Gmail Offline' -Force
Start-Sleep 1
Remove-Item '$cil' -Recurse -Force
Write-Host 'Gmail Offline byl odinstalován. Pošta a nastavení zůstaly v %APPDATA%\GmailOffline.'
"@ | Out-File -FilePath $odin -Encoding utf8
$klic = "HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\GmailOffline"
New-Item -Path $klic -Force | Out-Null
$hodnoty = @{
    DisplayName = "Gmail Offline"; DisplayVersion = "7.3 (v73)"; Publisher = "Michal Opletal"
    DisplayIcon = $ikona; InstallLocation = $cil; NoModify = 1; NoRepair = 1
    UninstallString = "powershell.exe -ExecutionPolicy Bypass -WindowStyle Hidden -File `"$odin`""
    InstallDate = (Get-Date -Format "yyyyMMdd")
}
foreach ($k in $hodnoty.Keys) { New-ItemProperty -Path $klic -Name $k -Value $hodnoty[$k] -Force | Out-Null }

Write-Host "`nHOTOVO – Gmail Offline je nainstalovaný (Start, plocha, Nastavení → Aplikace)." -ForegroundColor Green
Write-Host ""
Write-Host "Teď se otevře Nastavení Windows: u položky MAILTO zvolte 'Gmail Offline'." -ForegroundColor Cyan
Start-Process "ms-settings:defaultapps?registeredAppUser=Gmail Offline"
Read-Host "Stiskněte Enter pro spuštění programu"
Start-Process $pythonw -ArgumentList "`"$skript`"" -WorkingDirectory $cil
