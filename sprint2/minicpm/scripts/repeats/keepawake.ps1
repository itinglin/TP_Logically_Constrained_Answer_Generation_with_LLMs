# Keeps Windows from idle-sleeping while this process runs (repeats agent). Ends after 12 hours or when stopped.
Add-Type -Namespace W -Name P2 -MemberDefinition '[System.Runtime.InteropServices.DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint f);'
$end = (Get-Date).AddHours(12)
while ((Get-Date) -lt $end) { [void][W.P2]::SetThreadExecutionState([uint32]2147483649); Start-Sleep -Seconds 30 }
