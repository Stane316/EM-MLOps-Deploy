#requires -Version 5.1
<#
.SYNOPSIS
    Collecte locale, en lecture seule, des informations techniques utiles à EM MLOps Deploy.
.DESCRIPTION
    N'installe rien, ne télécharge rien et ne nécessite pas d'élévation. N'inclut aucun secret,
    numéro de série ou nom de machine/compte dans le rapport. USERPROFILE est consulté uniquement
    en mémoire pour neutraliser les chemins personnels; sa valeur n'est pas écrite.
    Seul effet d'écriture : création d'un rapport JSON local.
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $false)]
    [string]$OutputPath
)

$ErrorActionPreference = 'Stop'
$script:CollectionWarnings = @()
$script:PythonCandidates = New-Object System.Collections.ArrayList

function Protect-Text {
    param([AllowNull()][string]$Value)

    if ([string]::IsNullOrWhiteSpace($Value)) { return $Value }
    $safe = $Value
    if (-not [string]::IsNullOrWhiteSpace($env:USERPROFILE)) {
        $safe = [regex]::Replace(
            $safe,
            [regex]::Escape($env:USERPROFILE),
            '%USERPROFILE%',
            [System.Text.RegularExpressions.RegexOptions]::IgnoreCase
        )
    }
    # Masque aussi les chemins utilisateurs Windows qui ne correspondent pas au profil courant.
    $safe = [regex]::Replace($safe, '(?i)([A-Z]:\\Users\\)[^\\]+', '$1%USER%')
    return $safe
}

function Add-PythonCandidate {
    param([AllowNull()][string]$CandidatePath)

    if ([string]::IsNullOrWhiteSpace($CandidatePath)) { return }
    $candidate = $CandidatePath.Trim().Trim('"')
    if ($candidate -match '(?i)\\Microsoft\\WindowsApps\\') { return }
    try { $candidate = [System.IO.Path]::GetFullPath($candidate) } catch { return }
    if (-not (Test-Path -LiteralPath $candidate -PathType Leaf)) { return }

    foreach ($known in $script:PythonCandidates) {
        if ([string]::Equals($known, $candidate, [System.StringComparison]::OrdinalIgnoreCase)) {
            return
        }
    }
    [void]$script:PythonCandidates.Add($candidate)
}

function Get-ApplicationPath {
    param([Parameter(Mandatory = $true)][string]$Name)

    $command = Get-Command -Name $Name -CommandType Application -ErrorAction SilentlyContinue |
        Select-Object -First 1
    if ($null -eq $command) { return $null }
    if (-not [string]::IsNullOrWhiteSpace($command.Source)) { return [string]$command.Source }
    if (-not [string]::IsNullOrWhiteSpace($command.Path)) { return [string]$command.Path }
    return $null
}

function Convert-CimArchitecture {
    param([AllowNull()][object]$Architecture)

    if ($null -eq $Architecture) { return 'inconnue' }
    switch ([int]$Architecture) {
        0  { return 'x86' }
        5  { return 'ARM' }
        9  { return 'x64' }
        12 { return 'ARM64' }
        default { return ('inconnue (code {0})' -f $Architecture) }
    }
}

function Get-ToolInfo {
    param(
        [Parameter(Mandatory = $true)][string]$Name,
        [Parameter(Mandatory = $true)][string[]]$Arguments
    )

    $path = Get-ApplicationPath -Name $Name
    if ([string]::IsNullOrWhiteSpace($path)) {
        return [pscustomobject]@{ available = $false; version_output = @() }
    }
    try {
        $lines = @(& $path @Arguments 2>$null)
        $safeLines = @($lines | Where-Object { -not [string]::IsNullOrWhiteSpace([string]$_) } |
            Select-Object -First 3 | ForEach-Object { Protect-Text ([string]$_) })
        return [pscustomobject]@{
            available      = $true
            command_path   = Protect-Text $path
            version_output = $safeLines
        }
    }
    catch {
        return [pscustomobject]@{
            available      = $true
            command_path   = Protect-Text $path
            version_output = @('commande présente; lecture de version impossible')
        }
    }
}

