@echo off
echo ========================================
echo   📱 COMPILADOR AUTOMATICO APK
echo   EDU PLATAFORMA - Corretor de Gabaritos
echo ========================================
echo.

echo 🔍 Verificando pré-requisitos...

echo Verificando Java...
java -version >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo ❌ Java não encontrado! 
    echo    Instale o JDK 8+ ou Android Studio
    echo    Ou configure JAVA_HOME manualmente
    pause
    exit /b 1
) else (
    echo ✅ Java encontrado!
)

echo Verificando Gradle...
if exist gradlew.bat (
    echo ✅ Gradle encontrado!
) else (
    echo ❌ Gradle não encontrado! Verifique se está na pasta correta.
    pause
    exit /b 1
)

echo.
echo 🧹 Limpando projeto...
call .\gradlew.bat clean
if %ERRORLEVEL% neq 0 (
    echo ❌ Erro na limpeza!
    pause
    exit /b 1
)

echo.
echo 📦 Compilando APK Debug...
call .\gradlew.bat assembleDebug
if %ERRORLEVEL% neq 0 (
    echo ❌ Erro na compilação!
    pause
    exit /b 1
)

echo.
echo ✅ APK compilado com sucesso!
echo.
echo 📁 Localização do APK:
echo    %cd%\app\build\outputs\apk\debug\app-debug.apk
echo.

if exist "app\build\outputs\apk\debug\app-debug.apk" (
    echo 📊 Tamanho do APK:
    for %%I in ("app\build\outputs\apk\debug\app-debug.apk") do echo    %%~zI bytes (~%%~zI/1048576 MB)
    echo.
    
    echo 📱 Próximos passos:
    echo    1. Copie o APK para seu celular
    echo    2. Ative "Fontes Desconhecidas" nas configurações
    echo    3. Instale o APK
    echo    4. Teste: Login (admin@edu.com / 123456)
    echo.
    
    set /p resposta="🚀 Deseja abrir a pasta do APK? (S/N): "
    if /i "%resposta%"=="S" (
        explorer "app\build\outputs\apk\debug\"
    )
) else (
    echo ❌ APK não encontrado! Verifique os erros acima.
)

echo.
echo ========================================
echo Compilação finalizada!
echo ========================================
pause 