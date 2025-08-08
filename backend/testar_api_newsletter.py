#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script para testar a API de newsletter e verificar envio de email
"""

import requests
import json
from datetime import datetime
import time

def testar_api_newsletter():
    """Testa a API de newsletter com dados reais"""
    
    print("🧪 TESTANDO API NEWSLETTER")
    print("=" * 50)
    
    # Dados de teste
    dados_teste = {
        "nome": "Teste API Newsletter",
        "email": f"teste.api.{datetime.now().strftime('%Y%m%d%H%M%S')}@gmail.com",
        "whatsapp": "(99) 99999-9999"
    }
    
    print(f"📝 Dados de teste:")
    print(json.dumps(dados_teste, indent=2))
    print()
    
    try:
        # Testar inscrição
        print("📤 Enviando inscrição para API...")
        response = requests.post(
            'http://localhost:5000/api/newsletter/inscrever',
            json=dados_teste,
            headers={'Content-Type': 'application/json'},
            timeout=30
        )
        
        print(f"📊 Status da resposta: {response.status_code}")
        print(f"📄 Headers: {dict(response.headers)}")
        
        if response.status_code in [200, 201]:
            data = response.json()
            print("✅ API funcionando!")
            print(f"📧 Mensagem: {data.get('message', 'N/A')}")
            print(f"✅ Success: {data.get('success', 'N/A')}")
            
            if data.get('success'):
                print("🎉 Inscrição criada/atualizada com sucesso!")
                print("📧 Email de boas-vindas deve ter sido enviado automaticamente")
                
                # Mostrar dados retornados
                if 'data' in data:
                    print(f"📋 Dados da inscrição:")
                    print(json.dumps(data['data'], indent=2))
            else:
                print("⚠️ API retornou erro")
                print(f"❌ Erro: {data.get('message', 'Erro desconhecido')}")
        else:
            print(f"❌ Erro na API: {response.status_code}")
            print(f"📄 Resposta: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Servidor não está rodando")
        print("💡 Inicie o servidor Flask primeiro: python app.py")
        return False
    except Exception as e:
        print(f"❌ Erro ao testar API: {str(e)}")
        return False
    
    return True

def testar_servidor_rodando():
    """Verifica se o servidor está rodando"""
    
    print("🔍 VERIFICANDO SE O SERVIDOR ESTÁ RODANDO")
    print("=" * 50)
    
    try:
        # Testar endpoint básico
        response = requests.get('http://localhost:5000/', timeout=5)
        print(f"✅ Servidor respondendo: {response.status_code}")
        return True
    except requests.exceptions.ConnectionError:
        print("❌ Servidor não está rodando na porta 5000")
        print("💡 Execute: python app.py")
        return False
    except Exception as e:
        print(f"❌ Erro ao verificar servidor: {str(e)}")
        return False

def testar_endpoint_newsletter():
    """Testa se o endpoint da newsletter está acessível"""
    
    print("\n🔍 VERIFICANDO ENDPOINT NEWSLETTER")
    print("=" * 50)
    
    try:
        # Testar se o endpoint existe
        response = requests.get('http://localhost:5000/api/newsletter/inscritos', timeout=5)
        print(f"✅ Endpoint newsletter acessível: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"📊 Total de inscritos: {data.get('total', 0)}")
        
        return True
    except requests.exceptions.ConnectionError:
        print("❌ Endpoint newsletter não acessível")
        return False
    except Exception as e:
        print(f"❌ Erro ao verificar endpoint: {str(e)}")
        return False

def simular_formulario_frontend():
    """Simula o envio do formulário como o frontend faria"""
    
    print("\n🎨 SIMULANDO FORMULÁRIO FRONTEND")
    print("=" * 50)
    
    # Dados como o frontend enviaria
    dados_frontend = {
        "nome": "Simulação Frontend",
        "email": f"frontend.{datetime.now().strftime('%Y%m%d%H%M%S')}@gmail.com",
        "whatsapp": "(99) 88888-7777"
    }
    
    print(f"📝 Dados do frontend:")
    print(json.dumps(dados_frontend, indent=2))
    print()
    
    try:
        # Simular requisição como o frontend
        headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        print("📤 Enviando requisição como frontend...")
        response = requests.post(
            'http://localhost:5000/api/newsletter/inscrever',
            json=dados_frontend,
            headers=headers,
            timeout=30
        )
        
        print(f"📊 Status: {response.status_code}")
        print(f"📄 Content-Type: {response.headers.get('Content-Type', 'N/A')}")
        
        if response.status_code in [200, 201]:
            data = response.json()
            print("✅ Requisição frontend funcionou!")
            print(f"📧 Mensagem: {data.get('message', 'N/A')}")
            
            if data.get('success'):
                print("🎉 Email deve ter sido enviado!")
                print(f"📧 Verifique: {dados_frontend['email']}")
            else:
                print("⚠️ API retornou erro")
                print(f"❌ Erro: {data.get('message', 'Erro desconhecido')}")
        else:
            print(f"❌ Erro na requisição: {response.status_code}")
            print(f"📄 Resposta: {response.text}")
            
    except Exception as e:
        print(f"❌ Erro na simulação: {str(e)}")

if __name__ == "__main__":
    print("🚀 TESTE COMPLETO API NEWSLETTER")
    print("=" * 50)
    
    # Verificar se servidor está rodando
    if not testar_servidor_rodando():
        print("\n❌ Servidor não está rodando!")
        print("💡 Execute: python app.py")
        exit(1)
    
    # Testar endpoint newsletter
    if not testar_endpoint_newsletter():
        print("\n❌ Endpoint newsletter não está funcionando!")
        exit(1)
    
    # Testar API completa
    if testar_api_newsletter():
        print("\n✅ API funcionando corretamente!")
        
        # Simular formulário frontend
        simular_formulario_frontend()
        
        print("\n" + "=" * 50)
        print("📋 PRÓXIMOS PASSOS:")
        print("1. Verifique se os emails chegaram")
        print("2. Teste o formulário na página web")
        print("3. Verifique os logs do servidor")
    else:
        print("\n❌ Problema na API!")
        print("💡 Verifique os logs do servidor") 