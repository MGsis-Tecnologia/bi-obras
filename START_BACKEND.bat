@echo off
echo.
echo ============================================
echo  BI OBRAS - Iniciando BACKEND (FastAPI)
echo ============================================
echo.

REM Verificar se Python esta instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo.
    echo [!] ERRO: Python nao encontrado!
    echo.
    echo Instale Python de: https://www.python.org/downloads/
    echo Certifique-se de marcar "Add Python to PATH"
    echo.
    pause
    exit /b 1
)

cd /d "d:\bi-obras\backend"

REM Criar virtual environment se nao existir
if not exist "venv" (
    echo [*] Criando Virtual Environment...
    python -m venv venv
)

REM Ativar virtual environment
echo [*] Ativando Virtual Environment...
call venv\Scripts\activate.bat

REM Instalar dependencias
if not exist "venv\Lib\site-packages\fastapi" (
    echo [*] Instalando dependencias Python...
    pip install -r requirements.txt
)

echo.
echo [✓] Iniciando servidor FastAPI...
echo [→] Acesse: http://localhost:8000
echo [→] Docs: http://localhost:8000/docs
echo.
pause

python main.py