# 1. Interpréteurs Python repérés par le lanceur Windows (s'il est présent).
$launcherPath = Get-ApplicationPath -Name 'py.exe'
$launcherReport = [ordered]@{ available = ($null -ne $launcherPath); listing = @() }
if (-not [string]::IsNullOrWhiteSpace($launcherPath)) {
    try {
        $launcherLines = @(& $launcherPath -0p 2>$null)
        $safeLauncherLines = @($launcherLines | Where-Object { -not [string]::IsNullOrWhiteSpace([string]$_) } |
            ForEach-Object { Protect-Text ([string]$_) })
        $launcherReport.listing = $safeLauncherLines
        foreach ($line in $launcherLines) {
            $lineText = [string]$line
            if ($lineText -match '(?i)([A-Z]:\\.*?\\python(?:w)?\.exe)\s*$') {
                Add-PythonCandidate -CandidatePath $Matches[1]
            }
        }
    }
    catch {
        $script:CollectionWarnings += 'Le lanceur Python a été repéré, mais sa liste de versions n’a pas pu être lue.'
    }
}

# 2. Interpréteurs visibles dans PATH (les alias Microsoft Store sont ignorés).
foreach ($name in @('python.exe', 'python3.exe')) {
    $commands = @(Get-Command -Name $name -CommandType Application -All -ErrorAction SilentlyContinue)
    foreach ($command in $commands) {
        if (-not [string]::IsNullOrWhiteSpace($command.Source)) {
            Add-PythonCandidate -CandidatePath ([string]$command.Source)
        }
        elseif (-not [string]::IsNullOrWhiteSpace($command.Path)) {
            Add-PythonCandidate -CandidatePath ([string]$command.Path)
        }
    }
}

# 3. Clés PEP 514 du registre Windows (lecture seule; aucun autre contenu du registre n'est lu).
$registryRoots = @(
    'HKCU:\Software\Python\PythonCore',
    'HKLM:\Software\Python\PythonCore',
    'HKLM:\Software\WOW6432Node\Python\PythonCore'
)
foreach ($root in $registryRoots) {
    if (-not (Test-Path -LiteralPath $root)) { continue }
    try {
        $versionKeys = @(Get-ChildItem -LiteralPath $root -ErrorAction SilentlyContinue)
        foreach ($versionKey in $versionKeys) {
            $installKey = Join-Path -Path $versionKey.PSPath -ChildPath 'InstallPath'
            if (-not (Test-Path -LiteralPath $installKey)) { continue }
            try {
                $install = Get-ItemProperty -LiteralPath $installKey -ErrorAction Stop
                $exePath = [string]$install.ExecutablePath
                if ([string]::IsNullOrWhiteSpace($exePath)) {
                    $installDirectory = [string]$install.'(default)'
                    if (-not [string]::IsNullOrWhiteSpace($installDirectory)) {
                        $exePath = Join-Path -Path $installDirectory -ChildPath 'python.exe'
                    }
                }
                Add-PythonCandidate -CandidatePath $exePath
            }
            catch { }
        }
    }
    catch { }
}

# Sonde limitée à l'interpréteur et à la bibliothèque standard. -I -S évite les paquets utilisateur,
# les variables PYTHON* et les fichiers site (.pth/sitecustomize); aucun paquet de projet n'est importé.
$pythonProbe = 'import json,sys,struct,platform,sysconfig; print(json.dumps({"version":platform.python_version(),"implementation":platform.python_implementation(),"bits":struct.calcsize("P")*8,"machine":platform.machine(),"free_threaded_build":str(sysconfig.get_config_var("Py_GIL_DISABLED") or "0")=="1","executable":sys.executable}))'
$pythonReports = @()
foreach ($exe in $script:PythonCandidates) {
    try {
        $raw = @(& $exe -I -S -c $pythonProbe 2>$null)
        if ($LASTEXITCODE -eq 0 -and $raw.Count -gt 0) {
            $probeResult = (($raw -join "`n").Trim() | ConvertFrom-Json -ErrorAction Stop)
            $pythonReports += [pscustomobject]@{
                version                = [string]$probeResult.version
                implementation         = [string]$probeResult.implementation
                bits                   = [int]$probeResult.bits
                machine                = [string]$probeResult.machine
                free_threaded_build    = [bool]$probeResult.free_threaded_build
                executable             = Protect-Text ([string]$probeResult.executable)
                probe_status           = 'ok'
            }
        }
        else {
            $pythonReports += [pscustomobject]@{
                executable   = Protect-Text $exe
                probe_status = 'interpréteur repéré; sonde standard limitée indisponible'
            }
        }
    }
    catch {
        $pythonReports += [pscustomobject]@{
            executable   = Protect-Text $exe
            probe_status = 'interpréteur repéré; sonde standard limitée indisponible'
        }
    }
}

