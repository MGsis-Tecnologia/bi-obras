# BI OBRAS - Backend Starter (PowerShell)
# Ejecutar como: powershell -ExecutionPolicy Bypass -File START_BACKEND.ps1

Write-Host ""
Write-Host "════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host "  BI OBRAS - Backend (FastAPI)" -ForegroundColor Cyan
Write-Host "════════════════════════════════════════════════════════" -ForegroundColor Cyan
Write-Host ""

# Verificar Python
Write-Host "🔍 Verificando Python..." -ForegroundColor Yellow
$pythonVersion = python --version 2>$null
if (!$pythonVersion) {
    Write-Host ""
    Write-Host "❌ Python não encontrado!" -ForegroundColor Red
    Write-Host ""
    Write-Host "   Instale de: https://www.python.org/downloads/" -ForegroundColor Yellow
    Write-Host "   Marque: 'Add Python to PATH'" -ForegroundColor Yellow
    Write-Host ""
    Read-Host "Pressione ENTER para sair"
    exit 1
}

Write-Host "✓ Python: $pythonVersion" -ForegroundColor Green
Write-Host ""

cd "$PSScriptRoot/backend"

# Criar venv se não existir
if (!(Test-Path "venv")) {
    Write-Host "📦 Criando Virtual Environment..." -ForegroundColor Yellow
    python -m venv venv
    Write-Host "✓ Venv criado" -ForegroundColor Green
    Write-Host ""
}

# Ativar venv
Write-Host "🔧 Ativando Virtual Environment..." -ForegroundColor Yellow
& "$PSScriptRoot/backend/venv/Scripts/Activate.ps1"
Write-Host "✓ Venv ativado" -ForegroundColor Green
Write-Host ""

# Instalar dependências se necessário
if (!(Test-Path "venv/Lib/site-packages/fastapi")) {
    Write-Host "📥 Instalando dependências Python..." -ForegroundColor Yellow
    Write-Host ""
    pip install -r requirements.txt -q
    Write-Host ""
    Write-Host "✓ Dependências instaladas" -ForegroundColor Green
    Write-Host ""
}

Write-Host "════════════════════════════════════════════════════════" -ForegroundColor Green
Write-Host "  ✓ Iniciando servidor FastAPI" -ForegroundColor Green
Write-Host "════════════════════════════════════════════════════════" -ForegroundColor Green
Write-Host ""
Write-Host "  🔗 Backend: http://localhost:8000" -ForegroundColor Cyan
Write-Host "  📚 Docs: http://localhost:8000/docs" -ForegroundColor Cyan
Write-Host "  ⏳ Servidor iniciando..." -ForegroundColor Yellow
Write-Host ""

python main.py
