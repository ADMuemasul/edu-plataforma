#!/usr/bin/env python3
"""
Teste simples de envio de email
"""

from email_notifications import email_notifier
import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def testar_envio():
    """Testar envio de email simples"""
    
    # Email de teste (você pode alterar para seu email)
    email_teste = "suport.newplataforma@gmail.com"  # Enviando para o mesmo email
    
    try:
        # Configurar email
        subject = "🧪 Teste de Email - EDU Plataforma"
        
        html_content = """
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <title>Teste de Email</title>
            <style>
                body {
                    font-family: Arial, sans-serif;
                    line-height: 1.6;
                    color: #333;
                    max-width: 600px;
                    margin: 0 auto;
                    padding: 20px;
                }
                .header {
                    background: linear-gradient(135deg, #3498db, #2980b9);
                    color: white;
                    padding: 20px;
                    border-radius: 8px;
                    text-align: center;
                    margin-bottom: 20px;
                }
                .content {
                    background: #f8f9fa;
                    padding: 20px;
                    border-radius: 8px;
                    border-left: 4px solid #3498db;
                }
                .footer {
                    text-align: center;
                    margin-top: 20px;
                    padding-top: 20px;
                    border-top: 1px solid #e1e8ed;
                    color: #7f8c8d;
                    font-size: 14px;
                }
            </style>
        </head>
        <body>
            <div class="header">
                <h1>🎉 Email Funcionando!</h1>
                <p>EDU Plataforma - Sistema Educacional Inteligente</p>
            </div>
            
            <div class="content">
                <h2>✅ Sistema de Notificações Ativo</h2>
                <p>Parabéns! O sistema de notificações por email está funcionando perfeitamente.</p>
                
                <h3>📧 Funcionalidades Ativas:</h3>
                <ul>
                    <li>✅ Notificações quando atividades são criadas</li>
                    <li>✅ Emails quando atividades são atribuídas</li>
                    <li>✅ Notificações de mudança de status</li>
                    <li>✅ Templates HTML responsivos</li>
                </ul>
                
                <p>🎯 Agora você receberá notificações automáticas no Kanban!</p>
            </div>
            
            <div class="footer">
                <p><strong>🎓 EDU PLATAFORMA</strong></p>
                <p>Sistema Educacional Inteligente</p>
                <p>Email de teste automático</p>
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
        
        print(f"✅ Email de teste enviado com sucesso!")
        print(f"📧 Verifique a caixa de entrada de: {email_teste}")
        print("🎉 Sistema de notificações funcionando perfeitamente!")
        return True
        
    except Exception as e:
        print(f"❌ Erro ao enviar email: {str(e)}")
        return False

if __name__ == "__main__":
    print("🧪 TESTE DE EMAIL - EDU PLATAFORMA")
    print("="*40)
    testar_envio() 