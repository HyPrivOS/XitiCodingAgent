param(
    [switch]$Full,
    [switch]$WithStreaming,
    [string]$GatewayKey = "",
    [string]$Model = ""
)

$ErrorActionPreference = "Stop"
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Push-Location $scriptDir
try {
    $argsList = @("install.py")
    if ($Full) { $argsList += "--full" }
    if ($WithStreaming) { $argsList += "--with-streaming" }
    if ($GatewayKey) { $argsList += @("--gateway-key", $GatewayKey) }
    if ($Model) { $argsList += @("--model", $Model) }

    if (Get-Command py -ErrorAction SilentlyContinue) {
        & py @argsList
    } elseif (Get-Command python -ErrorAction SilentlyContinue) {
        & python @argsList
    } else {
        throw "Python 3.8+ is required. Install Python and retry."
    }

    $env:Path = [Environment]::GetEnvironmentVariable("Path", "Machine") + ";" + [Environment]::GetEnvironmentVariable("Path", "User")
    Write-Host "PATH refreshed for current PowerShell session. Run: xiti -h" -ForegroundColor Green
} finally {
    Pop-Location
}
