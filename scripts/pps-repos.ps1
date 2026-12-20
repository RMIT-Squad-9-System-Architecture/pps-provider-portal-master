<#
.SYNOPSIS
  PowerShell entry point for pps-repos.sh: run one git or build command across every PP repo.

.DESCRIPTION
  Run with no arguments for a menu: pick a command, then (optionally) which repos.
  The menu comes back after each run; 0 or Enter on an empty line exits.
  Arguments still work for one-shot use: .\pps-repos.ps1 update --only pps-account-service

  Runs pps-repos.sh with Git Bash in this window, so the output stays on screen.
  Not WSL bash: the "bash" command in PowerShell is WSL, which sees different paths and git config.
#>

$ErrorActionPreference = 'Stop'

function Find-GitBash {
    $candidates = @()
    $git = Get-Command git -ErrorAction SilentlyContinue
    if ($git) {
        # ...\Git\cmd\git.exe or ...\Git\bin\git.exe -> ...\Git\bin\bash.exe
        $gitRoot = Split-Path (Split-Path $git.Source -Parent) -Parent
        $candidates += Join-Path $gitRoot 'bin\bash.exe'
    }
    $candidates += @(
        "$env:ProgramFiles\Git\bin\bash.exe",
        "${env:ProgramFiles(x86)}\Git\bin\bash.exe",
        "$env:LOCALAPPDATA\Programs\Git\bin\bash.exe"
    )
    foreach ($c in $candidates) {
        if ($c -and (Test-Path $c)) { return $c }
    }
    return $null
}

$bash = Find-GitBash
if (-not $bash) {
    Write-Host 'Git Bash not found. Install Git for Windows: https://git-scm.com/download/win' -ForegroundColor Red
    exit 2
}

# Git Bash accepts C:/path form; backslashes would be read as escapes.
$scriptPosix = (Join-Path $PSScriptRoot 'pps-repos.sh') -replace '\\', '/'

# One-shot mode: arguments given, pass them straight through.
# Bash is called inline (never captured) so its output and colours go straight to the console.
if ($args.Count -gt 0) {
    & $bash $scriptPosix @args
    exit $LASTEXITCODE
}

# ---------- Menu mode ----------
# Each run writes scripts\logs\<time>-<command>\ (summary.log + one log per repo).
$codebase = if ($env:PPS_CODEBASE) { $env:PPS_CODEBASE } else { Join-Path (Split-Path $PSScriptRoot -Parent) 'codebase' }
$logRoot = Join-Path $PSScriptRoot 'logs'

New-Item -ItemType Directory -Force -Path $logRoot | Out-Null
$menu = @(
    @{ Key = '1'; Cmd = 'list';     Text = 'list      show each repo and its current branch' },
    @{ Key = '2'; Cmd = 'update';   Text = 'update    fetch + pull the current branch' },
    @{ Key = '3'; Cmd = 'checkout'; Text = 'checkout  switch every repo to a branch (default: main)' },
    @{ Key = '4'; Cmd = 'check';    Text = 'check     Maven build, skip tests' },
    @{ Key = '5'; Cmd = 'test';     Text = 'test      run Maven tests' },
    @{ Key = '6'; Cmd = 'package';  Text = 'package   Maven build with tests' },
    @{ Key = '7'; Cmd = 'logs';     Text = 'logs      open the log folder (scripts\logs)' }
)

# Read the repo list from disk (same rule as pps-repos.sh): no bash run, no extra log folder.
function Get-RepoNames {
    if (-not (Test-Path $codebase)) { return @() }
    return @(Get-ChildItem -Path $codebase -Directory -Filter 'pps-*' |
        Where-Object { Test-Path (Join-Path $_.FullName '.git') } |
        Sort-Object Name | ForEach-Object { $_.Name })
}

function Read-OnlyRepos {
    $repos = Get-RepoNames
    if ($repos.Count -eq 0) { return '' }
    Write-Host ''
    Write-Host 'Pick repos (Enter = all):' -ForegroundColor Cyan
    for ($i = 0; $i -lt $repos.Count; $i++) {
        Write-Host ('  {0,2}) {1}' -f ($i + 1), $repos[$i])
    }
    $pick = Read-Host 'Repo numbers, comma separated (e.g. 1,3)'
    if ([string]::IsNullOrWhiteSpace($pick)) { return '' }
    $names = @()
    foreach ($p in ($pick -split '[,\s]+' | Where-Object { $_ })) {
        $n = 0
        if ([int]::TryParse($p, [ref]$n) -and $n -ge 1 -and $n -le $repos.Count) {
            $names += $repos[$n - 1]
        } else {
            Write-Host "  Ignored '$p': no such number" -ForegroundColor Yellow
        }
    }
    return ($names | Select-Object -Unique) -join ','
}

while ($true) {
    Write-Host ''
    Write-Host '=== PPS repos ===' -ForegroundColor Cyan
    foreach ($m in $menu) { Write-Host ("  {0}) {1}" -f $m.Key, $m.Text) }
    Write-Host '  0) exit'
    $choice = Read-Host 'Choose'
    if ([string]::IsNullOrWhiteSpace($choice) -or $choice -eq '0' -or $choice -eq 'q') { break }

    $item = $menu | Where-Object { $_.Key -eq $choice.Trim() } | Select-Object -First 1
    if (-not $item) { Write-Host "No such option '$choice'" -ForegroundColor Yellow; continue }

    if ($item.Cmd -eq 'logs') {
        New-Item -ItemType Directory -Force -Path $logRoot | Out-Null
        Invoke-Item $logRoot
        continue
    }

    $cmdArgs = @($item.Cmd)
    if ($item.Cmd -eq 'checkout') {
        $branch = Read-Host 'Branch name (Enter = main)'
        if ([string]::IsNullOrWhiteSpace($branch)) { $branch = 'main' }
        $cmdArgs += $branch.Trim()
    }
    $only = Read-OnlyRepos
    if ($only) { $cmdArgs += @('--only', $only) }

    Write-Host ''
    Write-Host ("> pps-repos.sh {0}" -f ($cmdArgs -join ' ')) -ForegroundColor DarkGray
    & $bash $scriptPosix @cmdArgs
    $code = $LASTEXITCODE
    if ($code -ne 0) { Write-Host "Done with failures (exit $code). Logs: scripts\logs\" -ForegroundColor Yellow }
}
