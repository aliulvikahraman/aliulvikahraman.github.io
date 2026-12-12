@echo off
chcp 65001 > nul
title AUK Arapca Sozluk - Yerel MP3 Ses Uretici
echo ========================================================
echo   AUK Arapca Sozluk - Yerel MP3 Ses Dosyasi Uretici
echo ========================================================
echo.
python --version >nul 2>&1
if errorlevel 1 (
    echo [HATA] Bilgisayarda Python kurulu degil!
    echo Lutfen Microsoft Store veya python.org uzerinden Python kurun.
    pause
    exit /b
)
echo Gerekli kutuphane kontrol ediliyor...
pip install -q edge-tts
echo.
echo 299 kelimenin MP3 ses dosyalari uretiliyor (yaklasik 25 saniye)...
echo.
python ses_uret.py
echo.
echo Simdi olusan 'sesler' klasorunu, 'sozluk.html' ve 'sozluk.js'
echo dosyalarini GitHub deponuza yukleyebilirsiniz!
pause
