@echo off
echo ==========================================
echo  SERVIDOR MYSQL PARA PLANOS DE AULA
echo ==========================================
echo.
echo Iniciando servidor na porta 5000...
echo Acesse: http://localhost:5000
echo.
echo Endpoints disponiveis:
echo   - GET /health
echo   - GET /api/planos-aula
echo   - GET /debug/mysql
echo.
echo Pressione Ctrl+C para parar o servidor
echo.
python servidor_mysql_simples.py
pause 