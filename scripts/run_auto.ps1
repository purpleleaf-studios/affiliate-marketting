# Unattended Bench Log jobs (user 2026-12-19: run regularly without them). Written by Claude.
#   -Job article   weekly: write one measured article, gate it, publish it (scripts\run_article_prompt.md)
#   -Job research  monthly: affiliate/traction research, new topics (scripts\run_research_prompt.md)
# Registered by scripts\register_auto_tasks.ps1. Safe to run by hand. Pause all article runs by creating
# state\ARTICLES_PAUSED. Same login handling as run_posting.ps1 (subscription token, not the stale API key).
param([Parameter(Mandatory = $true)][ValidateSet('article', 'research')][string]$Job)

$ErrorActionPreference = 'Stop'
$Repo   = 'E:\CLAUDE\Business\Affiliate Marketing'
$Claude = "$env:USERPROFILE\.local\bin\claude.exe"
$Stamp  = Get-Date -Format 'yyyy-MM-dd_HHmm'
$Log    = Join-Path $Repo "logs\$($Job)_$Stamp.log"
$Result = Join-Path $Repo "state\$($Job)_result.json"
New-Item -ItemType Directory -Force (Join-Path $Repo 'logs'), (Join-Path $Repo 'state') | Out-Null

Remove-Item Env:ANTHROPIC_API_KEY -ErrorAction SilentlyContinue
$Tok = [Environment]::GetEnvironmentVariable('CLAUDE_CODE_OAUTH_TOKEN', 'User')
if ($Tok) { $env:CLAUDE_CODE_OAUTH_TOKEN = $Tok }
[Console]::OutputEncoding = [Text.UTF8Encoding]::new($false)
$OutputEncoding = [Text.UTF8Encoding]::new($false)

if ($Job -eq 'article') {
    # Opus: it writes public text and must judge what the sources really support.
    $Model = 'opus'
    $Tools = 'Read,Write,Edit,Glob,Grep,Bash(python:*),Bash(git:*),Bash(ls:*),Bash(mkdir:*),Bash(mv:*),Bash(date:*)'
    $Dirs  = @('E:\CLAUDE\BRAIN MAIN', 'E:\CLAUDE\Infra', 'E:\CLAUDE\Library')
} else {
    # Sonnet: bounded web research with a fixed report shape.
    $Model = 'sonnet'
    $Tools = 'Read,Write,Edit,Glob,Grep,WebSearch,WebFetch,Bash(git:*),Bash(ls:*),Bash(mkdir:*),Bash(date:*)'
    $Dirs  = @('E:\CLAUDE\BRAIN MAIN', 'E:\CLAUDE\Library', 'E:\CLAUDE\Infra')
}
$AddDirs = @(); foreach ($d in $Dirs) { $AddDirs += @('--add-dir', $d) }

$Start  = Get-Date
$Prompt = Get-Content (Join-Path $Repo "scripts\run_$($Job)_prompt.md") -Raw -Encoding utf8
Set-Location $Repo
"== start $Start ($Job, $Model)" | Out-File $Log -Encoding utf8
$ErrorActionPreference = 'Continue'
try {
    $Prompt | & $Claude -p --model $Model --permission-mode acceptEdits --allowedTools $Tools @AddDirs 2>&1 |
        Out-File $Log -Append -Encoding utf8
    $Exit = $LASTEXITCODE
} catch {
    $_ | Out-File $Log -Append -Encoding utf8
    $Exit = -1
}
"== end $(Get-Date), exit $Exit" | Out-File $Log -Append -Encoding utf8

# Judge the run by the result file, not the exit code. Only a broken run interrupts the user.
$r = $null
if ((Test-Path $Result) -and ((Get-Item $Result).LastWriteTime -gt $Start)) {
    $r = Get-Content $Result -Raw -Encoding utf8 | ConvertFrom-Json
}
if ($null -eq $r -or $r.status -eq 'failed') {
    $note = Join-Path $Repo "state\$($Job)_FAILED.txt"
    $why  = if ($null -eq $r) { "it wrote no result (exit $Exit)" } else { $r.note }
    Set-Content -Path $note -Encoding utf8 -Value ("Bench Log $Job job FAILED on $(Get-Date -Format 'yyyy-MM-dd HH:mm'): $why`r`nLog: $Log`r`n`r`nLast lines:`r`n" + ((Get-Content $Log -Tail 15) -join "`r`n"))
    Start-Process notepad.exe $note
    exit 1
}
exit 0
