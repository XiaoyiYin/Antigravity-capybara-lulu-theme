# Capybara Lulu Theme Installer for Windows (PowerShell 5.1 & 7+)
$ErrorActionPreference = 'Stop'

$RepoZipUrl = 'https://github.com/XiaoyiYin/Antigravity-capybara-lulu-theme/archive/refs/heads/main.zip'
$TargetDir  = Join-Path $env:USERPROFILE '.gemini\config\plugins\capybara-lulu-theme'

Write-Host 'Installing Capybara Lulu Theme for Antigravity...' -ForegroundColor Yellow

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
        Write-Host "Downloading latest release from GitHub..."
        Invoke-WebRequest -Uri $RepoZipUrl -OutFile $ZipPath -UseBasicParsing
        Expand-Archive -Path $ZipPath -DestinationPath $TempRoot -Force
        $Extracted = Get-ChildItem -Path $TempRoot -Directory | Where-Object { Test-Path (Join-Path $_.FullName 'plugin.json') } | Select-Object -First 1
        if (-not $Extracted) {
            throw 'Could not locate plugin.json inside the downloaded archive.'
        }
        $SourceDir = $Extracted.FullName
    }

    New-Item -ItemType Directory -Path $TargetDir -Force | Out-Null
    Copy-Item -Path (Join-Path $SourceDir 'plugin.json') -Destination $TargetDir -Force

    foreach ($Sub in @('themes', 'assets')) {
        $DstSub = Join-Path $TargetDir $Sub
        if (Test-Path $DstSub) {
            Remove-Item -Path $DstSub -Recurse -Force
        }
        Copy-Item -Path (Join-Path $SourceDir $Sub) -Destination $DstSub -Recurse -Force
    }

    Write-Host ''
    Write-Host "Done! Installed to: $TargetDir" -ForegroundColor Green
    Write-Host 'Next steps:'
    Write-Host '  1. Open (or restart) Antigravity.'
    Write-Host '  2. Go to Settings > Appearance > Preset (or Plugins > capybara-lulu-theme > Apply).'
    Write-Host '  3. Pick Light (Work / Sunny) or Dark (Rainy / Nightwork)!'
} finally {
    if ($TempRoot -and (Test-Path $TempRoot)) {
        Remove-Item -Path $TempRoot -Recurse -Force -ErrorAction SilentlyContinue
    }
}
