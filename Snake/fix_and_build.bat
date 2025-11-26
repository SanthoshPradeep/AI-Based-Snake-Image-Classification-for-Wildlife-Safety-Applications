@echo off
echo ========================================
echo VENOM-3.o - Fix npm and Build
echo ========================================
echo.

echo Your npm is corrupted. This script will:
echo 1. Remove corrupted npm from AppData
echo 2. Use Node.js's built-in npm
echo 3. Install dependencies
echo 4. Build frontend
echo.

echo WARNING: This requires Administrator privileges!
echo.
pause

echo.
echo Step 1: Removing corrupted npm...
if exist "%AppData%\npm\node_modules\npm" (
    rmdir /s /q "%AppData%\npm\node_modules\npm"
    echo Removed corrupted npm.
) else (
    echo No corrupted npm found in AppData.
)

echo.
echo Step 2: Using Node.js's npm directly...
set NPM_CMD=%ProgramFiles%\nodejs\node.exe %ProgramFiles%\nodejs\node_modules\npm\bin\npm-cli.js

echo.
echo Step 3: Installing dependencies...
call %NPM_CMD% install
if errorlevel 1 (
    echo.
    echo ERROR: Installation failed!
    echo.
    echo Please reinstall Node.js from https://nodejs.org/
    echo This will fix npm automatically.
    pause
    exit /b 1
)

echo.
echo Step 4: Building frontend...
call %NPM_CMD% run build
if errorlevel 1 (
    echo.
    echo ERROR: Build failed!
    pause
    exit /b 1
)

echo.
echo ========================================
echo SUCCESS!
echo ========================================
echo.
echo Frontend has been built successfully!
echo.
echo Next steps:
echo 1. Run: python app.py
echo 2. Open: http://localhost:5000
echo.
pause

