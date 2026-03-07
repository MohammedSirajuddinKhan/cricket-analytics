@echo off
REM Start Cricket Analytics Dashboard Server
REM Double-click this file to view your dashboard!

title Cricket Analytics Dashboard Server

echo ====================================================================
echo   CRICKET ANALYTICS DASHBOARD SERVER
echo ====================================================================
echo.
echo Starting local server to display your interactive dashboard...
echo.

python serve_dashboard.py

echo.
echo Press any key to close this window...
pause >nul
