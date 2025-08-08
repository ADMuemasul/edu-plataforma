#!/usr/bin/env python3
"""
Teste de rota simples
"""

import requests

def testar_rota_simples():
    """Testar rota simples do Kanban"""
    print("🧪 TESTANDO ROTA SIMPLES")
    print("="*25)
    
    try:
        response = requests.get("http://localhost:5000/api/kanban/test")
        print(f"📡 Status: {response.status_code}")
        print(f"📄 Resposta: {response.text}")
        
        if response.status_code == 200:
            print("✅ Rota simples funcionando!")
        else:
            print("❌ Rota simples com problema")
            
    except Exception as e:
        print(f"❌ Erro: {str(e)}")

if __name__ == "__main__":
    testar_rota_simples() 