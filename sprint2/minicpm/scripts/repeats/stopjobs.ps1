# stops only the processes of my jobs R1/R2 (wrapper scripts, drivers, per-case children)
$all = Get-CimInstance Win32_Process
$mine = $all | Where-Object { $_.CommandLine -match 'jobR[12]\.sh' -or $_.CommandLine -match 'run_repeat\.py (main|flawed)' -or ($_.Name -eq 'python.exe' -and $_.CommandLine -match 'output-dir .*x8_repeat_') }
foreach ($p in $mine) { "stopping $($p.ProcessId) $($p.Name)"; Stop-Process -Id $p.ProcessId -Force -ErrorAction SilentlyContinue }
