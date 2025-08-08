@echo off
echo ========================================
echo    INICIANDO SERVIDOR EDU-PLATAFORMA
echo ========================================
echo.

REM Configurar variáveis de ambiente MySQL
set MYSQL_HOST=localhost
set MYSQL_USER=root
set MYSQL_PASSWORD=20220015779Ma@
set MYSQL_DB=eduplataforma

echo Configuracao MySQL:
echo Host: %MYSQL_HOST%
echo User: %MYSQL_USER%
echo Database: %MYSQL_DB%
echo Password: **************
echo.

echo Iniciando Flask...
echo URL: http://localhost:5000
echo.
echo Para parar o servidor, pressione Ctrl+C
echo.

REM Executar o Flask
python run_with_mysql.py

pause 