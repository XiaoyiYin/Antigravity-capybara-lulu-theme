# Capybara Lulu Theme Installer for Windows (PowerShell 5.1 & 7+)
$ErrorActionPreference = 'Stop'

$RepoZipUrl = 'https://github.com/XiaoyiYin/Antigravity-capybara-lulu-theme/archive/refs/heads/main.zip'
$TargetDir  = Join-Path $env:USERPROFILE '.gemini\config\plugins\capybara-lulu-theme'

function Get-InstalledVersion {
    param([string]$ManifestPath)
    if (Test-Path $ManifestPath) {
        try {
            $json = Get-Content -Path $ManifestPath -Raw -Encoding UTF8 | ConvertFrom-Json
            if ($json.version) {
                return [string]$json.version
            }
        } catch {
            return $null
        }
    }
    return $null
}

$OldVersion = Get-InstalledVersion -ManifestPath (Join-Path $TargetDir 'plugin.json')
if ($OldVersion) {
    Write-Host "Upgrading v$OldVersion -> v5.1.1 ..." -ForegroundColor Yellow
} else {
    Write-Host 'Installing Capybara Lulu Theme v5.1.1 for Antigravity...' -ForegroundColor Yellow
}

$SourceDir = $null
$TempRoot  = $null

try {
    if ($PSScriptRoot -and (Test-Path (Join-Path $PSScriptRoot 'plugin.json')) -and (Test-Path (Join-Path $PSScriptRoot 'themes'))) {
        $SourceDir = $PSScriptRoot
        Write-Host "Using local package: $SourceDir"
    } else {
        $TempRoot = Join-Path ([System.IO.Path]::GetTempPath()) ('capybara-lulu-' + [Guid]::NewGuid().ToString('N'))
        New-Item -ItemType Directory -Path $TempRoot -Force | Out-Null
        $ZipPath = Join-Path $TempRoot 'theme.zip'

        $MaxAttempts = 3
        $RetryDelays = @(2, 4)
        $Downloaded  = $false

        for ($Attempt = 1; $Attempt -le $MaxAttempts; $Attempt++) {
            try {
                Write-Host "Downloading latest release from GitHub (attempt $Attempt/$MaxAttempts)..."
                Invoke-WebRequest -Uri $RepoZipUrl -OutFile $ZipPath -UseBasicParsing
                $Downloaded = $true
                break
            } catch {
                if ($Attempt -ge $MaxAttempts) {
                    throw "Failed to download archive after $MaxAttempts attempts: $($_.Exception.Message)"
                }
                $Delay = $RetryDelays[$Attempt - 1]
                Write-Host "Download failed, retrying in ${Delay}s..." -ForegroundColor DarkYellow
                Start-Sleep -Seconds $Delay
            }
        }

        if (-not $Downloaded) {
            throw 'Download did not complete.'
        }

        Expand-Archive -Path $ZipPath -DestinationPath $TempRoot -Force
        $Extracted = Get-ChildItem -Path $TempRoot -Directory | Where-Object { Test-Path (Join-Path $_.FullName 'plugin.json') } | Select-Object -First 1
        if (-not $Extracted) {
            throw 'Could not locate plugin.json inside the downloaded archive.'
        }
        $SourceDir = $Extracted.FullName
    }

    $NewVersion = Get-InstalledVersion -ManifestPath (Join-Path $SourceDir 'plugin.json')
    if (-not $NewVersion) {
        $NewVersion = '5.1.1'
    }

    New-Item -ItemType Directory -Path $TargetDir -Force | Out-Null
    Copy-Item -Path (Join-Path $SourceDir 'plugin.json') -Destination (Join-Path $TargetDir 'plugin.json') -Force

    foreach ($Sub in @('themes', 'assets')) {
        $DstSub = Join-Path $TargetDir $Sub
        if (Test-Path $DstSub) {
            Remove-Item -Path $DstSub -Recurse -Force
        }
        Copy-Item -Path (Join-Path $SourceDir $Sub) -Destination $DstSub -Recurse -Force
    }

    Write-Host ''
    if ($OldVersion) {
        Write-Host "Upgrade complete: v$OldVersion -> v$NewVersion" -ForegroundColor Green
    } else {
        Write-Host "Done! Installed v$NewVersion to: $TargetDir" -ForegroundColor Green
    }
    Write-Host 'Next steps:'
    Write-Host '  1. Open (or restart) Antigravity.'
    Write-Host '  2. Go to Settings > Appearance > Preset (or Plugins > capybara-lulu-theme > Apply).'
    Write-Host '  3. Switch between the 2 native Light/Dark auto-paired presets:'
    Write-Host '     - Pair 1 (Work Daily): cream-paper Light / OLED caramel Dark'
    Write-Host '     - Pair 2 (Orange Time): warm-white sunny Light / amber lamp Dark'
} finally {
    if ($TempRoot -and (Test-Path $TempRoot)) {
        Remove-Item -Path $TempRoot -Recurse -Force -ErrorAction SilentlyContinue
    }
}
