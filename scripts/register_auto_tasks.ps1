# Registers the two unattended Bench Log jobs (user 2026-12-19). Re-run to update; it replaces them.
#   Bench Log - Weekly Article     Tuesdays 11:00
#   Bench Log - Monthly Research   every 4 weeks, Thursdays 11:00 (Task Scheduler's weekly trigger, interval 4)
# Both run only when the user is logged on (they need the user's Claude login) and catch up if PC1 was off.
$Repo = 'E:\CLAUDE\Business\Affiliate Marketing'
$Ps   = "$env:SystemRoot\System32\WindowsPowerShell\v1.0\powershell.exe"
$Set  = New-ScheduledTaskSettingsSet -StartWhenAvailable -ExecutionTimeLimit (New-TimeSpan -Hours 2) -MultipleInstances IgnoreNew

$jobs = @(
    @{ Name = 'Bench Log - Weekly Article'; Job = 'article';
       Trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Tuesday -At 11:00 },
    @{ Name = 'Bench Log - Monthly Research'; Job = 'research';
       Trigger = New-ScheduledTaskTrigger -Weekly -WeeksInterval 4 -DaysOfWeek Thursday -At 11:00 }
)
foreach ($j in $jobs) {
    $act = New-ScheduledTaskAction -Execute $Ps -WorkingDirectory $Repo `
        -Argument "-NoProfile -ExecutionPolicy Bypass -File `"$Repo\scripts\run_auto.ps1`" -Job $($j.Job)"
    Register-ScheduledTask -TaskName $j.Name -Action $act -Trigger $j.Trigger -Settings $Set -Force | Out-Null
    $i = Get-ScheduledTask -TaskName $j.Name | Get-ScheduledTaskInfo
    "{0}: next run {1}" -f $j.Name, $i.NextRunTime
}
