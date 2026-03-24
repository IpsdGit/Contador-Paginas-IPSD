@echo off
echo ==========================================
echo  Compilando Contador de Paginas PDF
echo ==========================================
echo.

REM Activar entorno virtual
call .venv\Scripts\activate.bat

REM Limpiar builds anteriores
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
if exist "Contador_Paginas_PDF_IPSD.spec" del "Contador_Paginas_PDF_IPSD.spec"

echo Compilando con PyInstaller...
echo.

REM Compilar con PyInstaller - onefile = un solo .exe portable
pyinstaller --noconfirm --onefile --windowed ^
    --icon="Assets/Logo_Principal.ico" ^
    --name="Contador_Paginas_PDF_IPSD" ^
    --add-data="Assets;Assets" ^
    --hidden-import="PIL._tkinter_finder" ^
    --hidden-import="PIL.ImageTk" ^
    --collect-all="customtkinter" ^
    "ContadordePaginas_pdf.py"

echo.
echo ==========================================
echo  Compilacion completada!
echo ==========================================
echo.
echo El ejecutable PORTABLE esta en: dist\Contador_Paginas_PDF_IPSD.exe
echo.
echo Puedes copiar ese UNICO archivo a cualquier PC con Windows.
echo.
pause
