
@echo off
chcp 65001 >nul
cd /d "%~dp0"

title ECOMMERCE ANALYTICS REPORT

if not exist "reports\sales_report.xlsx" (
    echo Отчет еще не создан.
    pause
    exit /b 1
)

start "" "%~dp0reports\sales_report.xlsx"
