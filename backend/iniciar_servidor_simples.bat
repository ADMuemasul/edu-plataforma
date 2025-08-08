@echo off
echo ========================================
echo    SERVIDOR SIMPLES EDUPLATFORMA
echo ========================================
echo.
echo ⚠️  USANDO VERSÃO SIMPLES (SEM SQLALCHEMY)
echo    Para contornar problemas com Python 3.13
echo.
echo 🔧 Configurações:
echo    - Sem SQLAlchemy (compatibilidade Python 3.13)
echo    - PyMySQL direto para banco de dados
echo    - OpenAI configurada
echo.
echo 🚀 Iniciando servidor...
echo.

cd /d "%~dp0"
python app_simple.py

pause 