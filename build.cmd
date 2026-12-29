@echo off
cd /d "%~dp0"
python build.py
if errorlevel 1 (
    echo Build failed. See the error above. The current docs folder was not replaced if validation failed.
    pause
    exit /b 1
)
echo Site built successfully. Open docs\index.html to preview.
pause
