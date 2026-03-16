# start-venv.ps1
# Ativa o venv localizado em .venv no diretório do script.
# Execute este script via um processo que permita ExecutionPolicy Bypass

$venvActivate = Join-Path $PSScriptRoot ".venv\Scripts\Activate.ps1"
if (Test-Path $venvActivate) {
    & $venvActivate
    if ($?) {
        Write-Host "Virtual environment activated." -ForegroundColor Green
        Write-Host "Python:" (Get-Command python).Source
        Write-Host "dbt (module):"; python -m dbt --version
    } else {
        Write-Error "Falha ao executar o Activate.ps1"
    }
} else {
    Write-Error "Arquivo de ativação não encontrado: $venvActivate`nCrie o venv com: python -m venv .venv"
}
