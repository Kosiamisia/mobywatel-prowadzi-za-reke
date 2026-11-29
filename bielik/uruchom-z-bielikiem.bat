@echo off
chcp 65001 >nul
title mObywatel z Bielikiem
cd /d "%~dp0"

echo.
echo  mObywatel z Bielikiem
echo  ---------------------
echo  Nie zamykaj tego okna, dopoki korzystasz z aplikacji.
echo.

where ollama >nul 2>nul || (echo  [!] Nie widze programu Ollama. Zainstaluj go z ollama.com i uruchom ten plik ponownie. & pause & exit /b)
set PY=
where python >nul 2>nul && python --version >nul 2>nul && set PY=python
if not defined PY where py >nul 2>nul && set PY=py
if not defined PY (echo  [!] Nie widze Pythona. Zainstaluj go z python.org, zaznaczajac "Add python.exe to PATH". & pause & exit /b)
if not exist "serwer\server.py" (echo  [!] Ten plik musi lezec w folderze mobywatel-ai, obok folderow "serwer" i "mockup". & pause & exit /b)
if not exist "mockup\mobywatel-sprawy.html" (echo  [!] Skopiuj plik mobywatel-sprawy.html do folderu mockup. & pause & exit /b)

echo  1/3 Sprawdzam model Bielik (za pierwszym razem pobiera ok. 6,7 GB)...
ollama pull SpeakLeash/bielik-11b-v3.1-instruct:Q4_K_M || (echo  [!] Nie udalo sie pobrac modelu. Sprawdz internet. & pause & exit /b)

set PYTHONUTF8=1
set PROVIDER=zgodny
set OPENAI_BASE_URL=http://127.0.0.1:11434/v1
set MODEL=SpeakLeash/bielik-11b-v3.1-instruct:Q4_K_M
set MODEL_MAX_TOKENS=2000
set MODEL_TIMEOUT=300

echo  2/3 Za chwile otworze przegladarke...
start "" cmd /c "timeout /t 4 >nul & start http://127.0.0.1:8790/mobywatel-sprawy.html"

echo  3/3 Uruchamiam serwer mObywatela. Aby zakonczyc, zamknij to okno.
echo.
%PY% serwer\server.py
pause
