@echo off
echo =========================================
echo Python Selenium Environment Setup
echo =========================================

REM Move to the folder where this BAT file is located
cd /d "%~dp0"

REM Remove existing virtual environment if present
if exist venv (
    echo Removing existing virtual environment...
    rmdir /s /q venv
)

REM Create virtual environment
echo Creating virtual environment...
"C:\Users\Balaji\AppData\Local\Programs\Python\Python313\python.exe" -m venv venv

REM Activate virtual environment (IMPORTANT: use CALL)
echo Activating virtual environment...
call venv\Scripts\activate

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip

REM Install required packages
echo Installing packages...
pip install pytest
pip install selenium
pip install webdriver-manager
pip install pytest-html
pip install pytest-xdist
pip install pytest-ordering
pip install openpyxl
pip install allure-pytest

echo =========================================
echo Environment setup completed successfully
echo =========================================

