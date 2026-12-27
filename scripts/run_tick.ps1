<#
.SYNOPSIS
    MX Family Experience tick runner (Daily Newsroom / Weekly Full) for Windows Task Scheduler.
#>
[CmdletBinding()]
param(
    [string]$ProjectRoot = "",
    [ValidateSet("Daily","Weekly")]
    [string]$Mode = "Weekly",
    [string]$AgentCommand = "",
    [string]$PythonExe = "python",
    [switch]$PublishGhe,
    [string]$GheBranch = "main",
    [string]$GheRemote = "origin"
)

$ErrorActionPreference = "Stop"
if ([string]::IsNullOrWhiteSpace($ProjectRoot)) {
    $ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
    $ProjectRoot = Split-Path -Parent $ScriptDir
}

$LogFile = Join-Path $ProjectRoot "changelog\tick-runner.log"
$RegistryPath = Join-Path $ProjectRoot "sources\registry.yaml"
$ContractPath = Join-Path $ProjectRoot "watches\mx-family-experience.json"
$VerifiedJson = Join-Path $ProjectRoot "sources\verified.json"
$PromptPath = Join-Path $ProjectRoot "prompts\04-weekly-tick.md"

function Write-Log([string]$Message) {
    $ts = (Get-Date).ToString("yyyy-MM-dd HH:mm:ss zzz")
    $line = "[$ts] [$Mode] $Message"
    Write-Output $line
    New-Item -ItemType Directory -Force -Path (Split-Path -Parent $LogFile) | Out-Null
    Add-Content -Path $LogFile -Value $line -Encoding UTF8
}

Write-Log "=== Tick start (ProjectRoot=$ProjectRoot, Mode=$Mode) ==="

# 1. Pre-flight validation gate
& $PythonExe (Join-Path $ProjectRoot "scripts\verify_registry.py") $RegistryPath --exclude CN --jurisdictions "KR,US,EU,UK,LATAM,SEA,MENA" --contract $ContractPath
if ($LASTEXITCODE -ne 0) {
    Write-Log "ERROR: Pre-flight verify_registry.py failed (exit=$LASTEXITCODE). Aborting."
    exit 1
}

& $PythonExe (Join-Path $ProjectRoot "scripts\verify_watch_contract.py") $ContractPath --registry $RegistryPath
if ($LASTEXITCODE -ne 0) {
    Write-Log "ERROR: Pre-flight verify_watch_contract.py failed (exit=$LASTEXITCODE). Aborting."
    exit 1
}

# 2. Execute configured agent runner or stage prompt packet
$Today = (Get-Date).ToString("yyyy-MM-dd")
$ModeTag = $Mode.ToLower()
$ChangelogEntryPath = Join-Path $ProjectRoot "changelog\$Today-$ModeTag.md"
$ModeHeader = "실행 모드: $Mode (Daily=뉴스룸·보도자료만 수집 / Weekly=전체 소스 수집 및 관련 live/ 문서 백업·갱신 + changelog 기록)`r`n`r`n"

if ($AgentCommand -ne "") {
    Write-Log "Invoking AgentCommand: $AgentCommand"
    $PromptContent = $ModeHeader + (Get-Content -Path $PromptPath -Raw -Encoding UTF8)
    $PromptContent | & cmd.exe /c $AgentCommand
    if ($LASTEXITCODE -ne 0) {
        Write-Log "ERROR: AgentCommand exited with code $LASTEXITCODE."
        exit $LASTEXITCODE
    }
} else {
    $PendingDir = Join-Path $ProjectRoot "changelog\pending"
    New-Item -ItemType Directory -Force -Path $PendingDir | Out-Null
    $PacketPath = Join-Path $PendingDir "$Today-$ModeTag-tick-prompt.md"
    Set-Content -Path $PacketPath -Value ($ModeHeader + (Get-Content -Path $PromptPath -Raw -Encoding UTF8)) -Encoding UTF8
    Write-Log "No -AgentCommand configured. Staged prompt packet at: $PacketPath"
}

# 3. Post-flight verification gate (all live/*.md docs + today's changelog entry if generated)
$FilesToVerify = @()
Get-ChildItem -Path (Join-Path $ProjectRoot "live") -Filter "*.md" -File -ErrorAction SilentlyContinue | ForEach-Object {
    $FilesToVerify += $_.FullName
}
if (Test-Path $ChangelogEntryPath) { $FilesToVerify += $ChangelogEntryPath }

if ($FilesToVerify.Count -gt 0) {
    Write-Log ("Running verify_citations.py on " + $FilesToVerify.Count + " file(s)...")
    & $PythonExe (Join-Path $ProjectRoot "scripts\verify_citations.py") --han --excluded-regex "제외|excluded|/cn/|zh_cn" --verified-json $VerifiedJson @FilesToVerify
    if ($LASTEXITCODE -ne 0) {
        Write-Log "ERROR: verify_citations.py failed."
        exit 1
    }

    & $PythonExe (Join-Path $ProjectRoot "scripts\verify_watch_contract.py") $ContractPath --registry $RegistryPath
    if ($LASTEXITCODE -ne 0) {
        Write-Log "ERROR: Post-flight verify_watch_contract.py failed."
        exit 1
    }
}

# 4. Rebuild GitHub Enterprise Pages dashboard (docs/index.html)
Write-Log "Rebuilding docs/index.html via build_dashboard.py..."
& $PythonExe (Join-Path $ProjectRoot "scripts\build_dashboard.py") --project-root $ProjectRoot
if ($LASTEXITCODE -ne 0) {
    Write-Log "ERROR: build_dashboard.py failed."
    exit 1
}

# 5. Optional automatic commit & push to corporate GitHub Enterprise
if ($PublishGhe) {
    Write-Log "Running publish_ghe.ps1 (Remote=$GheRemote, Branch=$GheBranch)..."
    & (Join-Path $ProjectRoot "scripts\publish_ghe.ps1") `
        -ProjectRoot $ProjectRoot `
        -Mode $Mode `
        -Branch $GheBranch `
        -RemoteName $GheRemote `
        -PythonExe $PythonExe `
        -SkipVerify `
        -SkipBuild
    if ($LASTEXITCODE -ne 0) {
        Write-Log "ERROR: publish_ghe.ps1 failed (exit=$LASTEXITCODE)."
        exit $LASTEXITCODE
    }
}

Write-Log "=== Tick finished successfully ==="
exit 0
