if (-not (Test-Path ".env")) {
    Copy-Item ".env.example" ".env"
    Write-Host "Archivo .env creado desde .env.example" -ForegroundColor Cyan
}

if (-not (Test-Path ".venv")) {
    python -m venv .venv
    Write-Host "Entorno virtual .venv creado" -ForegroundColor Cyan
}

.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\pip.exe install -r requirements.txt
Write-Host "Setup completado." -ForegroundColor Green