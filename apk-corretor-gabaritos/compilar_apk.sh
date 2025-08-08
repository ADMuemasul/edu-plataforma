#!/bin/bash

echo "========================================"
echo "  📱 COMPILADOR AUTOMÁTICO APK"
echo "  EDU PLATAFORMA - Corretor de Gabaritos"
echo "========================================"
echo

echo "🔍 Verificando Gradle..."
if [ -f "gradlew" ]; then
    echo "✅ Gradle encontrado!"
else
    echo "❌ Gradle não encontrado! Verifique se está na pasta correta."
    exit 1
fi

echo
echo "🧹 Limpando projeto..."
./gradlew clean
if [ $? -ne 0 ]; then
    echo "❌ Erro na limpeza!"
    exit 1
fi

echo
echo "📦 Compilando APK Debug..."
./gradlew assembleDebug
if [ $? -ne 0 ]; then
    echo "❌ Erro na compilação!"
    exit 1
fi

echo
echo "✅ APK compilado com sucesso!"
echo

APK_PATH="app/build/outputs/apk/debug/app-debug.apk"
echo "📁 Localização do APK:"
echo "   $(pwd)/$APK_PATH"
echo

if [ -f "$APK_PATH" ]; then
    echo "📊 Tamanho do APK:"
    ls -lh "$APK_PATH" | awk '{print "   " $5}'
    echo
    
    echo "📱 Próximos passos:"
    echo "   1. Copie o APK para seu celular"
    echo "   2. Ative 'Fontes Desconhecidas' nas configurações"
    echo "   3. Instale o APK"
    echo "   4. Teste: Login (admin@edu.com / 123456)"
    echo
    
    read -p "🚀 Deseja abrir a pasta do APK? (s/n): " resposta
    if [[ "$resposta" =~ ^[Ss]$ ]]; then
        if command -v xdg-open > /dev/null; then
            xdg-open "app/build/outputs/apk/debug/"
        elif command -v open > /dev/null; then
            open "app/build/outputs/apk/debug/"
        else
            echo "📁 Pasta: $(pwd)/app/build/outputs/apk/debug/"
        fi
    fi
else
    echo "❌ APK não encontrado! Verifique os erros acima."
fi

echo
echo "========================================"
echo "Compilação finalizada!"
echo "========================================" 