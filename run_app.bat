@echo off
TITLE Enterprise CSV Extractor
COLOR 0A

echo =======================================================
echo     Starting Enterprise CSV Column Extractor
echo =======================================================
echo.
echo Verifying Python requirement...
python --version >nul 2>&1
IF %ERRORLEVEL% NEQ 0 (
    echo Python is not installed or not added to PATH! 
    echo Please install Python from https://www.python.org/downloads/
    pause
    exit
)

echo.
echo Installing/Verifying Required Packages (Streamlit, Pandas)...
python -m pip install -q streamlit pandas

echo.
echo Launching application in your browser...
echo Keep this window open. Close it if you want to stop the server!
echo.
streamlit run app.py

pause
