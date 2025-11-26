@echo off
echo ========================================
echo npm Fix Script
echo ========================================
echo.

echo Checking Node.js installation...
node --version
if errorlevel 1 (
    echo ERROR: Node.js is not installed or not in PATH
    echo Please install Node.js from https://nodejs.org/
    pause
    exit /b 1
)

echo.
echo Current npm location:
where npm

echo.
echo Attempting to reinstall npm...
echo.
echo Option 1: Reinstalling npm globally...
call npm install -g npm@latest

if errorlevel 1 (
    echo.
    echo Option 1 failed. Trying alternative method...
    echo.
    echo Please try the following:
    echo 1. Reinstall Node.js from https://nodejs.org/
    echo 2. Or run this as Administrator:
    echo    npm uninstall -g npm
    echo    npm install -g npm@latest
    echo.
    pause
    exit /b 1
)

echo.
echo Verifying npm installation...
npm --version
if errorlevel 1 (
    echo npm is still not working.
    echo Please reinstall Node.js from https://nodejs.org/
    pause
    exit /b 1
)

echo.
echo ========================================
echo SUCCESS! npm should now be working.
echo ========================================
echo.
echo Try running:
echo   npm install
echo   npm run build
echo.
pause

