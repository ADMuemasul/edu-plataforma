#!/usr/bin/env python3
"""
Teste da API do Kanban para verificar envio de emails
"""

import requests
import json
from datetime import datetime, timedelta

def testar_criacao_tarefa_api():
    """Testar criação de tarefa via API"""
    
    # URL da API (assumindo que está rodando localmente)
    base_url = "http://localhost:5000"
    
    # Dados da tarefa
    tarefa_data = {
        "title": "🧪 Teste API - Email Automático",
        "description": "Teste para verificar se o email é enviado quando criado via API",
        "status": "todo",
        "priority": "high",
        "assignee_id": 11,  # ID do Jakson
        "deadline": (datetime.now() + timedelta(days=7)).isoformat()
    }
    
    print("🧪 TESTANDO CRIAÇÃO DE TAREFA VIA API")
    print("="*50)
    print(f"📧 Tentando enviar email para usuário ID: {tarefa_data['assignee_id']}")
    print(f"📝 Título: {tarefa_data['title']}")
    
    try:
        # Fazer requisição POST para criar tarefa
        response = requests.post(
            f"{base_url}/api/kanban/tasks",
            json=tarefa_data,
            headers={'Content-Type': 'application/json'}
        )
        
        print(f"📡 Status da resposta: {response.status_code}")
        
        if response.status_code == 201:
            result = response.json()
            print("✅ Tarefa criada com sucesso!")
            print(f"📋 ID da tarefa: {result.get('task_id')}")
            print(f"💬 Mensagem: {result.get('message')}")
            
            # Verificar se há logs de email no console do Flask
            print("\n📧 Verifique os logs do Flask para ver se o email foi enviado")
            print("📧 Verifique a caixa de entrada de: jaksonbarrosmedradojunior@gmail.com")
            
        else:
            print("❌ Erro ao criar tarefa")
            print(f"📄 Resposta: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Não foi possível conectar ao servidor Flask")
        print("💡 Certifique-se de que o Flask está rodando em http://localhost:5000")
    except Exception as e:
        print(f"❌ Erro inesperado: {str(e)}")

def testar_criacao_tarefa_sem_assignee():
    """Testar criação de tarefa sem responsável"""
    
    base_url = "http://localhost:5000"
    
    tarefa_data = {
        "title": "🧪 Teste API - Sem Responsável",
        "description": "Teste para verificar comportamento sem responsável",
        "status": "todo",
        "priority": "medium"
        # Sem assignee_id
    }
    
    print("\n🧪 TESTANDO CRIAÇÃO SEM RESPONSÁVEL")
    print("="*40)
    
    try:
        response = requests.post(
            f"{base_url}/api/kanban/tasks",
            json=tarefa_data,
            headers={'Content-Type': 'application/json'}
        )
        
        print(f"📡 Status da resposta: {response.status_code}")
        
        if response.status_code == 201:
            result = response.json()
            print("✅ Tarefa criada com sucesso (sem responsável)")
            print(f"📋 ID da tarefa: {result.get('task_id')}")
            print("📧 Email não deve ser enviado (sem responsável)")
        else:
            print("❌ Erro ao criar tarefa")
            print(f"📄 Resposta: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Não foi possível conectar ao servidor Flask")
    except Exception as e:
        print(f"❌ Erro inesperado: {str(e)}")

if __name__ == "__main__":
    print("🎓 EDU PLATAFORMA - Teste de API Kanban")
    print("="*50)
    
    # Testar criação com responsável
    testar_criacao_tarefa_api()
    
    # Testar criação sem responsável
    testar_criacao_tarefa_sem_assignee()
    
    print("\n🎯 CONCLUSÃO:")
    print("📧 Se o Flask estiver rodando, verifique os logs para ver se os emails foram enviados")
    print("📧 Verifique as caixas de entrada dos usuários") 