@echo off
REM Build script for Windows - Intelligent Validation System
echo =======================================
echo Building Intelligent Validation System
echo =======================================
echo.

REM Check if Python is installed
python --version
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    pause
    exit /b 1
)

echo.
echo Step 1: Installing dependencies...
pip install -r ../requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo Step 2: Building EXE file...
pyinstaller intel_validation.spec --clean
if errorlevel 1 (
    echo ERROR: Failed to build EXE
    pause
    exit /b 1
)

echo.
echo =======================================
echo Build completed successfully!
echo =======================================
echo.
echo Output file: dist/IntelligentValidationSystem.exe
echo.

copy ..\README.md distcopy ..\LICENSE distecho.
echo All files ready in dist/ folder

echo.
pause
