@echo off
REM Build and flash script for Copilot Car firmware
REM Requires: ESP-IDF to be in PATH or IDF_PATH set

setlocal enabledelayedexpansion

REM Detect IDF_PATH
if not defined IDF_PATH (
    set "IDF_PATH=%USERPROFILE%\.espressif\esp-idf-v5.1"
)

if not exist "%IDF_PATH%" (
    echo ERROR: ESP-IDF not found at %IDF_PATH%
    echo Please ensure ESP-IDF is installed.
    exit /b 1
)

echo Using IDF_PATH: %IDF_PATH%

REM Set the project directory
set "PROJECT_DIR=%~dp0"
cd /d "%PROJECT_DIR%"

echo.
echo ===== Building Copilot Car Firmware =====
echo Project: %PROJECT_DIR%
echo.

REM Build
echo [1/3] Building project...
python -m pip install idf-component-manager
if !errorlevel! neq 0 (
    echo ERROR: Failed to install dependencies
    exit /b 1
)

python "%IDF_PATH%\tools\idf.py" -D "%PROJECT_DIR%" build
if !errorlevel! neq 0 (
    echo ERROR: Build failed
    exit /b 1
)

echo [2/3] Build successful!
echo.
echo [3/3] Ready to flash. To flash, run:
echo   python "%IDF_PATH%\tools\idf.py" -D "%PROJECT_DIR%" flash
echo.
echo Or use the command:
echo   idf.py flash
echo.
pause
