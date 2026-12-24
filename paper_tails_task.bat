@echo off
rem Run by the Windows scheduled task "Kalshi - Paper Tails" every day at 11:00 AM, with no window.
rem Same as 7_paper_tails.bat, but the output goes to a log file and it doesn't wait for a key.
rem It only reads prices and writes the paper ledger. Nothing is sent to Kalshi.
rem To create or remove the task, see "Daily routine" in HANDOFF.md.
cd /d "%~dp0"
set PYTHONDONTWRITEBYTECODE=1
set "LOG=%LOCALAPPDATA%\kalshi-btc15\logs\paper_tails.log"
>>"%LOG%" echo ==== %DATE% %TIME% paper_tails.py %*
"%LOCALAPPDATA%\kalshi-btc15\.venv\Scripts\python.exe" paper_tails.py %* >>"%LOG%" 2>&1
set RESULT=%ERRORLEVEL%
>>"%LOG%" echo ---- exit code %RESULT%
exit /b %RESULT%
