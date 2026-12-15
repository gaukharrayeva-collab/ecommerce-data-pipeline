
@echo off
chcp 65001 >nul
cd /d "%~dp0"

title STOP ECOMMERCE SYSTEM
color 0C

echo Остановка системы...

docker compose stop airflow postgres

if errorlevel 1 (
    echo Ошибка остановки системы.
    pause
    exit /b 1
)

echo.
echo Система успешно остановлена.
echo Данные сохранены.
pause
