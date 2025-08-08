#!/usr/bin/env python3
"""
Script para monitorar e reiniciar o Flask automaticamente
"""

import subprocess
import time
import requests
import sys
import os

def check_flask_health():
    """Verifica se o Flask está respondendo"""
    try:
        response = requests.get('http://localhost:5000/health', timeout=5)
        return response.status_code == 200
    except:
        return False

def restart_flask():
    """Reinicia o Flask"""
    print("🔄 Reiniciando Flask...")
    
    # Encerrar processos Flask existentes
    try:
        subprocess.run(['taskkill', '/F', '/IM', 'python.exe'], capture_output=True)
        time.sleep(2)
    except:
        pass
    
    # Iniciar Flask novamente
    try:
        subprocess.Popen([sys.executable, 'run_with_mysql.py'], 
                        cwd=os.path.dirname(os.path.abspath(__file__)))
        print("✅ Flask reiniciado!")
        return True
    except Exception as e:
        print(f"❌ Erro ao reiniciar Flask: {e}")
        return False

def main():
    """Loop principal de monitoramento"""
    print("🔍 Iniciando monitoramento do Flask...")
    
    consecutive_failures = 0
    max_failures = 3
    
    while True:
        if check_flask_health():
            print("✅ Flask está funcionando normalmente")
            consecutive_failures = 0
        else:
            consecutive_failures += 1
            print(f"⚠️ Flask não está respondendo (tentativa {consecutive_failures}/{max_failures})")
            
            if consecutive_failures >= max_failures:
                print("🚨 Flask parou de responder. Reiniciando...")
                if restart_flask():
                    consecutive_failures = 0
                    time.sleep(10)  # Aguardar inicialização
                else:
                    print("💥 Falha ao reiniciar Flask")
                    break
        
        time.sleep(30)  # Verificar a cada 30 segundos

if __name__ == "__main__":
    main() 