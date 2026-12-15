
@echo off
chcp 65001 >nul
cd /d "%~dp0"

title ECOMMERCE DATA SYSTEM
color 0A

echo ========================================
echo     ECOMMERCE DATA ANALYTICS SYSTEM
echo ========================================
echo.

echo Проверка Docker...

docker info >nul 2>&1

if errorlevel 1 (
    echo Запустите Docker Desktop и повторите попытку.
    pause
    exit /b 1
)

echo Запуск PostgreSQL и Airflow...

docker compose up -d postgres airflow

if errorlevel 1 (
    echo Ошибка запуска системы.
    pause
    exit /b 1
)

echo.
echo Система запущена!
echo Отчеты обновляются по расписанию Airflow.
echo.

start "" "%~dp0data\raw\sales.xlsx"

echo Таблица продаж открыта.
echo Сохраните и закройте Excel после изменений.
echo.
pause
