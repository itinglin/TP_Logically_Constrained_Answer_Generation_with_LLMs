# Waits until the launcher with PID -WaitPid has ended (the first three wordings of C on owl_free_1209_int),
# then runs logs/owl/c_int_rest_one.sh for -Model (wordings pv2a, pv2b, pv3a).
# Keeps Windows from idle-sleeping until it ends.
param([string]$Model, [int]$WaitPid = 0)
$repo = 'C:\Users\User\OneDrive\Desktop\S3\team project\TP_Logically_Constrained_Answer_Generation_with_LLMs'
Add-Type -Namespace Win -Name Power -MemberDefinition '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint f);'
[Win.Power]::SetThreadExecutionState([uint32]'0x80000001') | Out-Null   # ES_CONTINUOUS | ES_SYSTEM_REQUIRED
Set-Location $repo
"$(Get-Date -Format 'MM-dd HH:mm') launcher PID $PID started (C int rest: $Model, waits for PID $WaitPid)" | Out-File -Append -Encoding utf8 logs\owl\launcher.log
if ($WaitPid) { Wait-Process -Id $WaitPid -ErrorAction SilentlyContinue }
$env:MAKI_API_KEY = ((Get-Content (Join-Path $HOME '.maki_key') -Raw) -replace "[`r`n]", '')
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'
& 'C:\Program Files\Git\bin\bash.exe' -c "bash logs/owl/c_int_rest_one.sh $Model" | Out-Null
"$(Get-Date -Format 'MM-dd HH:mm') launcher PID $PID finished (C int rest: $Model)" | Out-File -Append -Encoding utf8 logs\owl\launcher.log
[Win.Power]::SetThreadExecutionState([uint32]'0x80000000') | Out-Null
