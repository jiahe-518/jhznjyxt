@echo off
REM Intelligent Validation System - Windows One-Click Build Script
REM This script builds the EXE file on Windows systems

echo ========================================
echo Intelligent Validation System Builder
echo ========================================
echo.
echo This script will:
echo 1. Install Python dependencies
echo 2. Build the EXE file
echo 3. Test the EXE file
echo.
pause

echo.
echo [Step 1/3] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed!
    echo Please install Python 3.8 or higher from https://www.python.org/downloads/
    pause
    exit /b 1
)
python --version
echo Python found!
echo.

REM Check if pip is available
echo Checking pip...
pip --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: pip is not available!
    pause
    exit /b 1
)
echo pip found!
echo.

REM Check if this is Windows
echo Verifying Windows OS...
if not exist "C:\Windows" (
    echo ERROR: This script requires Windows OS!
    pause
    exit /b 1
)
echo Windows OS verified!
echo.

echo [Step 2/3] Installing dependencies...
echo This may take several minutes...
echo.

pip install --upgrade pip
pip install PyQt5
pip install pytesseract
pip install Pillow
pip install pandas
pip install numpy
pip install opencv-python-headless
pip install python-docx
pip install openpyxl
pip install PyPDF2
pip install python-dateutil
pip install PyInstaller==6.3.0

echo.
echo Dependencies installed successfully!
echo.

echo [Step 3/3] Building EXE file...
echo This may take several minutes...
echo.

REM Clean previous build
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
if exist __pycache__ rmdir /s /q __pycache__

REM Create the EXE using spec file
echo.
echo Building with PyInstaller...
cd build
pyinstaller intel_validation.spec --clean

REM Check if build was successful
if not exist "..\dist\IntelligentValidationSystem.exe" (
    echo.
    echo ERROR: Build failed!
    echo Please check the error messages above.
    pause
    exit /b 1
)

cd ..
echo.
echo ========================================
echo Build completed successfully!
echo ========================================
echo.
echo Output file: dist\IntelligentValidationSystem.exe

echo.
echo Copying additional files to dist folder...
copy README.md distcopy BUILD.md distcopy builduild.bat dist	oolsxcopy config dist\config\ /E /I /Y 2>nul
xcopy data dist\data\ /E /I /Y 2>nul

echo.
echo Files copied!
echo.
echo ========================================
echo Build Summary
echo ========================================
echo.
echo EXE file: dist\IntelligentValidationSystem.exe
echo Size:
for %%I in (dist\IntelligentValidationSystem.exe) do echo %%~zI bytes
echo.
echo All files are ready in the dist folder.
echo.
echo IMPORTANT NOTES:
echo - Tesseract OCR is required for full functionality
echo - Download from: https://github.com/UB-Mannheim/tesseract/wiki
echo - Install to default path: C:\Program Files\Tesseract-OCRecho - Or edit config.ini to set the correct path
echo.
echo For Chinese recognition, also install Chinese language pack!
echo.
pause

echo.
echo Opening dist folder...
explorer dist