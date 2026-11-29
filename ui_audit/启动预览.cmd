@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"

echo.
echo   ROB RUN UI 审计交付物
echo   =====================
echo   [1] 范围浏览器（组件层级 / 尺寸 / 屏幕范围 / 热图 / 组件库 / 令牌 / 规范）
echo   [2] 组件库画廊（color tokens + 组件骨架，可批量换皮）
echo   [3] 打开交付索引 UI_INDEX.md
echo.
choice /c 123 /n /m "  选择 [1/2/3]: "
if errorlevel 3 goto :idx
if errorlevel 2 goto :kit
goto :preview

:preview
start "" "preview\index.html"
goto :eof

:kit
start "" "kit\index.html"
goto :eof

:idx
start "" "UI_INDEX.md"
goto :eof
