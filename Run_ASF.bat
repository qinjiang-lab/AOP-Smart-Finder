@echo off
chcp 65001 >nul
setlocal

:: ============================================================
:: AOP-Smart-Finder Launcher
:: ============================================================

:: Switch to project root directory
cd /d "%~dp0"

:: Set UTF-8 encoding
set PYTHONIOENCODING=utf-8

echo.
echo ====================================================
echo              AOP-Smart-Finder
echo ====================================================


:: 1. Check Python
echo.
echo [INFO] Checking Python installation...

python --version >nul 2>&1

IF ERRORLEVEL 1 (
    echo.
    echo [ERROR] Python is not installed or not in PATH.
    echo Please install Python before running AOP-Smart-Finder.
    pause
    exit /b 1
)

echo [INFO] Python detected:
python --version

:: 2. Check pip
python -m pip --version >nul 2>&1

IF ERRORLEVEL 1 (
    echo [INFO] pip not found. Attempting to install pip...

    python -m ensurepip --upgrade

    IF ERRORLEVEL 1 (
        echo.
        echo [ERROR] Failed to initialize pip.
        pause
        exit /b 1
    )
)


:: 3. Install/check dependencies

python -m pip install -q --disable-pip-version-check -r ".\Script\requirements.txt"

IF ERRORLEVEL 1 (
    echo.
    echo [ERROR] Failed to install Python dependencies.
    echo Please check your network or pip configuration.
    pause
    exit /b 1
)


:: 4. Launch Main.py

python ".\Script\Main.py"

IF ERRORLEVEL 1 (
    echo.
    echo [ERROR] AOP-Smart-Finder terminated with an error.
    pause
    exit /b 1
)


pause
exit /b 0