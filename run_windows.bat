@echo off
cd /d "%~dp0"
set PY=python
where py >nul 2>nul && set PY=py -3
if not exist venv\Scripts\python.exe %PY% -m venv venv || goto error
echo Installing packages (the first run takes a few minutes)...
venv\Scripts\python.exe -m pip install -q -r requirements.txt || goto error
venv\Scripts\python.exe -m streamlit run app.py --server.showEmailPrompt false
pause
exit /b
:error
echo.
echo Setup failed. Check that Python 3.10 or newer is installed and you are online.
pause
