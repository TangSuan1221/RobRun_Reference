@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"
set PORT=8787

echo ============================================
echo   ROB RUN 据点建造 · 实机渲染观察台
echo   本地静态服务 http://127.0.0.1:%PORT%/
echo   关闭此窗口即停止服务
echo ============================================
echo.

where python >nul 2>nul
if %errorlevel%==0 goto runpython
where py >nul 2>nul
if %errorlevel%==0 goto runpy
echo [!] 未找到 python。请先安装 Python 3，或用任意静态服务器（如 VSCode Live Server）打开本目录。
pause
exit /b 1

:runpython
start "" "http://127.0.0.1:%PORT%/index.html"
python -m http.server %PORT% --bind 127.0.0.1
goto :eof

:runpy
start "" "http://127.0.0.1:%PORT%/index.html"
py -m http.server %PORT% --bind 127.0.0.1
goto :eof
