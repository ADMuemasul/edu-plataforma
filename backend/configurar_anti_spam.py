#!/usr/bin/env python3
"""
Configurações Anti-Spam para EDU Plataforma
"""

import os
import dns.resolver
import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def verificar_configuracoes_dns():
    """Verificar configurações DNS para melhorar reputação"""
    print("🔍 VERIFICANDO CONFIGURAÇÕES DNS")
    print("="*40)
    
    domain = "gmail.com"  # Domínio do Gmail
    email = "suport.newplataforma@gmail.com"
    
    print(f"📧 Email: {email}")
    print(f"🌐 Domínio: {domain}")
    
    # Verificar registros DNS
    try:
        # Verificar MX
        mx_records = dns.resolver.resolve(domain, 'MX')
        print(f"✅ Registros MX encontrados: {len(mx_records)}")
        for mx in mx_records:
            print(f"   📧 {mx.exchange}")
    except Exception as e:
        print(f"❌ Erro ao verificar MX: {str(e)}")
    
    try:
        # Verificar SPF (se disponível)
        spf_records = dns.resolver.resolve(domain, 'TXT')
        print(f"✅ Registros TXT encontrados: {len(spf_records)}")
        for txt in spf_records:
            if "v=spf1" in str(txt):
                print(f"   🛡️ SPF: {txt}")
    except Exception as e:
        print(f"⚠️ SPF não encontrado: {str(e)}")

def testar_headers_anti_spam():
    """Testar headers anti-spam"""
    print("\n🧪 TESTANDO HEADERS ANTI-SPAM")
    print("="*35)
    
    sender_email = "suport.newplataforma@gmail.com"
    test_email = "suport.newplataforma@gmail.com"  # Enviar para o mesmo email
    
    try:
        # Criar mensagem de teste com headers anti-spam
        message = MIMEMultipart("alternative")
        message["Subject"] = "🧪 Teste Anti-Spam - EDU Plataforma"
        message["From"] = f"EDU Plataforma <{sender_email}>"
        message["To"] = test_email
        message["Reply-To"] = sender_email
        
        # Headers anti-spam
        message["X-Mailer"] = "EDU Plataforma v1.0"
        message["X-Priority"] = "3"
        message["X-MSMail-Priority"] = "Normal"
        message["Importance"] = "Normal"
        message["List-Unsubscribe"] = f"<mailto:{sender_email}?subject=unsubscribe>"
        message["Precedence"] = "bulk"
        message["X-EDU-Platform"] = "Task Notification"
        message["X-EDU-Test"] = "Anti-Spam Headers"
        
        # Conteúdo HTML
        html_content = """
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <title>Teste Anti-Spam</title>
            <style>
                body { font-family: Arial, sans-serif; line-height: 1.6; color: #333; }
                .container { max-width: 600px; margin: 0 auto; padding: 20px; }
                .header { background: linear-gradient(135deg, #3498db, #2980b9); color: white; padding: 20px; border-radius: 8px; text-align: center; }
                .content { background: #f8f9fa; padding: 20px; border-radius: 8px; margin: 20px 0; }
                .footer { text-align: center; margin-top: 20px; padding-top: 20px; border-top: 1px solid #e1e8ed; color: #7f8c8d; }
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>🧪 Teste Anti-Spam</h1>
                    <p>EDU Plataforma - Sistema Educacional Inteligente</p>
                </div>
                
                <div class="content">
                    <h2>✅ Headers Anti-Spam Configurados</h2>
                    <p>Este email foi enviado com headers anti-spam para evitar que seja marcado como spam.</p>
                    
                    <h3>🔧 Headers Implementados:</h3>
                    <ul>
                        <li><strong>X-Mailer:</strong> EDU Plataforma v1.0</li>
                        <li><strong>X-Priority:</strong> 3 (Normal)</li>
                        <li><strong>Importance:</strong> Normal</li>
                        <li><strong>List-Unsubscribe:</strong> Configurado</li>
                        <li><strong>Reply-To:</strong> Configurado</li>
                        <li><strong>From:</strong> Nome amigável</li>
                    </ul>
                    
                    <p>🎯 Se este email chegou na caixa principal (não spam), os headers estão funcionando!</p>
                </div>
                
                <div class="footer">
                    <p><strong>🎓 EDU PLATAFORMA</strong></p>
                    <p>Sistema Educacional Inteligente</p>
                    <p>Teste de configuração anti-spam</p>
                </div>
            </div>
        </body>
        </html>
        """
        
        html_part = MIMEText(html_content, "html")
        message.attach(html_part)
        
        # Enviar email
        smtp_server = "smtp.gmail.com"
        smtp_port = 587
        password = "hxnt niah mepn zcxm"
        
        context = ssl.create_default_context()
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls(context=context)
            server.login(sender_email, password)
            server.send_message(message)
        
        print("✅ Email de teste anti-spam enviado!")
        print(f"📧 Verifique: {test_email}")
        print("🎯 Se chegou na caixa principal, os headers estão funcionando!")
        
    except Exception as e:
        print(f"❌ Erro ao enviar email de teste: {str(e)}")

