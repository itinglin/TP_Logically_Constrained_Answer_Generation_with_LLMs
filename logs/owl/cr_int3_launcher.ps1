# Runs logs/owl/cr_int3_one.sh (C+R on owl_free_1209_int, wordings pv1/pv2c/pv3b) for one model (-Model), or only waits for a running process (-WaitPid),
# and keeps Windows from idle-sleeping until it ends.
param([string]$Model = '', [int]$WaitPid = 0)
$repo = 'C:\Users\User\OneDrive\Desktop\S3\team project\TP_Logically_Constrained_Answer_Generation_with_LLMs'
Add-Type -Namespace Win -Name Power -MemberDefinition '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint f);'
[Win.Power]::SetThreadExecutionState([uint32]'0x80000001') | Out-Null   # ES_CONTINUOUS | ES_SYSTEM_REQUIRED
Set-Location $repo
$label = if ($Model) { "C+R int3: $Model" } else { "wait for PID $WaitPid" }
"$(Get-Date -Format 'MM-dd HH:mm') launcher PID $PID started ($label)" | Out-File -Append -Encoding utf8 logs\owl\launcher.log
if ($Model) {
    $env:MAKI_API_KEY = ((Get-Content (Join-Path $HOME '.maki_key') -Raw) -replace "[`r`n]", '')
    $env:PYTHONUTF8 = '1'
    $env:PYTHONIOENCODING = 'utf-8'
    & 'C:\Program Files\Git\bin\bash.exe' -c "bash logs/owl/cr_int3_one.sh $Model" | Out-Null
} elseif ($WaitPid) {
    Wait-Process -Id $WaitPid -ErrorAction SilentlyContinue
}
"$(Get-Date -Format 'MM-dd HH:mm') launcher PID $PID finished ($label)" | Out-File -Append -Encoding utf8 logs\owl\launcher.log
[Win.Power]::SetThreadExecutionState([uint32]'0x80000000') | Out-Null
