@echo off
echo ========================================
echo VENOM-3.o - Build Script (Using Node.js directly)
echo ========================================
echo.

REM Try to use npm from Node.js installation directory
set NPM_PATH=%ProgramFiles%\nodejs\npm.cmd
if not exist "%NPM_PATH%" (
    set NPM_PATH=%ProgramFiles(x86)%\nodejs\npm.cmd
)

if exist "%NPM_PATH%" (
    echo Found npm at: %NPM_PATH%
    echo.
    echo Step 1: Installing dependencies...
    call "%NPM_PATH%" install
    if errorlevel 1 (
        echo.
        echo ERROR: Installation failed!
        echo.
        echo Your npm installation appears to be corrupted.
        echo Please reinstall Node.js from https://nodejs.org/
        pause
        exit /b 1
    )
    
    echo.
    echo Step 2: Building frontend...
    call "%NPM_PATH%" run build
    if errorlevel 1 (
        echo.
        echo ERROR: Build failed!
        pause
        exit /b 1
    )
    
    echo.
    echo ========================================
    echo SUCCESS! Frontend built successfully!
    echo ========================================
    echo.
    echo Next: Run "python app.py" and open http://localhost:5000
    echo.
) else (
    echo ERROR: Could not find npm!
    echo.
    echo Please reinstall Node.js from https://nodejs.org/
    echo.
    echo The installer will fix npm automatically.
    echo.
)

pause

