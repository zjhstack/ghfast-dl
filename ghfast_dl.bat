@echo off
chcp 65001 >nul
python "%~dp0ghfast_dl.py" %*
pause
