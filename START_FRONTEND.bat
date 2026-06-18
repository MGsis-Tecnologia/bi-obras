@echo off
echo.
echo ============================================
echo  BI OBRAS - Iniciando FRONTEND (React)
echo ============================================
echo.

cd /d "d:\bi-obras\frontend"

if not exist "node_modules" (
    echo [*] Instalando dependencias...
    call npm install
)

echo.
echo [✓] Iniciando servidor React...
echo [→] Acesse: http://localhost:3000
echo.
pause

call npm start
