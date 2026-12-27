<#
.SYNOPSIS
    Verify pipeline outputs, rebuild docs/index.html, and commit/push changes to GitHub Enterprise (GHE).
.DESCRIPTION
    Relies on existing SSH key or Windows Credential Manager for GHE authentication.
    Never stores or accepts hardcoded tokens/credentials in repository files.
.EXAMPLE
    powershell -ExecutionPolicy Bypass -File scripts/publish_ghe.ps1 -DryRun
.EXAMPLE
    powershell -ExecutionPolicy Bypass -File scripts/publish_ghe.ps1 -RemoteUrl "https://ghe.example.com/org/mx-family-experience.git" -Mode Manual
#>
[CmdletBinding()]
param(
    [string]$ProjectRoot = "",
    [ValidateSet("Daily","Weekly","Manual")]
    [string]$Mode = "Manual",
    [string]$Branch = "main",
    [string]$RemoteName = "origin",
    [string]$RemoteUrl = "",
    [string]$CommitMessage = "",
    [string]$PythonExe = "python",
    [switch]$SkipVerify,
    [switch]$SkipBuild,
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"
if ([string]::IsNullOrWhiteSpace($ProjectRoot)) {
    $ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
    $ProjectRoot = Split-Path -Parent $ScriptDir
}

$RegistryPath = Join-Path $ProjectRoot "sources\registry.yaml"
$ContractPath = Join-Path $ProjectRoot "watches\mx-family-experience.json"
$VerifiedJson = Join-Path $ProjectRoot "sources\verified.json"

function Write-Info([string]$Msg) {
    $ts = (Get-Date).ToString("yyyy-MM-dd HH:mm:ss")
    Write-Output "[$ts] [publish_ghe] $Msg"
}

Write-Info "Start (ProjectRoot=$ProjectRoot, Mode=$Mode, Branch=$Branch, DryRun=$DryRun)"

# 1. Machine verification gates
if (-not $SkipVerify) {
    Write-Info "Running verify_registry.py..."
    & $PythonExe (Join-Path $ProjectRoot "scripts\verify_registry.py") $RegistryPath --exclude CN --jurisdictions "KR,US,EU,UK,LATAM,SEA,MENA" --contract $ContractPath
    if ($LASTEXITCODE -ne 0) {
        Write-Error "verify_registry.py failed (exit=$LASTEXITCODE). Publish aborted."
        exit 1
    }

    Write-Info "Running verify_watch_contract.py..."
    & $PythonExe (Join-Path $ProjectRoot "scripts\verify_watch_contract.py") $ContractPath --registry $RegistryPath
    if ($LASTEXITCODE -ne 0) {
        Write-Error "verify_watch_contract.py failed (exit=$LASTEXITCODE). Publish aborted."
        exit 1
    }

    $FilesToVerify = @()
    Get-ChildItem -Path (Join-Path $ProjectRoot "live") -Filter "*.md" -File | ForEach-Object { $FilesToVerify += $_.FullName }
    Get-ChildItem -Path (Join-Path $ProjectRoot "changelog") -Filter "20*.md" -File | ForEach-Object { $FilesToVerify += $_.FullName }

    if ($FilesToVerify.Count -gt 0) {
        Write-Info ("Running verify_citations.py on " + $FilesToVerify.Count + " file(s)...")
        & $PythonExe (Join-Path $ProjectRoot "scripts\verify_citations.py") --han --excluded-regex "제외|excluded|/cn/|zh_cn" --verified-json $VerifiedJson @FilesToVerify
        if ($LASTEXITCODE -ne 0) {
            Write-Error "verify_citations.py failed (exit=$LASTEXITCODE). Publish aborted."
            exit 1
        }
    }
}

# 2. Rebuild docs/index.html for GitHub Enterprise Pages
if (-not $SkipBuild) {
    Write-Info "Building docs/index.html..."
    & $PythonExe (Join-Path $ProjectRoot "scripts\build_dashboard.py") --project-root $ProjectRoot
    if ($LASTEXITCODE -ne 0) {
        Write-Error "build_dashboard.py failed (exit=$LASTEXITCODE). Publish aborted."
        exit 1
    }
}

# 3. Git repository check
$GitDir = Join-Path $ProjectRoot ".git"
if (-not (Test-Path $GitDir)) {
    if ($DryRun) {
        Write-Info "[DryRun] Local .git not found yet. Would run: git init -b $Branch"
        Write-Info "[DryRun] Verification and dashboard build succeeded. Exiting DryRun."
        exit 0
    }
    Write-Info "Initializing local git repository on branch '$Branch'..."
    & git -C $ProjectRoot init -b $Branch
    if ($LASTEXITCODE -ne 0) {
        Write-Error "git init failed."
        exit 1
    }
}

# 4. Configure remote URL if explicitly provided
$ExistingRemotes = (& git -C $ProjectRoot remote) 2>$null
$HasRemote = ($ExistingRemotes -contains $RemoteName)
if (-not [string]::IsNullOrWhiteSpace($RemoteUrl)) {
    if ($DryRun) {
        Write-Info "[DryRun] Would configure remote '$RemoteName' -> $RemoteUrl"
    } elseif ($HasRemote) {
        & git -C $ProjectRoot remote set-url $RemoteName $RemoteUrl
    } else {
        & git -C $ProjectRoot remote add $RemoteName $RemoteUrl
        $HasRemote = $true
    }
}

# 5. Check for actual changes (silence rule: no empty commits)
$StatusLines = @(& git -C $ProjectRoot status --porcelain)
if ($StatusLines.Count -eq 0) {
    Write-Info "No file changes detected. Skipping commit and push."
    exit 0
}

$TimestampLabel = (Get-Date).ToString("yyyy-MM-dd HH:mm")
if ([string]::IsNullOrWhiteSpace($CommitMessage)) {
    $CommitMessage = "chore(intel): update live status & dashboard [$Mode, $TimestampLabel KST]"
}

$RemoteDisplay = if ($HasRemote) { (& git -C $ProjectRoot remote get-url $RemoteName) } else { "(not configured)" }

if ($DryRun) {
    Write-Info "[DryRun] Pending changes ($($StatusLines.Count) item(s)):"
    foreach ($line in $StatusLines) {
        Write-Output "  $line"
    }
    Write-Info "[DryRun] Commit message: $CommitMessage"
    Write-Info "[DryRun] Target remote:  $RemoteName -> $RemoteDisplay (branch: $Branch)"
    Write-Info "[DryRun] No git commit or push performed."
    exit 0
}

# 6. Stage, commit, and push
Write-Info "Staging $($StatusLines.Count) changed path(s)..."
& git -C $ProjectRoot add -A
if ($LASTEXITCODE -ne 0) {
    Write-Error "git add failed."
    exit 1
}

Write-Info "Committing: $CommitMessage"
& git -C $ProjectRoot commit -m $CommitMessage
if ($LASTEXITCODE -ne 0) {
    Write-Error "git commit failed. Check git user.name / user.email configuration."
    exit 1
}

if ($HasRemote) {
    Write-Info "Pushing to $RemoteName/$Branch ($RemoteDisplay)..."
    & git -C $ProjectRoot push -u $RemoteName $Branch
    if ($LASTEXITCODE -ne 0) {
        Write-Error "git push failed (exit=$LASTEXITCODE). Check corporate GHE auth (SSH key or Credential Manager)."
        exit 1
    }
    Write-Info "Successfully pushed to $RemoteName/$Branch."
} else {
    Write-Info "Committed locally on branch '$Branch'. Remote '$RemoteName' is not configured yet."
    Write-Info "To connect your corporate GHE repository, run:"
    Write-Info "  git -C `"$ProjectRoot`" remote add $RemoteName <YOUR_GHE_REPO_URL>"
    Write-Info "  git -C `"$ProjectRoot`" push -u $RemoteName $Branch"
}

exit 0
