# BI OBRAS - Frontend Starter (PowerShell)
# Ejecutar como: powershell -ExecutionPolicy Bypass -File START_FRONTEND.ps1

Write-Host ""
Write-Host "════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "  BI OBRAS - Frontend (React)" -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""

cd "$PSScriptRoot/frontend"

# Verificar node_modules
if (!(Test-Path "node_modules")) {
    Write-Host "📥 Instalando dependências npm..." -ForegroundColor Yellow
    Write-Host ""
    npm install
    Write-Host ""
}

Write-Host ""
Write-Host "════════════════════════════════════════════════════════" -ForegroundColor Green
Write-Host "  ✓ Iniciando servidor React" -ForegroundColor Green
Write-Host "════════════════════════════════════════════════════════" -ForegroundColor Green
Write-Host ""
Write-Host "  🌐 Frontend: http://localhost:3000" -ForegroundColor Cyan
Write-Host "  ⏳ Aguarde a compilação (30-60 segundos)..." -ForegroundColor Yellow
Write-Host ""

npm start
