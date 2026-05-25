@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo 正在启动林业资源调查网页管理后台...
python web-admin\server.py --open
if errorlevel 1 (
  echo.
  echo 未能通过 python 启动，尝试使用 py 启动...
  py web-admin\server.py --open
)
pause
