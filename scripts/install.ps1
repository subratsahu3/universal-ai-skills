<#
.SYNOPSIS
Install universal AI skills into a target project or register them globally for Antigravity.
#>
param(
    [string]$Target,
    [switch]$GlobalAntigravity,
    [switch]$IncludeClaude
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot
$SourceSkills = Join-Path $RepoRoot ".agents\skills"

if (-not $Target -and -not $GlobalAntigravity) {
    Write-Error "Specify -Target <project-path> and/or -GlobalAntigravity."
}

if ($Target) {
    if (-not (Test-Path $Target)) {
        New-Item -ItemType Directory -Path $Target -Force | Out-Null
    }
    $DestAgentsSkills = Join-Path $Target ".agents\skills"
    New-Item -ItemType Directory -Path $DestAgentsSkills -Force | Out-Null
    Copy-Item -Path (Join-Path $SourceSkills "*") -Destination $DestAgentsSkills -Recurse -Force

    if (-not (Test-Path (Join-Path $Target "AGENTS.md"))) {
        Copy-Item -Path (Join-Path $RepoRoot "AGENTS.md") -Destination (Join-Path $Target "AGENTS.md")
    }
    if ($IncludeClaude) {
        $DestClaudeSkills = Join-Path $Target ".claude\skills"
        New-Item -ItemType Directory -Path $DestClaudeSkills -Force | Out-Null
        Copy-Item -Path (Join-Path $SourceSkills "*") -Destination $DestClaudeSkills -Recurse -Force
        if (-not (Test-Path (Join-Path $Target "CLAUDE.md"))) {
            Copy-Item -Path (Join-Path $RepoRoot "CLAUDE.md") -Destination (Join-Path $Target "CLAUDE.md")
        }
    }
    Write-Host "Installed universal skills into $Target"
}

if ($GlobalAntigravity) {
    $ConfigDir = Join-Path $env:USERPROFILE ".gemini\config"
    $SkillsJsonPath = Join-Path $ConfigDir "skills.json"
    New-Item -ItemType Directory -Path $ConfigDir -Force | Out-Null

    $NormalizedPath = $SourceSkills -replace "\\", "/"
    if (Test-Path $SkillsJsonPath) {
        $Manifest = Get-Content -Raw $SkillsJsonPath | ConvertFrom-Json
    } else {
        $Manifest = [PSCustomObject]@{ entries = @() }
    }

    $Entries = @($Manifest.entries)
    $AlreadyPresent = $Entries | Where-Object { $_.path -eq $NormalizedPath }
    if (-not $AlreadyPresent) {
        $Entries += [PSCustomObject]@{ path = $NormalizedPath }
        $Manifest.entries = $Entries
        $Manifest | ConvertTo-Json -Depth 5 | Set-Content -Path $SkillsJsonPath -Encoding UTF8
    }
    Write-Host "Registered $NormalizedPath in $SkillsJsonPath"
}
