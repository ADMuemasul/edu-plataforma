#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script para reenviar emails para inscrições que não receberam
"""

import pymysql
from datetime import datetime
from email_notifications import email_notifier

# Configuração MySQL
MYSQL_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '20220015779Ma@',
    'database': 'eduplataforma',
    'charset': 'utf8mb4'
}

def reenviar_emails_ultimas_inscricoes():
    """Reenvia emails para as últimas inscrições"""
    
    print("📧 REENVIANDO EMAILS PARA ÚLTIMAS INSCRIÇÕES")
    print("=" * 50)
    
    try:
        connection = pymysql.connect(**MYSQL_CONFIG)
        cursor = connection.cursor()
        
        # Buscar últimas 5 inscrições
        cursor.execute("""
            SELECT id, nome, email, whatsapp, criado_em 
            FROM newsletter 
            WHERE ativo = TRUE
            ORDER BY criado_em DESC 
            LIMIT 5
        """)
        inscricoes = cursor.fetchall()
        
        print(f"📊 Enviando emails para {len(inscricoes)} inscrições:")
        print("-" * 80)
        
        sucessos = 0
        falhas = 0
        
        for inscricao in inscricoes:
            id_insc, nome, email, whatsapp, criado_em = inscricao
            
            print(f"📤 Enviando para: {nome} ({email})")
            
            try:
                sucesso = email_notifier.send_newsletter_welcome_email(
                    nome=nome,
                    email=email,
                    whatsapp=whatsapp
                )
                
                if sucesso:
                    print(f"✅ Email enviado com sucesso!")
                    sucessos += 1
                else:
                    print(f"❌ Falha ao enviar email")
                    falhas += 1
                    
            except Exception as e:
                print(f"❌ Erro: {str(e)}")
                falhas += 1
            
            print("-" * 40)
        
        connection.close()
        
        print(f"\n📊 RESUMO:")
        print(f"✅ Sucessos: {sucessos}")
        print(f"❌ Falhas: {falhas}")
        print(f"📧 Total: {len(inscricoes)}")
        
        return sucessos, falhas
        
    except Exception as e:
        print(f"❌ Erro ao reenviar emails: {str(e)}")
        return 0, 0

def reenviar_email_especifico():
    """Reenvia email para uma inscrição específica"""
    
    print("\n" + "=" * 50)
    print("📧 REENVIAR EMAIL ESPECÍFICO")
    print("=" * 50)
    
    email_busca = input("Digite o email para reenviar: ").strip().lower()
    
    if not email_busca:
        print("❌ Email não informado")
        return
    
    try:
        connection = pymysql.connect(**MYSQL_CONFIG)
        cursor = connection.cursor()
        
        cursor.execute("""
            SELECT id, nome, email, whatsapp, criado_em 
            FROM newsletter 
            WHERE email = %s AND ativo = TRUE
        """, (email_busca,))
        
        inscricao = cursor.fetchone()
        
        if inscricao:
            id_insc, nome, email, whatsapp, criado_em = inscricao
            
            print(f"📤 Reenviando email para: {nome} ({email})")
            
            sucesso = email_notifier.send_newsletter_welcome_email(
                nome=nome,
                email=email,
                whatsapp=whatsapp
            )
            
            if sucesso:
                print("✅ Email reenviado com sucesso!")
                print(f"📧 Verifique: {email}")
            else:
                print("❌ Falha ao reenviar email")
        else:
            print(f"❌ Inscrição não encontrada para: {email_busca}")
        
        connection.close()
        
    except Exception as e:
        print(f"❌ Erro ao reenviar email: {str(e)}")

def testar_email_para_sua_inscricao():
    """Testa email para sua inscrição específica"""
    
    print("\n" + "=" * 50)
    print("🧪 TESTE PARA SUA INSCRIÇÃO")
    print("=" * 50)
    
    # Email que você usou
    seu_email = "mthrv123@gmail.com"  # Substitua pelo seu email real
    
    print(f"📧 Testando para: {seu_email}")
    
    try:
        connection = pymysql.connect(**MYSQL_CONFIG)
        cursor = connection.cursor()
        
        cursor.execute("""
            SELECT id, nome, email, whatsapp, criado_em 
            FROM newsletter 
            WHERE email = %s AND ativo = TRUE
        """, (seu_email,))
        
        inscricao = cursor.fetchone()
        
        if inscricao:
            id_insc, nome, email, whatsapp, criado_em = inscricao
            
            print(f"✅ Inscrição encontrada: {nome}")
            print(f"📅 Criada em: {criado_em}")
            
            print(f"\n📤 Enviando email de teste...")
            
            sucesso = email_notifier.send_newsletter_welcome_email(
                nome=nome,
                email=email,
                whatsapp=whatsapp
            )
            
            if sucesso:
                print("✅ Email enviado com sucesso!")
                print(f"📧 Verifique sua caixa de entrada: {email}")
                print("📧 Verifique também a pasta de spam/lixo eletrônico")
            else:
                print("❌ Falha ao enviar email")
        else:
            print(f"❌ Inscrição não encontrada para: {seu_email}")
            print("💡 Verifique se o email está correto")
        
        connection.close()
        
    except Exception as e:
        print(f"❌ Erro ao testar email: {str(e)}")

if __name__ == "__main__":
    print("🚀 REENVIO DE EMAILS NEWSLETTER")
    print("=" * 50)
    
    # Reenviar emails para últimas inscrições
    sucessos, falhas = reenviar_emails_ultimas_inscricoes()
    
    # Menu de opções
    while True:
        print("\n" + "=" * 50)
        print("📋 OPÇÕES:")
        print("1. Reenviar emails para últimas inscrições")
        print("2. Reenviar email específico")
        print("3. Testar para sua inscrição")
        print("4. Sair")
        
        opcao = input("\nEscolha uma opção (1-4): ").strip()
        
        if opcao == "1":
            reenviar_emails_ultimas_inscricoes()
        elif opcao == "2":
            reenviar_email_especifico()
        elif opcao == "3":
            testar_email_para_sua_inscricao()
        elif opcao == "4":
            print("👋 Saindo...")
            break
        else:
            print("❌ Opção inválida") 