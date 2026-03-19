$psi = New-Object System.Diagnostics.ProcessStartInfo
$psi.FileName = "ssh"
$psi.Arguments = "-o StrictHostKeyChecking=no -R 80:localhost:3000 serveo.net"
$psi.RedirectStandardOutput = $true
$psi.RedirectStandardError = $true
$psi.UseShellExecute = $false
$psi.CreateNoWindow = $true

$process = [System.Diagnostics.Process]::Start($psi)

Start-Sleep -Seconds 15

$stdout = $process.StandardOutput.ReadToEnd()
$stderr = $process.StandardError.ReadToEnd()

$output = $stdout + $stderr
$output | Out-File -FilePath "e:\MDT\tunnel_result.txt" -Encoding UTF8

$process.Kill()

Write-Output "Done"
