@echo off
echo ============================================
echo    Contador de Páginas PDF - IPSD
echo    Sistema de Análisis Documental
echo ============================================
echo.
echo Iniciando aplicación...
echo.

REM Verifica si existe el entorno virtual
if not exist ".venv\Scripts\python.exe" (
    echo ERROR: No se encontró el entorno virtual.
    echo Por favor ejecuta primero: python -m venv .venv
    echo Y luego instala las dependencias: .venv\Scripts\pip install -r requirements.txt
    pause
    exit /b 1
)

REM Ejecuta la aplicación con el entorno virtual
.venv\Scripts\python.exe ContadordePaginas_pdf.py

if errorlevel 1 (
    echo.
    echo ERROR: La aplicación terminó con un error.
    pause
    exit /b 1
)

exit /b 0
