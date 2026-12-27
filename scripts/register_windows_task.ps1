<#
.SYNOPSIS
    Register (or unregister) Daily Newsroom + Weekly Full tasks for MX Family Experience in Windows Task Scheduler.
.EXAMPLE
    powershell -ExecutionPolicy Bypass -File scripts/register_windows_task.ps1 -DryRun
.EXAMPLE
    powershell -ExecutionPolicy Bypass -File scripts/register_windows_task.ps1
.EXAMPLE
    powershell -ExecutionPolicy Bypass -File scripts/register_windows_task.ps1 -AgentCommand "agy run" -PublishGhe
.EXAMPLE
    powershell -ExecutionPolicy Bypass -File scripts/register_windows_task.ps1 -Unregister
#>
[CmdletBinding()]
param(
    [string]$TaskPrefix = "MX-Family-Experience",
    [string]$ProjectRoot = "",
    [ValidateSet("All","Daily","Weekly")]
    [string]$Mode = "All",
    [string]$DailyTime = "09:00",
    [string]$WeeklyTime = "09:00",
    [ValidateSet("Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday")]
    [string]$DayOfWeek = "Monday",
    [string]$AgentCommand = "",
    [switch]$PublishGhe,
    [string]$GheBranch = "main",
    [string]$GheRemote = "origin",
    [switch]$DryRun,
    [switch]$Unregister
)

$ErrorActionPreference = "Stop"
if ([string]::IsNullOrWhiteSpace($ProjectRoot)) {
    $ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
    $ProjectRoot = Split-Path -Parent $ScriptDir
}

$DailyTaskName = "$TaskPrefix-Daily-Newsroom"
$WeeklyTaskName = "$TaskPrefix-Weekly-Full"

if ($Unregister) {
    $targets = @()
    if ($Mode -eq "All" -or $Mode -eq "Daily") { $targets += $DailyTaskName }
    if ($Mode -eq "All" -or $Mode -eq "Weekly") { $targets += $WeeklyTaskName }
    foreach ($t in $targets) {
        if ($DryRun) {
            Write-Output "[DryRun] Would unregister scheduled task: $t"
        } else {
            Unregister-ScheduledTask -TaskName $t -Confirm:$false -ErrorAction SilentlyContinue
            Write-Output "Unregistered scheduled task (if existed): $t"
        }
    }
    exit 0
}

$RunnerScript = Join-Path $ProjectRoot "scripts\run_tick.ps1"
if (-not (Test-Path $RunnerScript)) {
    throw "Runner script not found: $RunnerScript"
}

function Register-OneTask([string]$Name, [string]$RunMode, [string]$ScheduleLabel, $TriggerObj, [string]$Desc) {
    $ArgList = "-NoProfile -ExecutionPolicy Bypass -File `"$RunnerScript`" -ProjectRoot `"$ProjectRoot`" -Mode $RunMode"
    if ($AgentCommand -ne "") {
        $Escaped = $AgentCommand.Replace('"', '\"')
        $ArgList = "$ArgList -AgentCommand `"$Escaped`""
    }
    if ($PublishGhe) {
        $ArgList = "$ArgList -PublishGhe -GheRemote `"$GheRemote`" -GheBranch `"$GheBranch`""
    }
    Write-Output "----------------------------------------"
    Write-Output "Task Name:   $Name"
    Write-Output "Schedule:    $ScheduleLabel"
    Write-Output "Executable:  powershell.exe"
    Write-Output "Arguments:   $ArgList"
    Write-Output "Working Dir: $ProjectRoot"

    if ($DryRun) {
        return
    }
    $Action = New-ScheduledTaskAction -Execute "powershell.exe" -Argument $ArgList -WorkingDirectory $ProjectRoot
    $Settings = New-ScheduledTaskSettingsSet `
        -AllowStartIfOnBatteries `
        -DontStopIfGoingOnBatteries `
        -StartWhenAvailable `
        -ExecutionTimeLimit (New-TimeSpan -Hours 2)

    Register-ScheduledTask `
        -TaskName $Name `
        -Action $Action `
        -Trigger $TriggerObj `
        -Settings $Settings `
        -Description $Desc `
        -Force | Out-Null
    Write-Output "Registered Windows Scheduled Task: $Name"
}

if ($Mode -eq "All" -or $Mode -eq "Daily") {
    $DailyTrigger = if ($DryRun) { $null } else { New-ScheduledTaskTrigger -Daily -At $DailyTime }
    Register-OneTask $DailyTaskName "Daily" "Daily at $DailyTime (Asia/Seoul) — newsroom sources (10)" $DailyTrigger "MX Family Experience daily newsroom sweep"
}

if ($Mode -eq "All" -or $Mode -eq "Weekly") {
    $WeeklyTrigger = if ($DryRun) { $null } else { New-ScheduledTaskTrigger -Weekly -DaysOfWeek $DayOfWeek -At $WeeklyTime }
    Register-OneTask $WeeklyTaskName "Weekly" "Every $DayOfWeek at $WeeklyTime (Asia/Seoul) — all sources (69) + live update + changelog" $WeeklyTrigger "MX Family Experience weekly full sweep"
}

if ($DryRun) {
    Write-Output "----------------------------------------"
    Write-Output "[DryRun] No changes applied. Re-run without -DryRun to register in Windows Task Scheduler."
}
