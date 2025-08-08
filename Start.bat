@echo off
:: === Universal CameraVision Launcher ===
:: Works identically whether double-clicked or run from CMD

setlocal EnableDelayedExpansion

:: 1. Always set working directory to script location
cd /d "%~dp0"

:: 2. Detect execution context
set "FROM_CMD=0"
echo %cmdcmdline% | find /i "%~0" >nul 2>&1 && set "FROM_CMD=1"

:: 3. Configure console window behavior
if "%FROM_CMD%"=="0" (
    title CameraVision Launcher
    mode con: cols=80 lines=25
)

:: 4. Show startup message
echo Starting CameraVision...
echo Running from: %cd%
if exist "venv\Scripts\activate.bat" (
    echo Using virtual environment
) else (
    echo Using system Python
)

:: 5. Activate virtual environment if exists
if exist "venv\Scripts\activate.bat" (
    call "venv\Scripts\activate.bat"
)

:: 6. Set required environment variables
set PYTHONIOENCODING=utf-8
set QT_LOGGING_RULES=qt5ct.debug=false
set QT_AUTO_SCREEN_SCALE_FACTOR=1

:: 7. Run application
python debug.py
set "EXIT_CODE=%ERRORLEVEL%"

:: 8. Handle console window
if "%FROM_CMD%"=="0" (
    if %EXIT_CODE% neq 0 (
        echo.
        echo Application failed with error code %EXIT_CODE%
        echo Check app_debug.log for details
        pause
    )
)

endlocal
exit /b %EXIT_CODE%