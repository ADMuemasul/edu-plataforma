#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script para verificar inscrições na newsletter e logs de email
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

def verificar_inscricoes():
    """Verifica todas as inscrições na newsletter"""
    
    print("🔍 VERIFICANDO INSCRIÇÕES NEWSLETTER")
    print("=" * 50)
    
    try:
        # Conectar ao MySQL
        connection = pymysql.connect(**MYSQL_CONFIG)
        cursor = connection.cursor()
        
        # Verificar total de inscrições
        cursor.execute("SELECT COUNT(*) FROM newsletter")
        total = cursor.fetchone()[0]
        print(f"📊 Total de inscrições: {total}")
        
        # Verificar inscrições ativas
        cursor.execute("SELECT COUNT(*) FROM newsletter WHERE ativo = TRUE")
        ativas = cursor.fetchone()[0]
        print(f"✅ Inscrições ativas: {ativas}")
        
        # Verificar inscrições inativas
        cursor.execute("SELECT COUNT(*) FROM newsletter WHERE ativo = FALSE")
        inativas = cursor.fetchone()[0]
        print(f"❌ Inscrições inativas: {inativas}")
        
        print()
        
        if total > 0:
            # Mostrar todas as inscrições
            cursor.execute("""
                SELECT id, nome, email, whatsapp, ativo, criado_em, atualizado_em 
                FROM newsletter 
                ORDER BY criado_em DESC
            """)
            inscricoes = cursor.fetchall()
            
            print("📋 TODAS AS INSCRIÇÕES:")
            print("-" * 80)
            for inscricao in inscricoes:
                id_insc, nome, email, whatsapp, ativo, criado_em, atualizado_em = inscricao
                status = "✅ ATIVA" if ativo else "❌ INATIVA"
                print(f"ID: {id_insc:2d} | {status} | {nome:<20} | {email:<30} | {whatsapp:<15} | {criado_em}")
            
            print("-" * 80)
            
            # Verificar inscrições de hoje
            cursor.execute("""
                SELECT COUNT(*) FROM newsletter 
                WHERE DATE(criado_em) = CURDATE()
            """)
            hoje = cursor.fetchone()[0]
            print(f"📅 Inscrições de hoje: {hoje}")
            
            if hoje > 0:
                cursor.execute("""
                    SELECT nome, email, criado_em 
                    FROM newsletter 
                    WHERE DATE(criado_em) = CURDATE()
                    ORDER BY criado_em DESC
                """)
                inscricoes_hoje = cursor.fetchall()
                
                print("\n📅 INSCRIÇÕES DE HOJE:")
                for inscricao in inscricoes_hoje:
                    nome, email, criado_em = inscricao
                    print(f"  • {nome} ({email}) - {criado_em}")
        
        connection.close()
        return True
        
    except Exception as e:
        print(f"❌ Erro ao verificar inscrições: {str(e)}")
        return False

def testar_email_especifico():
    """Testa envio de email para um endereço específico"""
    
    print("\n" + "=" * 50)
    print("🧪 TESTE DE EMAIL ESPECÍFICO")
    print("=" * 50)
    
    from email_notifications import email_notifier
    
    # Perguntar email para teste
    email_teste = input("Digite o email para testar: ").strip()
    
    if not email_teste or '@' not in email_teste:
        print("❌ Email inválido")
        return False
    
    print(f"📤 Enviando email de teste para: {email_teste}")
    
    try:
        sucesso = email_notifier.send_newsletter_welcome_email(
            nome="Teste de Verificação",
            email=email_teste,
            whatsapp="(99) 99999-9999"
        )
        
        if sucesso:
            print("✅ Email enviado com sucesso!")
            print("📧 Verifique a caixa de entrada e spam")
        else:
            print("❌ Falha ao enviar email")
            
        return sucesso
        
    except Exception as e:
        print(f"❌ Erro ao enviar email: {str(e)}")
        return False

def verificar_configuracao_email():
    """Verifica a configuração de email"""
    
    print("\n" + "=" * 50)
    print("🔧 VERIFICANDO CONFIGURAÇÃO DE EMAIL")
    print("=" * 50)
    
    from email_notifications import email_notifier
    
    print(f"📧 Email remetente: {email_notifier.sender_email}")
    print(f"🔧 SMTP Server: {email_notifier.smtp_server}:{email_notifier.smtp_port}")
    print(f"✅ Sistema habilitado: {email_notifier.enabled}")
    
    if email_notifier.enabled:
        print("\n🧪 Testando conexão SMTP...")
        if email_notifier.test_email_configuration():
            print("✅ Conexão SMTP OK!")
        else:
            print("❌ Problema na conexão SMTP")
    else:
        print("❌ Sistema de email desabilitado")

def buscar_inscricao_por_email():
    """Busca uma inscrição específica por email"""
    
    print("\n" + "=" * 50)
    print("🔍 BUSCAR INSCRIÇÃO POR EMAIL")
    print("=" * 50)
    
    email_busca = input("Digite o email para buscar: ").strip().lower()
    
    if not email_busca:
        print("❌ Email não informado")
        return
    
    try:
        connection = pymysql.connect(**MYSQL_CONFIG)
        cursor = connection.cursor()
        
        cursor.execute("""
            SELECT id, nome, email, whatsapp, ativo, criado_em, atualizado_em 
            FROM newsletter 
            WHERE email = %s
        """, (email_busca,))
        
        inscricao = cursor.fetchone()
        
        if inscricao:
            id_insc, nome, email, whatsapp, ativo, criado_em, atualizado_em = inscricao
            status = "✅ ATIVA" if ativo else "❌ INATIVA"
            
            print(f"✅ Inscrição encontrada!")
            print(f"ID: {id_insc}")
            print(f"Nome: {nome}")
            print(f"Email: {email}")
            print(f"WhatsApp: {whatsapp}")
            print(f"Status: {status}")
            print(f"Criado em: {criado_em}")
            print(f"Atualizado em: {atualizado_em}")
        else:
            print(f"❌ Nenhuma inscrição encontrada para: {email_busca}")
        
        connection.close()
        
    except Exception as e:
        print(f"❌ Erro ao buscar inscrição: {str(e)}")

if __name__ == "__main__":
    print("🚀 VERIFICAÇÃO COMPLETA NEWSLETTER")
    print("=" * 50)
    
    # Verificar inscrições
    verificar_inscricoes()
    
    # Verificar configuração de email
    verificar_configuracao_email()
    
    # Menu de opções
    while True:
        print("\n" + "=" * 50)
        print("📋 OPÇÕES:")
        print("1. Buscar inscrição por email")
        print("2. Testar email específico")
        print("3. Sair")
        
        opcao = input("\nEscolha uma opção (1-3): ").strip()
        
        if opcao == "1":
            buscar_inscricao_por_email()
        elif opcao == "2":
            testar_email_especifico()
        elif opcao == "3":
            print("👋 Saindo...")
            break
        else:
            print("❌ Opção inválida") 