def gerar_guia_anti_spam():
    """Gerar guia para evitar spam"""
    print("\n📋 GUIA PARA EVITAR SPAM")
    print("="*30)
    
    print("""
🔧 CONFIGURAÇÕES IMPLEMENTADAS:

✅ Headers Anti-Spam:
   • X-Mailer: EDU Plataforma v1.0
   • X-Priority: 3 (Normal)
   • Importance: Normal
   • List-Unsubscribe: Configurado
   • Reply-To: Configurado
   • From: Nome amigável

✅ Configurações de Email:
   • SSL/TLS ativo
   • Autenticação SMTP
   • Senha de App (mais segura)
   • Headers personalizados

🎯 DICAS PARA EVITAR SPAM:

1. 📧 Adicione o email à lista de contatos:
   • suport.newplataforma@gmail.com

2. 🔍 Marque como "Não é spam":
   • Se o email for para spam, marque como "Não é spam"
   • Isso ensina o provedor de email

3. ⭐ Marque como importante:
   • Marque os emails como importantes
   • Isso melhora a reputação

4. 📱 Configure filtros:
   • Crie filtros para emails do EDU Plataforma
   • Mova automaticamente para caixa principal

5. 🔔 Configure notificações:
   • Ative notificações para emails do sistema
   • Não perca notificações importantes

📊 PROVEDORES DE EMAIL:

Gmail:
   • Adicione à lista de contatos
   • Marque como "Não é spam"
   • Configure filtros

Outlook/Hotmail:
   • Adicione à lista de contatos seguros
   • Configure regras de email

Yahoo:
   • Adicione à lista de contatos
   • Configure filtros

📧 EMAILS DO SISTEMA:
   • suport.newplataforma@gmail.com
   • Assunto: Começa com 🎯 ou 🔄
   • Remetente: "EDU Plataforma"
    """)

def main():
    """Menu principal"""
    print("🛡️ CONFIGURAÇÕES ANTI-SPAM - EDU PLATAFORMA")
    print("="*50)
    
    while True:
        print("\n📋 Opções:")
        print("1. Verificar configurações DNS")
        print("2. Testar headers anti-spam")
        print("3. Ver guia anti-spam")
        print("4. Sair")
        
        opcao = input("\nEscolha uma opção (1-4): ").strip()
        
        if opcao == "1":
            verificar_configuracoes_dns()
            
        elif opcao == "2":
            testar_headers_anti_spam()
            
        elif opcao == "3":
            gerar_guia_anti_spam()
            
        elif opcao == "4":
            print("👋 Até logo!")
            break
            
        else:
            print("❌ Opção inválida!")

if __name__ == "__main__":
    main() 