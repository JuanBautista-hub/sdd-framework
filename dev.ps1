param(
    [string]$BackendPort = "8000",
    [string]$FrontendPort = "4200"
)

$pythonCmd = (Get-Command python -ErrorAction Stop).Source
$npmCmd = (Get-Command npm.cmd -ErrorAction Stop).Source
$backendArgs = @("-m", "uvicorn", "sdd_web:app", "--host", "127.0.0.1", "--port", $BackendPort, "--log-level", "warning", "--access-log", "false")
$frontendPath = Join-Path $PSScriptRoot "frontend"
$pidFile = Join-Path $PSScriptRoot "dev.pids.json"

function Stop-PidFile {
    param([string]$Path)
    if (-not (Test-Path -LiteralPath $Path)) {
        return
    }
    try {
        $previous = Get-Content -LiteralPath $Path -Raw | ConvertFrom-Json
        foreach ($pid in @($previous.backend, $previous.frontend)) {
            if ($pid) {
                try {
                    Stop-Process -Id $pid -Force -ErrorAction Stop
                    Write-Host "Stopped previous PID $pid"
                } catch {
                    Write-Host "Previous PID $pid was not running"
                }
            }
        }
    } catch {
        Write-Host "No previous PID file could be loaded"
    }
}

function Stop-ByName {
    param([string[]]$Names)
    foreach ($name in $Names) {
        Get-Process -Name $name -ErrorAction SilentlyContinue | ForEach-Object {
            try {
                Stop-Process -Id $_.Id -Force -ErrorAction Stop
                Write-Host "Stopped process $($_.Id) ($name)"
            } catch {
                Write-Host "Could not stop process $($_.Id) ($name)"
            }
        }
    }
}

function Stop-PortProcess {
    param([int]$Port)
    $connections = Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue
    foreach ($connection in $connections) {
        try {
            Stop-Process -Id $connection.OwningProcess -Force -ErrorAction Stop
            Write-Host "Stopped process $($connection.OwningProcess) on port $Port"
        } catch {
            Write-Host "Could not stop process $($connection.OwningProcess) on port $Port"
        }
    }
}

Stop-PortProcess -Port ([int]$BackendPort)
Stop-PortProcess -Port ([int]$FrontendPort)
Stop-PidFile -Path $pidFile
Stop-ByName -Names @("python", "node")

$backend = Start-Process -FilePath $pythonCmd -ArgumentList $backendArgs -PassThru -WindowStyle Normal
$frontend = Start-Process -FilePath $npmCmd -ArgumentList @("start", "--", "--port", $FrontendPort) -WorkingDirectory $frontendPath -PassThru -WindowStyle Normal

@{
    backend = $backend.Id
    frontend = $frontend.Id
} | ConvertTo-Json | Set-Content -LiteralPath $pidFile -Encoding UTF8

Write-Host "Backend PID: $($backend.Id)"
Write-Host "Frontend PID: $($frontend.Id)"
for ($i = 0; $i -lt 60; $i++) {
    try {
        Invoke-WebRequest -Uri "http://127.0.0.1:$BackendPort/.well-known/appspecific/com.chrome.devtools.json" -UseBasicParsing -TimeoutSec 2 | Out-Null
        break
    } catch {
        Start-Sleep -Seconds 1
    }
}

for ($i = 0; $i -lt 60; $i++) {
    try {
        Invoke-WebRequest -Uri "http://127.0.0.1:$FrontendPort" -UseBasicParsing -TimeoutSec 2 | Out-Null
        break
    } catch {
        Start-Sleep -Seconds 1
    }
}
Start-Process "http://127.0.0.1:$FrontendPort"
