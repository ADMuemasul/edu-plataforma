@echo off
echo 🚀 EDU-PLATAFORMA com IA - Iniciando...

REM Configurar chave da OpenAI
set "OPENAI_API_KEY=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"

echo ✅ OpenAI configurada!
echo 🤖 IA para planos de aula: ATIVADA
echo 🌐 Iniciando servidor...
echo.
echo 📋 Links úteis:
echo - Dashboard: http://localhost:5000/dashboard
echo - Planos IA: http://localhost:5000/plano-aula
echo - Admin: admin@escola.com / senha123
echo.

REM Executar aplicação
python app.py 