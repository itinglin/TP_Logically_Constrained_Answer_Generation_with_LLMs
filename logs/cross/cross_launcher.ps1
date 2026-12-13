# Runs logs/cross/cross_one.sh for one arm (-Arm llm_shacl | owl_int) and keeps Windows from idle-sleeping until it ends.
param([string]$Arm)
$repo = 'C:\Users\User\OneDrive\Desktop\S3\team project\TP_Logically_Constrained_Answer_Generation_with_LLMs'
Add-Type -Namespace Win -Name Power -MemberDefinition '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint f);'
[Win.Power]::SetThreadExecutionState([uint32]'0x80000001') | Out-Null   # ES_CONTINUOUS | ES_SYSTEM_REQUIRED
Set-Location $repo
"$(Get-Date -Format 'MM-dd HH:mm') launcher PID $PID started (cross: $Arm)" | Out-File -Append -Encoding utf8 logs\cross\launcher.log
$env:MAKI_API_KEY = ((Get-Content (Join-Path $HOME '.maki_key') -Raw) -replace "[`r`n]", '')
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'
& 'C:\Program Files\Git\bin\bash.exe' -c "bash logs/cross/cross_one.sh $Arm" | Out-Null
"$(Get-Date -Format 'MM-dd HH:mm') launcher PID $PID finished (cross: $Arm)" | Out-File -Append -Encoding utf8 logs\cross\launcher.log
[Win.Power]::SetThreadExecutionState([uint32]'0x80000000') | Out-Null
