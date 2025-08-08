#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script para testar o envio de email da newsletter
"""

from email_notifications import email_notifier
import os

def testar_email_newsletter():
    """Testa o envio de email da newsletter"""
    
    print("🧪 TESTANDO EMAIL DA NEWSLETTER")
    print("=" * 50)
    
    # Dados de teste
    nome_teste = "João Silva"
    email_teste = "joao.silva@teste.com"  # Substitua por um email real para teste
    whatsapp_teste = "(99) 99999-9999"
    
    print(f"📧 Testando envio para: {nome_teste} ({email_teste})")
    print(f"📱 WhatsApp: {whatsapp_teste}")
    print()
    
    # Testar configuração de email
    print("🔧 Testando configuração de email...")
    if email_notifier.test_email_configuration():
        print("✅ Configuração de email OK!")
    else:
        print("❌ Problema na configuração de email")
        print("💡 Verifique as credenciais no arquivo email_notifications.py")
        return False
    
    print()
    
    # Perguntar se quer enviar email real
    print("⚠️  ATENÇÃO: Este teste enviará um email real!")
    resposta = input("Deseja continuar? (s/n): ").lower()
    
    if resposta not in ['s', 'sim', 'y', 'yes']:
        print("❌ Teste cancelado pelo usuário")
        return False
    
    # Perguntar email real para teste
    email_real = input("Digite um email real para receber o teste: ").strip()
    
    if not email_real or '@' not in email_real:
        print("❌ Email inválido")
        return False
    
    print()
    print(f"📤 Enviando email de teste para: {email_real}")
    
    # Enviar email de teste
    try:
        sucesso = email_notifier.send_newsletter_welcome_email(
            nome=nome_teste,
            email=email_real,
            whatsapp=whatsapp_teste
        )
        
        if sucesso:
            print("✅ Email enviado com sucesso!")
            print(f"📧 Verifique a caixa de entrada de: {email_real}")
            print("📧 Verifique também a pasta de spam/lixo eletrônico")
        else:
            print("❌ Falha ao enviar email")
            
        return sucesso
        
    except Exception as e:
        print(f"❌ Erro ao enviar email: {str(e)}")
        return False

def testar_api_newsletter():
    """Testa a API de newsletter completa"""
    
    print("\n" + "=" * 50)
    print("🧪 TESTANDO API NEWSLETTER COMPLETA")
    print("=" * 50)
    
    import requests
    import json
    from datetime import datetime
    
    # Dados de teste
    dados_teste = {
        "nome": "Maria Santos",
        "email": f"teste.newsletter.{datetime.now().strftime('%Y%m%d%H%M%S')}@teste.com",
        "whatsapp": "(99) 88888-7777"
    }
    
    print(f"📝 Dados de teste: {json.dumps(dados_teste, indent=2)}")
    print()
    
    try:
        # Testar inscrição
        print("📤 Enviando inscrição para API...")
        response = requests.post(
            'http://localhost:5000/api/newsletter/inscrever',
            json=dados_teste,
            headers={'Content-Type': 'application/json'},
            timeout=10
        )
        
        print(f"📊 Status da resposta: {response.status_code}")
        
        if response.status_code in [200, 201]:
            data = response.json()
            print("✅ API funcionando!")
            print(f"📧 Mensagem: {data.get('message', 'N/A')}")
            
            if data.get('success'):
                print("🎉 Inscrição criada/atualizada com sucesso!")
                print("📧 Email de boas-vindas deve ter sido enviado automaticamente")
            else:
                print("⚠️ API retornou erro")
                print(f"❌ Erro: {data.get('message', 'Erro desconhecido')}")
        else:
            print(f"❌ Erro na API: {response.status_code}")
            print(f"📄 Resposta: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Servidor não está rodando")
        print("💡 Inicie o servidor Flask primeiro: python app.py")
    except Exception as e:
        print(f"❌ Erro ao testar API: {str(e)}")

if __name__ == "__main__":
    print("🚀 TESTE DE EMAIL NEWSLETTER")
    print("=" * 50)
    
    # Testar email
    email_ok = testar_email_newsletter()
    
    if email_ok:
        print("\n" + "=" * 50)
        print("📋 PRÓXIMOS PASSOS:")
        print("1. Verifique se o email chegou na caixa de entrada")
        print("2. Teste a API completa com o formulário")
        print("3. Verifique os logs do servidor para confirmação")
        
        # Perguntar se quer testar API
        resposta = input("\n🧪 Deseja testar a API completa? (s/n): ").lower()
        if resposta in ['s', 'sim', 'y', 'yes']:
            testar_api_newsletter()
    else:
        print("\n❌ Teste de email falhou")
        print("💡 Verifique as configurações de email") 