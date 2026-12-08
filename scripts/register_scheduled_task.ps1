# Registers "Bench Log - Activity Posting Automation": every 3 days at 10am, runs
# scripts\run_posting.ps1, which writes one Substack post + a ChatGPT posting prompt to
# outbox\substack\ and opens it in Notepad. It never publishes anything itself.
#
# History:
# - 2026-08-26: bare "claude.exe" was not found by Task Scheduler (0x80070002); absolute paths only.
# - 2026-12-08: rewritten. The task called claude.exe directly with the whole prompt inline and
#   --dangerously-skip-permissions; every run from 31 Oct failed on a stale user-level
#   ANTHROPIC_API_KEY and on `git pull` of the vault from pc2 (usually off), with no visible sign.
#   Now it calls the wrapper, which uses the subscription login, an explicit tool allowlist, a log
#   in logs\ and a Notepad note on every outcome.
#
# Re-register after a change (run in PowerShell):
#   & 'E:\CLAUDE\Business\Affiliate Marketing\scripts\register_scheduled_task.ps1'

$Name = 'Bench Log - Activity Posting Automation'
Unregister-ScheduledTask -TaskName $Name -Confirm:$false -ErrorAction SilentlyContinue

$Action = New-ScheduledTaskAction -Execute 'powershell.exe' `
    -Argument '-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File "E:\CLAUDE\Business\Affiliate Marketing\scripts\run_posting.ps1"' `
    -WorkingDirectory 'E:\CLAUDE\Business\Affiliate Marketing'

$Trigger  = New-ScheduledTaskTrigger -Daily -DaysInterval 3 -At 10am
# Catch up after the PC was off or asleep at 10am; stop a stuck run after 1 hour.
$Settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -ExecutionTimeLimit (New-TimeSpan -Hours 1)

Register-ScheduledTask -TaskName $Name -Action $Action -Trigger $Trigger -Settings $Settings `
    -Description 'Every 3 days at 10am: reads Main Brain activity, writes one Substack post plus a ChatGPT posting prompt to outbox\substack\ and opens it in Notepad. Never publishes.' `
    -RunLevel Limited
