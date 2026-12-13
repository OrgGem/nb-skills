<#
.SYNOPSIS
  Link all skills from this nb-skills sub-repo into <ProjectRoot>\.agents\skills\*
  and (when present or requested) <ProjectRoot>\.claude\skills\* using Windows
  directory junctions (no administrator privileges required).
#>
param(
  [string]$ProjectRoot = "",
  [switch]$IncludeClaude = $true
)

$ErrorActionPreference = "Stop"
$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
if (-not $ProjectRoot) {
  # Default assumes sub-repo lives at <ProjectRoot>\.agents\nb-skills
  $parentDir = Split-Path -Parent $repoRoot
  if ((Split-Path -Leaf $parentDir) -eq ".agents") {
    $ProjectRoot = Split-Path -Parent $parentDir
  } else {
    $ProjectRoot = (Get-Location).Path
  }
}
$ProjectRoot = (Resolve-Path $ProjectRoot).Path
$skillsSrc = Join-Path $repoRoot "skills"
if (-not (Test-Path $skillsSrc)) {
  throw "Skills directory not found: $skillsSrc"
}

$targets = @(Join-Path $ProjectRoot ".agents\skills")
if ($IncludeClaude -or (Test-Path (Join-Path $ProjectRoot ".claude"))) {
  $targets += (Join-Path $ProjectRoot ".claude\skills")
}

$skillDirs = Get-ChildItem -Path $skillsSrc -Directory | Where-Object {
  Test-Path (Join-Path $_.FullName "SKILL.md")
}

foreach ($destBase in $targets) {
  if (-not (Test-Path $destBase)) {
    New-Item -ItemType Directory -Force -Path $destBase | Out-Null
  }
  foreach ($skill in $skillDirs) {
    $linkPath = Join-Path $destBase $skill.Name
    if (Test-Path $linkPath) {
      $item = Get-Item -LiteralPath $linkPath -Force
      if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) {
        cmd /c rmdir "$linkPath" | Out-Null
      } else {
        Remove-Item -LiteralPath $linkPath -Recurse -Force
      }
    }
    cmd /c mklink /J "$linkPath" "$($skill.FullName)" | Out-Null
    if ($LASTEXITCODE -ne 0) {
      throw "Failed to create junction: $linkPath -> $($skill.FullName)"
    }
    Write-Host "LINKED: $linkPath -> $($skill.FullName)"
  }
}
