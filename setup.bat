@echo off
echo ================================================
echo Digital Court Hearing Scheduling Platform
echo Setup Script for Windows
echo ================================================
echo.

REM Check Python installation
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo X Python 3 is not installed. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo √ Python found: %PYTHON_VERSION%
echo.

REM Create virtual environment
echo Creating virtual environment...
python -m venv venv

if %errorlevel% equ 0 (
    echo √ Virtual environment created successfully
) else (
    echo X Failed to create virtual environment
    pause
    exit /b 1
)

REM Activate virtual environment
echo.
echo Activating virtual environment...
call venv\Scripts\activate.bat

if %errorlevel% equ 0 (
    echo √ Virtual environment activated
) else (
    echo X Failed to activate virtual environment
    pause
    exit /b 1
)

REM Install requirements
echo.
echo Installing required packages...
pip install -r requirements.txt

if %errorlevel% equ 0 (
    echo √ All packages installed successfully
) else (
    echo X Failed to install packages
    pause
    exit /b 1
)

REM Create uploads directory
echo.
echo Creating uploads directory...
if not exist "uploads" mkdir uploads

if %errorlevel% equ 0 (
    echo √ Uploads directory created
) else (
    echo X Failed to create uploads directory
    pause
    exit /b 1
)

echo.
echo ================================================
echo √ Setup completed successfully!
echo ================================================
echo.
echo To start the application:
echo 1. Activate virtual environment: venv\Scripts\activate
echo 2. Run the app: python app.py
echo 3. Open browser: http://localhost:5000
echo.
echo ================================================
pause