# 4. Informations Windows, processeur, mémoire, GPU et volumes locaux/amovibles.
$windowsInfo = $null
$computerInfo = $null
$cpuInfo = @()
$memoryInfo = $null
$gpuInfo = @()
$diskInfo = @()

try {
    $os = Get-CimInstance -ClassName Win32_OperatingSystem -ErrorAction Stop
    $displayVersion = $null
    try {
        $currentVersion = Get-ItemProperty -LiteralPath 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion' -ErrorAction Stop
        $displayVersion = [string]$currentVersion.DisplayVersion
    }
    catch { }
    $windowsInfo = [ordered]@{
        name            = [string]$os.Caption
        version         = [string]$os.Version
        build           = [string]$os.BuildNumber
        architecture    = [string]$os.OSArchitecture
        display_version = $displayVersion
    }
    $availableGiB = $null
    if ($null -ne $os.FreePhysicalMemory) {
        $availableGiB = [math]::Round(([double]$os.FreePhysicalMemory * 1KB) / 1GB, 2)
    }
}
catch {
    $script:CollectionWarnings += 'Les informations Windows/mémoire n’ont pas toutes pu être lues via CIM.'
    $availableGiB = $null
}

try {
    $cs = Get-CimInstance -ClassName Win32_ComputerSystem -ErrorAction Stop
    $computerInfo = [ordered]@{
        manufacturer = [string]$cs.Manufacturer
        model        = [string]$cs.Model
    }
    $totalGiB = $null
    if ($null -ne $cs.TotalPhysicalMemory) {
        $totalGiB = [math]::Round(([double]$cs.TotalPhysicalMemory) / 1GB, 2)
    }
    $memoryInfo = [ordered]@{
        total_gib              = $totalGiB
        available_at_collection_gib = $availableGiB
    }
}
catch {
    $script:CollectionWarnings += 'La mémoire totale ou le modèle du PC n’ont pas pu être lus via CIM.'
    $memoryInfo = [ordered]@{
        total_gib                    = $null
        available_at_collection_gib = $availableGiB
    }
}

try {
    $processors = @(Get-CimInstance -ClassName Win32_Processor -ErrorAction Stop)
    foreach ($processor in $processors) {
        $cpuInfo += [pscustomobject]@{
            name                       = [string]$processor.Name
            architecture               = Convert-CimArchitecture $processor.Architecture
            cores                      = $processor.NumberOfCores
            logical_processors         = $processor.NumberOfLogicalProcessors
            max_clock_mhz_reported     = $processor.MaxClockSpeed
        }
    }
}
catch {
    $script:CollectionWarnings += 'Les informations processeur n’ont pas pu être lues via CIM.'
}

try {
    $controllers = @(Get-CimInstance -ClassName Win32_VideoController -ErrorAction Stop)
    foreach ($controller in $controllers) {
        $vramGiB = $null
        if ($null -ne $controller.AdapterRAM -and [double]$controller.AdapterRAM -gt 0) {
            $vramGiB = [math]::Round(([double]$controller.AdapterRAM) / 1GB, 2)
        }
        $gpuInfo += [pscustomobject]@{
            name                         = [string]$controller.Name
            video_processor              = [string]$controller.VideoProcessor
            adapter_memory_gib_reported = $vramGiB
            driver_version               = [string]$controller.DriverVersion
        }
    }
}
catch {
    $script:CollectionWarnings += 'Les informations GPU n’ont pas pu être lues via CIM.'
}

