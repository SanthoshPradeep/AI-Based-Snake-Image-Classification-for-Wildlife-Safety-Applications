@echo off
echo ========================================
echo VENOM-3.o - Frontend Build Script
echo ========================================
echo.

echo Step 1: Installing Node dependencies...
call npm install
if errorlevel 1 (
    echo.
    echo ERROR: npm install failed!
    echo.
    echo If you see PowerShell execution policy errors, try:
    echo 1. Use Command Prompt (CMD) instead of PowerShell
    echo 2. Or see WINDOWS_SETUP.md for PowerShell fix
    pause
    exit /b 1
)

echo.
echo Step 2: Building frontend...
call npm run build
if errorlevel 1 (
    echo.
    echo ERROR: Build failed!
    echo Check the error messages above.
    pause
    exit /b 1
)

echo.
echo ========================================
echo SUCCESS! Frontend built successfully!
echo ========================================
echo.
echo Next steps:
echo 1. Run: python app.py
echo 2. Open: http://localhost:5000
echo.
pause

