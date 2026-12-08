# Runs the every-3-days posting job: Claude reads the vault, writes one Substack post and a
# paste-ready ChatGPT prompt into outbox\substack\, then this script opens it in Notepad.
# Registered by scripts\register_scheduled_task.ps1. Safe to run by hand any time.
#
# Why this wrapper exists (2026-12-08): from 31 Oct every run died with "Invalid API key"
# because a user-level ANTHROPIC_API_KEY overrides the Claude subscription login, and nobody saw
# it because the task gave no sign either way. So: drop that variable for this process only,
# log everything, and always tell the user the outcome.

$ErrorActionPreference = 'Stop'
$Repo   = 'E:\CLAUDE\Business\Affiliate Marketing'
$Claude = "$env:USERPROFILE\.local\bin\claude.exe"
$Stamp  = Get-Date -Format 'yyyy-MM-dd_HHmm'
$LogDir = Join-Path $Repo 'logs'
$Log    = Join-Path $LogDir "posting_$Stamp.log"
$Result = Join-Path $Repo 'state\last_result.json'
New-Item -ItemType Directory -Force $LogDir, (Join-Path $Repo 'state'), (Join-Path $Repo 'outbox\substack') | Out-Null

function Show-Note([string]$Text) {
    $f = Join-Path $Repo 'outbox\substack\LAST_RUN_NOTE.txt'
    Set-Content -Path $f -Value $Text -Encoding utf8
    Start-Process notepad.exe $f
}

# Use the subscription login, not the stale API key. The normal CLI login expires and can't be
# refreshed headless (seen 2026-12-08), so prefer the long-lived token from `claude setup-token`,
# stored by the user as the user-level variable CLAUDE_CODE_OAUTH_TOKEN. Read it from the
# registry because Task Scheduler can hold an old copy of the environment until the next logon.
Remove-Item Env:ANTHROPIC_API_KEY -ErrorAction SilentlyContinue
$Tok = [Environment]::GetEnvironmentVariable('CLAUDE_CODE_OAUTH_TOKEN', 'User')
if ($Tok) { $env:CLAUDE_CODE_OAUTH_TOKEN = $Tok }
[Console]::OutputEncoding = [Text.UTF8Encoding]::new($false)
$OutputEncoding = [Text.UTF8Encoding]::new($false)

$Start  = Get-Date
$Prompt = Get-Content (Join-Path $Repo 'scripts\run_pipeline_prompt.md') -Raw -Encoding utf8
$Tools  = 'Read,Write,Edit,Glob,Grep,Bash(python:*),Bash(git:*),Bash(ls:*),Bash(cp:*),Bash(mkdir:*),Bash(date:*)'

Set-Location $Repo
"== start $Start" | Out-File $Log -Encoding utf8
$ErrorActionPreference = 'Continue'   # PS 5.1 turns native stderr into errors; don't die on them
try {
    $Prompt | & $Claude -p --model opus --permission-mode acceptEdits --allowedTools $Tools `
        --add-dir 'E:\CLAUDE\BRAIN MAIN' --add-dir 'E:\CLAUDE\Creative\Media\Purpleleaf Production\social\substack' 2>&1 |
        Out-File $Log -Append -Encoding utf8
    $Exit = $LASTEXITCODE
} catch {
    $_ | Out-File $Log -Append -Encoding utf8
    $Exit = -1
}
"== end $(Get-Date), exit $Exit" | Out-File $Log -Append -Encoding utf8

# Judge the run by the result file it had to write, not by the exit code.
$r = $null
if ((Test-Path $Result) -and ((Get-Item $Result).LastWriteTime -gt $Start)) {
    $r = Get-Content $Result -Raw -Encoding utf8 | ConvertFrom-Json
}

if ($null -eq $r) {
    Show-Note "Substack posting job FAILED on $(Get-Date -Format 'yyyy-MM-dd HH:mm'): it wrote no result (exit $Exit).`r`nLog: $Log`r`n`r`nLast lines:`r`n$((Get-Content $Log -Tail 15) -join "`r`n")"
} elseif ($r.status -eq 'prompt-ready') {
    Start-Process notepad.exe (Join-Path $Repo 'outbox\substack\LATEST_CHATGPT_PROMPT.md')
} elseif ($r.status -eq 'no-news') {
    Show-Note "No Substack post this time ($(Get-Date -Format 'yyyy-MM-dd')): $($r.note)"
} else {
    Show-Note "Substack posting job FAILED on $(Get-Date -Format 'yyyy-MM-dd HH:mm'): $($r.note)`r`nLog: $Log"
}