try {
    $volumes = @(Get-CimInstance -ClassName Win32_LogicalDisk -ErrorAction Stop |
        Where-Object { $_.DriveType -eq 2 -or $_.DriveType -eq 3 })
    foreach ($volume in $volumes) {
        $driveKind = if ($volume.DriveType -eq 2) { 'amovible' } else { 'fixe/local' }
        $totalDriveGiB = $null
        $freeDriveGiB = $null
        if ($null -ne $volume.Size) { $totalDriveGiB = [math]::Round(([double]$volume.Size) / 1GB, 2) }
        if ($null -ne $volume.FreeSpace) { $freeDriveGiB = [math]::Round(([double]$volume.FreeSpace) / 1GB, 2) }
        $diskInfo += [pscustomobject]@{
            drive       = [string]$volume.DeviceID
            kind        = $driveKind
            file_system = [string]$volume.FileSystem
            total_gib   = $totalDriveGiB
            free_gib    = $freeDriveGiB
        }
    }
}
catch {
    $script:CollectionWarnings += 'Les volumes locaux/amovibles n’ont pas pu être lus via CIM.'
}

# 5. Versions de Git et VS Code (si présentes); aucune configuration, aucun dépôt et aucune extension n'est lu.
$gitInfo = Get-ToolInfo -Name 'git.exe' -Arguments @('--version')
$codeInfo = Get-ToolInfo -Name 'code.cmd' -Arguments @('--version')
if (-not $codeInfo.available) {
    $codeInfo = Get-ToolInfo -Name 'code.exe' -Arguments @('--version')
}

# 6. Assemblage du rapport. Aucun nom de machine, compte, numéro de série, adresse réseau,
# variable d'environnement complète, secret, chemin de dépôt ou liste de paquets n'est collecté.
$report = [ordered]@{
    report_schema       = 'em-mlops-windows-diagnostic-v1'
    generated_local     = [DateTimeOffset]::Now.ToString('o')
    collection_scope    = 'Lecture locale des informations système. Aucune élévation, installation, modification de configuration, requête réseau ou lecture de code applicatif. Un seul rapport JSON est écrit.'
    privacy             = [ordered]@{
        computer_name_collected = $false
        username_included_in_report = $false
        serial_number_collected = $false
        secrets_collected       = $false
        personal_paths          = 'chemins de profil remplacés par %USERPROFILE% ou %USER%'
        package_inventory       = 'non collecté'
        repository_or_git_config = 'non collecté'
    }
    windows             = $windowsInfo
    hardware_model      = $computerInfo
    processors          = $cpuInfo
    memory              = $memoryInfo
    graphics_adapters   = $gpuInfo
    local_volumes       = $diskInfo
    python_interpreters = $pythonReports
    python_launcher     = $launcherReport
    powershell          = [ordered]@{
        version      = $PSVersionTable.PSVersion.ToString()
        edition      = [string]$PSVersionTable.PSEdition
        process_bits = [IntPtr]::Size * 8
    }
    git                = $gitInfo
    visual_studio_code = $codeInfo
    collection_notes   = @($script:CollectionWarnings)
}

if ([string]::IsNullOrWhiteSpace($OutputPath)) {
    $stamp = Get-Date -Format 'yyyyMMdd_HHmmss'
    $OutputPath = Join-Path -Path $PSScriptRoot -ChildPath ("EM_MLOPS_DIAGNOSTIC_{0}.json" -f $stamp)
}
$resolvedOutput = [System.IO.Path]::GetFullPath($OutputPath)
$outputDirectory = Split-Path -Path $resolvedOutput -Parent
if (-not (Test-Path -LiteralPath $outputDirectory -PathType Container)) {
    throw 'Le dossier de sortie n’existe pas. Choisissez un dossier déjà présent.'
}
if (Test-Path -LiteralPath $resolvedOutput) {
    throw 'Le fichier de sortie existe déjà; choisissez un autre nom. Aucun fichier existant n’a été remplacé.'
}

$json = $report | ConvertTo-Json -Depth 8
Set-Content -LiteralPath $resolvedOutput -Value $json -Encoding UTF8
Write-Host ('Rapport créé : {0}' -f (Protect-Text $resolvedOutput))
Write-Host 'Relisez le JSON avant de le transmettre; aucun secret ni identifiant personnel n’est censé y figurer.'
