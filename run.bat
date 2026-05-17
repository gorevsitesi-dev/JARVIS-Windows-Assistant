@echo off
setlocal
chcp 65001 >nul
cd /d "%~dp0"
if not exist venv (
  echo Sanal ortam yok. Önce setup.bat çalıştırılıyor...
  call setup.bat
  exit /b %errorlevel%
)
call venv\Scripts\activate.bat
python main.py
pause
