#!/usr/bin/env python3
"""
Script para configurar notificações por email do EDU Plataforma
"""

import os
import getpass
import sys

# Adicionar o diretório atual ao path para importações
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from email_notifications import email_notifier

def configurar_email():
    """Configurar credenciais de email"""
    print("📧 CONFIGURAÇÃO DE NOTIFICAÇÕES POR EMAIL")
    print("="*50)
    
    print("\n🔧 Para usar notificações por email, você precisa:")
    print("1. Ter uma conta Gmail")
    print("2. Ativar 'Acesso a app menos seguro' ou usar 'Senha de App'")
    print("3. Configurar as credenciais abaixo")
    
    print("\n📝 Configuração:")
    
    # Email do remetente
    email_sender = input("Email do remetente (ex: eduplataforma@gmail.com): ").strip()
    if not email_sender:
        print("❌ Email é obrigatório!")
        return False
    
    # Senha do email
    print("\n🔐 Senha:")
    print("• Se usar 'Acesso a app menos seguro': digite sua senha normal")
    print("• Se usar 'Senha de App': digite a senha de 16 caracteres gerada")
    
    email_password = getpass.getpass("Senha do email: ").strip()
    if not email_password:
        print("❌ Senha é obrigatória!")
        return False
    
    # Testar configuração
    print(f"\n🧪 Testando configuração...")
    
    # Temporariamente definir as variáveis
    os.environ['EMAIL_SENDER'] = email_sender
    os.environ['EMAIL_PASSWORD'] = email_password
    
    # Recriar instância do notificador
    from email_notifications import EmailNotifier
    test_notifier = EmailNotifier()
    
    if test_notifier.test_email_configuration():
        print("✅ Configuração testada com sucesso!")
        
        # Salvar em arquivo .env
        env_content = f"""# Configurações de Email para EDU Plataforma
EMAIL_SENDER={email_sender}
EMAIL_PASSWORD={email_password}
"""
        
        with open('.env', 'w', encoding='utf-8') as f:
            f.write(env_content)
        
        print(f"💾 Configuração salva em .env")
        print(f"📧 Email configurado: {email_sender}")
        print(f"✅ Notificações por email habilitadas!")
        
        return True
    else:
        print("❌ Falha na configuração. Verifique:")
        print("• Email e senha estão corretos")
        print("• 'Acesso a app menos seguro' está ativado")
        print("• Ou use 'Senha de App' do Google")
        return False

def testar_notificacao():
    """Testar envio de notificação"""
    print("\n🧪 TESTE DE NOTIFICAÇÃO")
    print("="*30)
    
    if not email_notifier.enabled:
        print("❌ Email não está configurado!")
        return False
    
    # Buscar um usuário para teste
    from database import User
    user = User.query.first()
    
    if not user:
        print("❌ Nenhum usuário encontrado no banco de dados!")
        return False
    
    print(f"📧 Enviando email de teste para: {user.email}")
    
    # Criar uma tarefa de teste
    from database import KanbanTask
    test_task = KanbanTask(
        title="Teste de Notificação por Email",
        description="Esta é uma atividade de teste para verificar se as notificações por email estão funcionando corretamente.",
        status="todo",
        priority="medium",
        assignee_id=user.id,
        created_by=user.id
    )
    
    try:
        # Simular envio de email
        success = email_notifier.send_task_assignment_email(test_task.id, user.id)
        
        if success:
            print("✅ Email de teste enviado com sucesso!")
            print(f"📧 Verifique a caixa de entrada de: {user.email}")
            return True
        else:
            print("❌ Falha ao enviar email de teste")
            return False
            
    except Exception as e:
        print(f"❌ Erro no teste: {str(e)}")
        return False

def main():
    """Menu principal"""
    print("🎓 EDU PLATAFORMA - Configuração de Email")
    print("="*50)
    
    while True:
        print("\n📋 Opções:")
        print("1. Configurar email")
        print("2. Testar notificação")
        print("3. Verificar status")
        print("4. Sair")
        
        opcao = input("\nEscolha uma opção (1-4): ").strip()
        
        if opcao == "1":
            configurar_email()
            
        elif opcao == "2":
            testar_notificacao()
            
        elif opcao == "3":
            print(f"\n📊 Status do Email:")
            print(f"• Habilitado: {'✅ Sim' if email_notifier.enabled else '❌ Não'}")
            print(f"• Servidor: {email_notifier.smtp_server}")
            print(f"• Porta: {email_notifier.smtp_port}")
            print(f"• Email: {email_notifier.sender_email}")
            
        elif opcao == "4":
            print("👋 Até logo!")
            break
            
        else:
            print("❌ Opção inválida!")

if __name__ == "__main__":
    main() 