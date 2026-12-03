@echo off
setlocal
set "LOTE_PYTHONW="
call :localizar py -3.12
if not defined LOTE_PYTHONW call :localizar py -3
if not defined LOTE_PYTHONW call :localizar py -3.11
if not defined LOTE_PYTHONW call :localizar python
if not defined LOTE_PYTHONW goto :indisponivel

start "" "%LOTE_PYTHONW%" "%~dp0lote_gui.py"
if errorlevel 1 goto :falha
exit /b 0

:localizar
for /f "delims=" %%P in ('%* -I -c "import sys, tkinter; from pathlib import Path; assert sys.version_info[:2] == max(sys.version_info[:2], (3, 11)); p = Path(sys.executable).with_name('pythonw.exe'); assert p.is_file(); print(p)" 2^>nul') do set "LOTE_PYTHONW=%%P"
exit /b 0

:indisponivel
echo LOTE requer Python 3.11 ou superior com Tkinter e pythonw.exe.
echo Instale ou repare o Python para Windows com o componente Tcl/Tk.
pause
exit /b 1

:falha
echo Nao foi possivel abrir a janela do LOTE.
pause
exit /b 1
