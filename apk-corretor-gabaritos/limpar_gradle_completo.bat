@echo off
echo ====================================
echo LIMPEZA COMPLETA GRADLE - FORCAR 7.6.4
echo ====================================

echo.
echo [1/5] Parando processos do Gradle...
taskkill /F /IM java.exe >NUL 2>&1
taskkill /F /IM gradle.exe >NUL 2>&1

echo [2/5] Limpando cache local do projeto...
if exist ".gradle" rmdir /S /Q ".gradle"
if exist "build" rmdir /S /Q "build"
if exist "app\build" rmdir /S /Q "app\build"

echo [3/5] Limpando cache global do Gradle...
if exist "%USERPROFILE%\.gradle" rmdir /S /Q "%USERPROFILE%\.gradle"

echo [4/5] Limpando cache do Android Studio...
if exist "%USERPROFILE%\.android" rmdir /S /Q "%USERPROFILE%\.android\build-cache"

echo [5/5] Verificando gradle-wrapper.properties...
type gradle\wrapper\gradle-wrapper.properties | findstr "7.6.4"
if %errorlevel% neq 0 (
    echo ERRO: gradle-wrapper.properties NAO tem versao 7.6.4!
    pause
    exit /b 1
)

echo.
echo ====================================
echo LIMPEZA COMPLETA - CONCLUIDA!
echo ====================================
echo.
echo PROXIMO PASSO:
echo 1. FECHE o Android Studio COMPLETAMENTE
echo 2. REABRA o projeto 
echo 3. Aguarde download Gradle 7.6.4
echo 4. File -^> Invalidate Caches and Restart
echo.
pause 