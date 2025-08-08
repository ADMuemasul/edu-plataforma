@echo off
echo ====================================
echo BAIXAR JAVA 11 + COMPILAR APK
echo ====================================

set JAVA11_DIR=%CD%\java11
set JAVA11_URL=https://download.java.net/java/GA/jdk11/9/GPL/openjdk-11.0.2_windows-x64_bin.zip
set JAVA11_ZIP=%CD%\openjdk-11.zip

echo.
echo [1/4] Verificando se Java 11 ja existe...
if exist "%JAVA11_DIR%" (
    echo Java 11 ja baixado!
    goto compile
)

echo [2/4] Baixando OpenJDK 11 portatil...
powershell -Command "& {Invoke-WebRequest -Uri '%JAVA11_URL%' -OutFile '%JAVA11_ZIP%'}"
if %errorlevel% neq 0 (
    echo ERRO: Falha ao baixar Java 11
    pause
    exit /b 1
)

echo [3/4] Extraindo Java 11...
powershell -Command "& {Expand-Archive -Path '%JAVA11_ZIP%' -DestinationPath '%CD%' -Force}"
rename jdk-11.0.2 java11
del "%JAVA11_ZIP%"

:compile
echo [4/4] Compilando APK com Java 11...
set JAVA_HOME=%JAVA11_DIR%
set PATH=%JAVA11_DIR%\bin;%PATH%

echo.
echo Versao Java:
"%JAVA11_DIR%\bin\java" -version

echo.
echo Compilando APK...
gradlew assembleDebug

echo.
echo ====================================
echo COMPILACAO CONCLUIDA!
echo ====================================
echo.
echo APK gerado em: app\build\outputs\apk\debug\
echo.
pause 