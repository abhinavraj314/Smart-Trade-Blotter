@echo off
echo Creating virtual environment in backend/venv...
python -m venv backend\venv
if %errorlevel% neq 0 (
    echo Failed to create virtual environment. Ensure Python is installed.
    exit /b %errorlevel%
)

echo Activating virtual environment and upgrading pip...
call backend\venv\Scripts\activate.bat
python -m pip install --upgrade pip

echo Installing dependencies from backend/requirements.txt...
pip install -r backend\requirements.txt
if %errorlevel% neq 0 (
    echo Failed to install dependencies.
    exit /b %errorlevel%
)

echo Setup completed successfully.
