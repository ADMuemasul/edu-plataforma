#!/usr/bin/env python3
"""
Script para testar o sistema de notificações por email
"""

import sys
import os

# Adicionar o diretório atual ao path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from email_notifications import email_notifier

def testar_configuracao():
    """Testar configuração de email"""
    print("🧪 TESTANDO CONFIGURAÇÃO DE EMAIL")
    print("="*40)
    
    print(f"📧 Email: {email_notifier.sender_email}")
    print(f"🔐 Senha: {'*' * len(email_notifier.sender_password)}")
    print(f"🌐 Servidor: {email_notifier.smtp_server}:{email_notifier.smtp_port}")
    print(f"✅ Habilitado: {email_notifier.enabled}")
    
    if email_notifier.enabled:
        print("\n🔧 Testando conexão com servidor...")
        if email_notifier.test_email_configuration():
            print("✅ Conexão com servidor de email OK!")
            return True
        else:
            print("❌ Falha na conexão com servidor de email")
            return False
    else:
        print("❌ Sistema de email não está habilitado")
        return False

def testar_envio_email():
    """Testar envio de email"""
    print("\n📧 TESTANDO ENVIO DE EMAIL")
    print("="*30)
    
    if not email_notifier.enabled:
        print("❌ Sistema de email não está habilitado")
        return False
    
    # Email de teste
    email_teste = input("Digite um email para teste: ").strip()
    if not email_teste:
        print("❌ Email é obrigatório para teste")
        return False
    
    try:
        # Criar email de teste simples
        import smtplib
        import ssl
        from email.mime.text import MIMEText
        from email.mime.multipart import MIMEMultipart
        
        # Configurar email
        subject = "🧪 Teste de Email - EDU Plataforma"
        
        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <title>Teste de Email</title>
            <style>
                body {{
                    font-family: Arial, sans-serif;
                    line-height: 1.6;
                    color: #333;
                    max-width: 600px;
                    margin: 0 auto;
                    padding: 20px;
                }}
                .header {{
                    background: linear-gradient(135deg, #3498db, #2980b9);
                    color: white;
                    padding: 20px;
                    border-radius: 8px;
                    text-align: center;
                    margin-bottom: 20px;
                }}
                .content {{
                    background: #f8f9fa;
                    padding: 20px;
                    border-radius: 8px;
                    border-left: 4px solid #3498db;
                }}
                .footer {{
                    text-align: center;
                    margin-top: 20px;
                    padding-top: 20px;
                    border-top: 1px solid #e1e8ed;
                    color: #7f8c8d;
                    font-size: 14px;
                }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>🧪 Teste de Email</h1>
                <p>EDU Plataforma - Sistema Educacional Inteligente</p>
            </div>
            
            <div class="content">
                <h2>✅ Email de Teste Enviado com Sucesso!</h2>
                <p>Este é um email de teste para verificar se o sistema de notificações por email está funcionando corretamente.</p>
                
                <h3>📊 Informações do Sistema:</h3>
                <ul>
                    <li><strong>Servidor:</strong> {email_notifier.smtp_server}</li>
                    <li><strong>Porta:</strong> {email_notifier.smtp_port}</li>
                    <li><strong>Remetente:</strong> {email_notifier.sender_email}</li>
                    <li><strong>Data/Hora:</strong> {email_notifier.sender_email}</li>
                </ul>
                
                <p>🎉 Se você recebeu este email, o sistema está funcionando perfeitamente!</p>
            </div>
            
            <div class="footer">
                <p><strong>🎓 EDU PLATAFORMA</strong></p>
                <p>Sistema Educacional Inteligente</p>
                <p>Este é um email de teste automático.</p>
            </div>
        </body>
        </html>
        """
        
        # Criar mensagem
        message = MIMEMultipart("alternative")
        message["Subject"] = subject
        message["From"] = email_notifier.sender_email
        message["To"] = email_teste
        
        # Adicionar conteúdo HTML
        html_part = MIMEText(html_content, "html")
        message.attach(html_part)
        
        # Enviar email
        context = ssl.create_default_context()
        with smtplib.SMTP(email_notifier.smtp_server, email_notifier.smtp_port) as server:
            server.starttls(context=context)
            server.login(email_notifier.sender_email, email_notifier.sender_password)
            server.sendmail(email_notifier.sender_email, email_teste, message.as_string())
        
        print(f"✅ Email de teste enviado com sucesso para: {email_teste}")
        print("📧 Verifique sua caixa de entrada (e spam)")
        return True
        
    except Exception as e:
        print(f"❌ Erro ao enviar email de teste: {str(e)}")
        return False

def main():
    """Menu principal"""
    print("🎓 EDU PLATAFORMA - Teste de Email")
    print("="*40)
    
    while True:
        print("\n📋 Opções:")
        print("1. Testar configuração")
        print("2. Enviar email de teste")
        print("3. Verificar status")
        print("4. Sair")
        
        opcao = input("\nEscolha uma opção (1-4): ").strip()
        
        if opcao == "1":
            testar_configuracao()
            
        elif opcao == "2":
            testar_envio_email()
            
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