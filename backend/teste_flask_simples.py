#!/usr/bin/env python3
"""
Teste simples do Flask
"""

import requests
import json

def testar_flask():
    """Testar se o Flask está rodando"""
    print("🧪 TESTANDO FLASK")
    print("="*20)
    
    try:
        # Testar se o Flask está rodando
        response = requests.get("http://localhost:5000/")
        print(f"📡 Status da página inicial: {response.status_code}")
        
        if response.status_code == 200:
            print("✅ Flask está rodando!")
        else:
            print(f"⚠️ Flask retornou status: {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Flask não está rodando em http://localhost:5000")
        print("💡 Execute: python run_with_mysql.py")
        return False
    
    return True

def testar_kanban_sem_auth():
    """Testar criação de tarefa sem autenticação"""
    print("\n🧪 TESTANDO CRIAÇÃO SEM AUTENTICAÇÃO")
    print("="*40)
    
    # Dados da tarefa
    tarefa_data = {
        "title": "🧪 Teste Sem Auth - Email",
        "description": "Teste para verificar se o email é enviado sem autenticação",
        "status": "todo",
        "priority": "high",
        "assignee_id": 11,  # ID do Jakson
        "deadline": "2025-07-30T19:00:00"
    }
    
    try:
        response = requests.post(
            "http://localhost:5000/api/kanban/tasks",
            json=tarefa_data,
            headers={'Content-Type': 'application/json'}
        )
        
        print(f"📡 Status da resposta: {response.status_code}")
        print(f"📄 Resposta: {response.text}")
        
        if response.status_code == 201:
            result = response.json()
            print("✅ Tarefa criada com sucesso!")
            print(f"📋 ID da tarefa: {result.get('task_id')}")
            print("📧 Verifique se o email foi enviado para Jakson")
        else:
            print("❌ Erro ao criar tarefa")
            
    except Exception as e:
        print(f"❌ Erro: {str(e)}")

if __name__ == "__main__":
    if testar_flask():
        testar_kanban_sem_auth() 