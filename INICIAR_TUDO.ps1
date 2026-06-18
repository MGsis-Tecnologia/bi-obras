# BI OBRAS - Script de Inicialização Automática
# Ejecutar como: powershell -ExecutionPolicy Bypass -File INICIAR_TUDO.ps1

Write-Host "╔════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║  BI OBRAS - Inicializador Automático                   ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host ""

# Verificações
Write-Host "📋 Verificando pré-requisitos..." -ForegroundColor Yellow
Write-Host ""

# Verificar Node.js
Write-Host "  ➤ Node.js: " -NoNewline
$nodeVersion = node --version 2>$null
if ($nodeVersion) {
    Write-Host "✓ $nodeVersion" -ForegroundColor Green
} else {
    Write-Host "✗ NÃO ENCONTRADO" -ForegroundColor Red
    Write-Host "    Instale de: https://nodejs.org/" -ForegroundColor Yellow
    exit 1
}

# Verificar npm
Write-Host "  ➤ npm: " -NoNewline
$npmVersion = npm --version 2>$null
if ($npmVersion) {
    Write-Host "✓ $npmVersion" -ForegroundColor Green
} else {
    Write-Host "✗ NÃO ENCONTRADO" -ForegroundColor Red
    exit 1
}

# Verificar Python
Write-Host "  ➤ Python: " -NoNewline
$pythonVersion = python --version 2>$null
if ($pythonVersion) {
    Write-Host "✓ $pythonVersion" -ForegroundColor Green
} else {
    Write-Host "✗ NÃO ENCONTRADO" -ForegroundColor Red
    Write-Host ""
    Write-Host "    ⚠️  Backend precisa de Python!" -ForegroundColor Yellow
    Write-Host "    Instale de: https://www.python.org/downloads/" -ForegroundColor Yellow
    Write-Host "    Marque 'Add Python to PATH'" -ForegroundColor Yellow
    Write-Host ""
}

Write-Host ""

# Frontend
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan
Write-Host "📦 Verificando Frontend (React)..." -ForegroundColor Cyan
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan

cd "$PSScriptRoot/frontend"

if (Test-Path "node_modules") {
    Write-Host "✓ node_modules já existe" -ForegroundColor Green
} else {
    Write-Host "📥 Instalando dependências..." -ForegroundColor Yellow
    npm install
    Write-Host "✓ Frontend pronto!" -ForegroundColor Green
}

Write-Host ""

# Backend
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan
Write-Host "🐍 Verificando Backend (Python)..." -ForegroundColor Cyan
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan

cd "$PSScriptRoot/backend"

if ($pythonVersion) {
    if (Test-Path "venv") {
        Write-Host "✓ Virtual environment já existe" -ForegroundColor Green
    } else {
        Write-Host "📦 Criando Virtual Environment..." -ForegroundColor Yellow
        python -m venv venv
        Write-Host "✓ Venv criado!" -ForegroundColor Green
    }

    # Ativar venv
    & "$PSScriptRoot/backend/venv/Scripts/Activate.ps1"

    if (Test-Path "venv/Lib/site-packages/fastapi") {
        Write-Host "✓ Dependências já instaladas" -ForegroundColor Green
    } else {
        Write-Host "📥 Instalando dependências Python..." -ForegroundColor Yellow
        pip install -r requirements.txt
        Write-Host "✓ Backend pronto!" -ForegroundColor Green
    }
} else {
    Write-Host "⚠️  Python não encontrado - Backend não será iniciado" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "╔════════════════════════════════════════════════════════╗" -ForegroundColor Green
Write-Host "║           ✓ PRONTO PARA INICIAR                        ║" -ForegroundColor Green
Write-Host "╚════════════════════════════════════════════════════════╝" -ForegroundColor Green
Write-Host ""
Write-Host "🚀 Próximos passos:" -ForegroundColor Cyan
Write-Host ""
Write-Host "  1️⃣  Abra outro PowerShell/Terminal" -ForegroundColor White
Write-Host "  2️⃣  Execute: cd d:\bi-obras && .\START_BACKEND.ps1" -ForegroundColor White
Write-Host ""
Write-Host "  3️⃣  Abra mais um PowerShell/Terminal" -ForegroundColor White
Write-Host "  4️⃣  Execute: cd d:\bi-obras && .\START_FRONTEND.ps1" -ForegroundColor White
Write-Host ""
Write-Host "  5️⃣  Abra: http://localhost:3000" -ForegroundColor White
Write-Host ""
Write-Host "💡 Dica: Use múltiplas abas no Terminal/PowerShell!" -ForegroundColor Yellow
Write-Host ""

Read-Host "Pressione ENTER para sair"
