@echo off
setlocal
chcp 65001 >nul
title JARVIS Windows Kurulum

echo ======================================
echo        J.A.R.V.I.S Windows Kurulum
echo ======================================

where python >nul 2>nul
if errorlevel 1 (
  echo Python bulunamadı. Python 3.10+ kurup tekrar deneyin: https://www.python.org/downloads/windows/
  pause
  exit /b 1
)

if not exist venv (
  echo Sanal ortam oluşturuluyor...
  python -m venv venv
)

call venv\Scripts\activate.bat
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements.txt

if not exist config mkdir config
if not exist memory mkdir memory
if not exist config\api_keys.json copy config\api_keys.example.json config\api_keys.json >nul
if not exist memory\memory.json copy memory\memory.example.json memory\memory.json >nul
if not exist memory\phone_book.json copy memory\phone_book.example.json memory\phone_book.json >nul

echo.
echo Kurulum tamamlandı.
echo Başlatmak için run.bat dosyasını çalıştırabilirsiniz.
echo.
set /p startnow="Şimdi başlatılsın mı? (e/h): "
if /i "%startnow%"=="e" python main.py
pause
