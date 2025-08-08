#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script para testar a newsletter completa com nome personalizado
"""

import requests
import json
from datetime import datetime

def testar_newsletter_com_nome():
    """Testa a newsletter com nome personalizado"""
    
    print("🎉 TESTANDO NEWSLETTER COM NOME PERSONALIZADO")
    print("=" * 60)
    
    # Dados de teste com nome real
    dados_teste = {
        "nome": "João Silva Santos",
        "email": f"joao.silva.{datetime.now().strftime('%Y%m%d%H%M%S')}@gmail.com",
        "whatsapp": "(99) 99999-9999"
    }
    
    print(f"👤 Nome: {dados_teste['nome']}")
    print(f"📧 Email: {dados_teste['email']}")
    print(f"📱 WhatsApp: {dados_teste['whatsapp']}")
    print()
    
    try:
        # Testar API
        print("📤 Enviando inscrição...")
        response = requests.post(
            'http://localhost:5000/api/newsletter/inscrever',
            json=dados_teste,
            headers={'Content-Type': 'application/json'},
            timeout=30
        )
        
        print(f"📊 Status: {response.status_code}")
        
        if response.status_code in [200, 201]:
            data = response.json()
            print("✅ API funcionando!")
            print(f"📧 Mensagem: {data.get('message', 'N/A')}")
            
            if data.get('success'):
                print("🎉 Inscrição criada com sucesso!")
                print("📧 Email de boas-vindas deve ter sido enviado automaticamente")
                print(f"📧 Verifique: {dados_teste['email']}")
                
                # Mostrar como deve aparecer no frontend
                print("\n" + "=" * 60)
                print("🎨 COMO DEVE APARECER NO FRONTEND:")
                print("=" * 60)
                print("✅ Mensagem de sucesso personalizada:")
                print(f"   🎉 Parabéns, {dados_teste['nome']}! 🎊")
                print("   Sua inscrição foi realizada com sucesso!")
                print("   Em breve você receberá um email de boas-vindas. 📧✨")
                print("   🎈🎁🚀")
                print("=" * 60)
                
            else:
                print("⚠️ API retornou erro")
                print(f"❌ Erro: {data.get('message', 'Erro desconhecido')}")
        else:
            print(f"❌ Erro na API: {response.status_code}")
            print(f"📄 Resposta: {response.text}")
            
    except Exception as e:
        print(f"❌ Erro na simulação: {str(e)}")

def testar_diferentes_nomes():
    """Testa com diferentes tipos de nomes"""
    
    print("\n" + "=" * 60)
    print("👥 TESTANDO DIFERENTES TIPOS DE NOMES")
    print("=" * 60)
    
    nomes_teste = [
        "Maria da Silva",
        "João Pedro Santos",
        "Ana Clara Costa",
        "Carlos Eduardo",
        "Fernanda Oliveira"
    ]
    
    for i, nome in enumerate(nomes_teste, 1):
        print(f"\n{i}. Testando nome: {nome}")
        
        dados_teste = {
            "nome": nome,
            "email": f"teste.{i}.{datetime.now().strftime('%Y%m%d%H%M%S')}@gmail.com",
            "whatsapp": "(99) 99999-9999"
        }
        
        try:
            response = requests.post(
                'http://localhost:5000/api/newsletter/inscrever',
                json=dados_teste,
                headers={'Content-Type': 'application/json'},
                timeout=10
            )
            
            if response.status_code in [200, 201]:
                data = response.json()
                if data.get('success'):
                    print(f"   ✅ Sucesso: {nome}")
                    print(f"   📧 Email: {dados_teste['email']}")
                else:
                    print(f"   ❌ Erro: {data.get('message', 'Erro desconhecido')}")
            else:
                print(f"   ❌ Status: {response.status_code}")
                
        except Exception as e:
            print(f"   ❌ Erro: {str(e)}")

def instrucoes_teste_frontend():
    """Mostra instruções para testar no frontend"""
    
    print("\n" + "=" * 60)
    print("🌐 INSTRUÇÕES PARA TESTAR NO FRONTEND")
    print("=" * 60)
    
    print("1. Acesse: https://premium-novel-ibex.ngrok-free.app/index")
    print("2. Role até a seção Newsletter")
    print("3. Preencha os campos:")
    print("   - Nome: Seu nome completo")
    print("   - Email: Seu email real")
    print("   - WhatsApp: Seu número")
    print("4. Clique em 'Inscrever-se Gratuitamente'")
    print("5. Observe:")
    print("   ✅ Mensagem personalizada com seu nome")
    print("   🎉 Efeito de confete")
    print("   📧 Email de boas-vindas na sua caixa de entrada")
    print()
    print("🎯 RESULTADO ESPERADO:")
    print("   🎉 Parabéns, [SEU NOME]! 🎊")
    print("   Sua inscrição foi realizada com sucesso!")
    print("   Em breve você receberá um email de boas-vindas. 📧✨")
    print("   🎈🎁🚀")

if __name__ == "__main__":
    print("🚀 TESTE COMPLETO NEWSLETTER PERSONALIZADA")
    print("=" * 60)
    
    # Testar com nome específico
    testar_newsletter_com_nome()
    
    # Perguntar se quer testar diferentes nomes
    resposta = input("\n🧪 Deseja testar com diferentes nomes? (s/n): ").lower()
    if resposta in ['s', 'sim', 'y', 'yes']:
        testar_diferentes_nomes()
    
    # Mostrar instruções
    instrucoes_teste_frontend()
    
    print("\n" + "=" * 60)
    print("✅ TESTE CONCLUÍDO!")
    print("🎉 Agora teste no frontend para ver a mensagem personalizada!")
    print("=" * 60) 