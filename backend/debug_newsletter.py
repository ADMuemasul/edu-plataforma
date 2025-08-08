#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script para debug da newsletter e verificar logs
"""

import pymysql
from datetime import datetime
import os

# Configuração MySQL
MYSQL_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '20220015779Ma@',
    'database': 'eduplataforma',
    'charset': 'utf8mb4'
}

def verificar_ultimas_inscricoes():
    """Verifica as últimas inscrições e se emails foram enviados"""
    
    print("🔍 VERIFICANDO ÚLTIMAS INSCRIÇÕES")
    print("=" * 50)
    
    try:
        connection = pymysql.connect(**MYSQL_CONFIG)
        cursor = connection.cursor()
        
        # Verificar últimas 10 inscrições
        cursor.execute("""
            SELECT id, nome, email, whatsapp, ativo, criado_em, atualizado_em 
            FROM newsletter 
            ORDER BY criado_em DESC 
            LIMIT 10
        """)
        inscricoes = cursor.fetchall()
        
        print(f"📊 Últimas {len(inscricoes)} inscrições:")
        print("-" * 100)
        
        for inscricao in inscricoes:
            id_insc, nome, email, whatsapp, ativo, criado_em, atualizado_em = inscricao
            status = "✅ ATIVA" if ativo else "❌ INATIVA"
            
            # Calcular tempo desde a criação
            tempo_atras = datetime.now() - criado_em
            minutos_atras = int(tempo_atras.total_seconds() / 60)
            
            print(f"ID: {id_insc:2d} | {status} | {nome:<20} | {email:<30} | {criado_em} ({minutos_atras} min atrás)")
        
        print("-" * 100)
        
        # Verificar inscrições de hoje
        cursor.execute("""
            SELECT COUNT(*) FROM newsletter 
            WHERE DATE(criado_em) = CURDATE()
        """)
        hoje = cursor.fetchone()[0]
        print(f"📅 Inscrições de hoje: {hoje}")
        
        # Verificar inscrições da última hora
        cursor.execute("""
            SELECT COUNT(*) FROM newsletter 
            WHERE criado_em >= DATE_SUB(NOW(), INTERVAL 1 HOUR)
        """)
        ultima_hora = cursor.fetchone()[0]
        print(f"⏰ Inscrições da última hora: {ultima_hora}")
        
        connection.close()
        return inscricoes
        
    except Exception as e:
        print(f"❌ Erro ao verificar inscrições: {str(e)}")
        return []

def testar_email_para_inscricao():
    """Testa envio de email para uma inscrição específica"""
    
    print("\n" + "=" * 50)
    print("🧪 TESTE DE EMAIL PARA INSCRIÇÃO")
    print("=" * 50)
    
    # Buscar última inscrição
    inscricoes = verificar_ultimas_inscricoes()
    
    if not inscricoes:
        print("❌ Nenhuma inscrição encontrada")
        return
    
    # Usar a última inscrição
    ultima_inscricao = inscricoes[0]
    id_insc, nome, email, whatsapp, ativo, criado_em, atualizado_em = ultima_inscricao
    
    print(f"📧 Testando email para: {nome} ({email})")
    
    from email_notifications import email_notifier
    
    try:
        sucesso = email_notifier.send_newsletter_welcome_email(
            nome=nome,
            email=email,
            whatsapp=whatsapp
        )
        
        if sucesso:
            print("✅ Email enviado com sucesso!")
            print(f"📧 Verifique: {email}")
        else:
            print("❌ Falha ao enviar email")
            
    except Exception as e:
        print(f"❌ Erro ao enviar email: {str(e)}")

def verificar_logs_servidor():
    """Verifica se há logs do servidor"""
    
    print("\n" + "=" * 50)
    print("📋 LOGS DO SERVIDOR")
    print("=" * 50)
    
    print("💡 Para ver os logs do servidor em tempo real:")
    print("1. Abra um novo terminal")
    print("2. Navegue para o diretório backend")
    print("3. Execute: python app.py")
    print("4. Observe os logs quando fizer uma inscrição")
    print()
    print("🔍 Logs esperados:")
    print("✅ Nova inscrição newsletter: [nome] ([email])")
    print("📧 Email de boas-vindas enviado para [nome] ([email])")
    print("⚠️ Falha ao enviar email para [nome] ([email])")

def simular_inscricao_completa():
    """Simula uma inscrição completa via API"""
    
    print("\n" + "=" * 50)
    print("🎯 SIMULAÇÃO COMPLETA DE INSCRIÇÃO")
    print("=" * 50)
    
    import requests
    import json
    
    dados_teste = {
        "nome": "Simulação Completa",
        "email": f"simulacao.{datetime.now().strftime('%Y%m%d%H%M%S')}@gmail.com",
        "whatsapp": "(99) 77777-6666"
    }
    
    print(f"📝 Dados de teste: {json.dumps(dados_teste, indent=2)}")
    
    try:
        # Testar API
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
                print("📧 Email deve ter sido enviado automaticamente")
                print(f"📧 Verifique: {dados_teste['email']}")
                
                # Aguardar um pouco e verificar se foi salva
                import time
                time.sleep(2)
                
                print("\n🔍 Verificando se foi salva no banco...")
                verificar_ultimas_inscricoes()
            else:
                print("⚠️ API retornou erro")
                print(f"❌ Erro: {data.get('message', 'Erro desconhecido')}")
        else:
            print(f"❌ Erro na API: {response.status_code}")
            print(f"📄 Resposta: {response.text}")
            
    except Exception as e:
        print(f"❌ Erro na simulação: {str(e)}")

if __name__ == "__main__":
    print("🚀 DEBUG COMPLETO NEWSLETTER")
    print("=" * 50)
    
    # Verificar inscrições
    verificar_ultimas_inscricoes()
    
    # Menu de opções
    while True:
        print("\n" + "=" * 50)
        print("📋 OPÇÕES DE DEBUG:")
        print("1. Verificar últimas inscrições")
        print("2. Testar email para última inscrição")
        print("3. Simular inscrição completa")
        print("4. Verificar logs do servidor")
        print("5. Sair")
        
        opcao = input("\nEscolha uma opção (1-5): ").strip()
        
        if opcao == "1":
            verificar_ultimas_inscricoes()
        elif opcao == "2":
            testar_email_para_inscricao()
        elif opcao == "3":
            simular_inscricao_completa()
        elif opcao == "4":
            verificar_logs_servidor()
        elif opcao == "5":
            print("👋 Saindo...")
            break
        else:
            print("❌ Opção inválida") 