# Capybara Lulu Theme Uninstaller for Windows (PowerShell 5.1 & 7+)
$ErrorActionPreference = 'Stop'

$TargetDir = Join-Path $env:USERPROFILE '.gemini\config\plugins\capybara-lulu-theme'

Write-Host 'Uninstalling Capybara Lulu Theme for Antigravity...' -ForegroundColor Yellow

if (Test-Path $TargetDir) {
    Remove-Item -Path $TargetDir -Recurse -Force
    Write-Host "Removed plugin directory: $TargetDir" -ForegroundColor Green
} else {
    Write-Host "Plugin is not installed at: $TargetDir" -ForegroundColor DarkYellow
}

Write-Host ''
Write-Host 'Next steps:'
Write-Host '  1. Open (or restart) Antigravity.'
Write-Host '  2. Go to Settings > Appearance > Preset and select Default to restore the built-in theme.'
