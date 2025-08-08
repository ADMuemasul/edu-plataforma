#!/usr/bin/env python3
"""
Sistema de Email Avançado - Anti-Spam Melhorado
"""

import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.utils import formataddr, formatdate
import os
from datetime import datetime
import time

class EmailNotifierAvancado:
    def __init__(self):
        self.sender_email = "suport.newplataforma@gmail.com"
        self.sender_password = "hxnt niah mepn zcxm"  # App password
        self.smtp_server = "smtp.gmail.com"
        self.smtp_port = 587
        
        # Configurações avançadas anti-spam
        self.domain = "gmail.com"
        self.message_id_domain = "edu-plataforma.com"
        
    def gerar_message_id(self):
        """Gerar Message-ID único"""
        timestamp = int(time.time())
        return f"<{timestamp}.{self.sender_email.split('@')[0]}@{self.message_id_domain}>"
    
    def criar_headers_anti_spam_avancados(self, message, task_id=None, user_id=None):
        """Criar headers anti-spam avançados"""
        
        # Headers básicos
        message["X-Mailer"] = "EDU Plataforma v2.0"
        message["X-Priority"] = "3"
        message["X-MSMail-Priority"] = "Normal"
        message["Importance"] = "Normal"
        message["Precedence"] = "bulk"
        
        # Headers de identificação
        message["Message-ID"] = self.gerar_message_id()
        message["Date"] = formatdate(localtime=True)
        message["MIME-Version"] = "1.0"
        
        # Headers de controle
        message["List-Unsubscribe"] = f"<mailto:{self.sender_email}?subject=unsubscribe>"
        message["List-Unsubscribe-Post"] = "List-Unsubscribe=One-Click"
        message["Auto-Submitted"] = "auto-generated"
        
        # Headers personalizados EDU
        message["X-EDU-Platform"] = "Task Notification System"
        message["X-EDU-Version"] = "2.0"
        if task_id:
            message["X-EDU-Task-ID"] = str(task_id)
        if user_id:
            message["X-EDU-User-ID"] = str(user_id)
        
        # Headers de reputação
        message["X-Report-Abuse"] = f"Please report abuse here: {self.sender_email}"
        message["X-Complaints-To"] = self.sender_email
        
        # Headers de autenticação
        message["X-Authentication-Warning"] = "This message was sent from EDU Plataforma"
        
        return message
    
    def criar_template_html_avancado(self, task_title, assignee_name, task_description, deadline, task_id):
        """Criar template HTML avançado"""
        
        html_content = f"""
        <!DOCTYPE html>
        <html lang="pt-BR">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Nova Atividade - EDU Plataforma</title>
            <style>
                body {{
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                    line-height: 1.6;
                    color: #333;
                    max-width: 600px;
                    margin: 0 auto;
                    padding: 20px;
                    background-color: #f4f4f4;
                }}
                .container {{
                    background-color: #ffffff;
                    border-radius: 10px;
                    padding: 30px;
                    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                }}
                .header {{
                    text-align: center;
                    border-bottom: 3px solid #007bff;
                    padding-bottom: 20px;
                    margin-bottom: 30px;
                }}
                .logo {{
                    font-size: 24px;
                    font-weight: bold;
                    color: #007bff;
                    margin-bottom: 10px;
                }}
                .title {{
                    font-size: 20px;
                    color: #333;
                    margin-bottom: 5px;
                }}
                .subtitle {{
                    color: #666;
                    font-size: 14px;
                }}
                .task-info {{
                    background-color: #f8f9fa;
                    border-left: 4px solid #007bff;
                    padding: 20px;
                    margin: 20px 0;
                    border-radius: 5px;
                }}
                .task-title {{
                    font-size: 18px;
                    font-weight: bold;
                    color: #007bff;
                    margin-bottom: 15px;
                }}
                .info-row {{
                    display: flex;
                    justify-content: space-between;
                    margin-bottom: 10px;
                    padding: 8px 0;
                    border-bottom: 1px solid #eee;
                }}
                .info-label {{
                    font-weight: bold;
                    color: #555;
                    min-width: 120px;
                }}
                .info-value {{
                    color: #333;
                    text-align: right;
                }}
                .deadline {{
                    background-color: #fff3cd;
                    border: 1px solid #ffeaa7;
                    border-radius: 5px;
                    padding: 15px;
                    margin: 20px 0;
                }}
                .deadline-title {{
                    font-weight: bold;
                    color: #856404;
                    margin-bottom: 5px;
                }}
                .footer {{
                    text-align: center;
                    margin-top: 30px;
                    padding-top: 20px;
                    border-top: 1px solid #eee;
                    color: #666;
                    font-size: 12px;
                }}
                .button {{
                    display: inline-block;
                    background-color: #007bff;
                    color: white;
                    padding: 12px 24px;
                    text-decoration: none;
                    border-radius: 5px;
                    margin: 20px 0;
                    font-weight: bold;
                }}
                .warning {{
                    background-color: #f8d7da;
                    border: 1px solid #f5c6cb;
                    border-radius: 5px;
                    padding: 15px;
                    margin: 20px 0;
                    color: #721c24;
                }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <div class="logo">🎓 EDU PLATAFORMA</div>
                    <div class="title">Nova Atividade Atribuída</div>
                    <div class="subtitle">Sistema de Gestão Educacional</div>
                </div>
                
                <div class="task-info">
                    <div class="task-title">🎯 {task_title}</div>
                    
                    <div class="info-row">
                        <span class="info-label">Responsável:</span>
                        <span class="info-value">👤 {assignee_name}</span>
                    </div>
                    
                    <div class="info-row">
                        <span class="info-label">ID da Atividade:</span>
                        <span class="info-value">#{task_id}</span>
                    </div>
                    
                    <div class="info-row">
                        <span class="info-label">Status:</span>
                        <span class="info-value">📋 A Fazer</span>
                    </div>
                    
                    <div class="info-row">
                        <span class="info-label">Prioridade:</span>
                        <span class="info-value">🔴 Alta</span>
                    </div>
                </div>
                
                {f'''
                <div class="deadline">
                    <div class="deadline-title">⏰ Data de Entrega</div>
                    <div>{deadline}</div>
                </div>
                ''' if deadline else ''}
                
                {f'''
                <div class="info-row">
                    <span class="info-label">Descrição:</span>
                    <span class="info-value">{task_description}</span>
                </div>
                ''' if task_description else ''}
                
                <div style="text-align: center; margin: 30px 0;">
                    <a href="https://educ.eduplataforma.work/dashboard" class="button">
                        📋 Acessar Kanban
                    </a>
                </div>
                
                <div class="warning">
                    <strong>⚠️ Importante:</strong><br>
                    Esta é uma notificação automática do sistema EDU Plataforma.<br>
                    Para cancelar notificações, responda este email com "unsubscribe".
                </div>
                
                <div class="footer">
                    <p>🎓 EDU Plataforma - Sistema de Gestão Educacional</p>
                    <p>📧 {self.sender_email} | 📞 Suporte Técnico</p>
                    <p>⏰ Enviado em: {datetime.now().strftime('%d/%m/%Y às %H:%M')}</p>
                </div>
            </div>
        </body>
        </html>
        """
        
        return html_content
    
    def send_task_assignment_email_avancado(self, task_id, assignee_id, User_model=None, KanbanTask_model=None):
        """Enviar email de atribuição com técnicas avançadas anti-spam"""
        
        # Usar modelos passados como parâmetros
        if not User_model:
            try:
                from database import User as User_model
            except ImportError:
                print("❌ Modelo User não disponível")
                return False
        
        if not KanbanTask_model:
            try:
                from kanban import KanbanTask as KanbanTask_model
            except ImportError:
                print("❌ Modelo KanbanTask não disponível")
                return False
        
        try:
            # Buscar dados da tarefa e usuário
            task = KanbanTask_model.query.get(task_id)
            assignee = User_model.query.get(assignee_id)
            
            if not task or not assignee:
                print("❌ Tarefa ou usuário não encontrado")
                return False
            
            # Criar mensagem
            message = MIMEMultipart("alternative")
            message["Subject"] = f"🎯 Nova Atividade: {task.title}"
            message["From"] = formataddr(("EDU Plataforma", self.sender_email))
            message["To"] = assignee.email
            message["Reply-To"] = self.sender_email
            
            # Aplicar headers anti-spam avançados
            message = self.criar_headers_anti_spam_avancados(message, task_id, assignee_id)
            
            # Criar conteúdo HTML
            deadline_str = task.deadline.strftime("%d/%m/%Y às %H:%M") if task.deadline else None
            html_content = self.criar_template_html_avancado(
                task.title,
                assignee.name,
                task.description,
                deadline_str,
                task.id
            )
            
            # Anexar conteúdo HTML
            html_part = MIMEText(html_content, "html", "utf-8")
            message.attach(html_part)
            
            # Enviar email com configurações avançadas
            context = ssl.create_default_context()
            context.check_hostname = False
            context.verify_mode = ssl.CERT_NONE
            
            with smtplib.SMTP(self.smtp_server, self.smtp_port, timeout=30) as server:
                server.starttls(context=context)
                server.login(self.sender_email, self.sender_password)
                
                # Enviar com configurações especiais
                server.send_message(message)
            
            print(f"✅ Email avançado enviado com sucesso para {assignee.email}")
            print(f"📧 Assunto: {message['Subject']}")
            print(f"📋 Atividade: {task.title}")
            print(f"👤 Responsável: {assignee.name}")
            print(f"🛡️ Headers anti-spam avançados configurados")
            return True
            
        except Exception as e:
            print(f"❌ Erro ao enviar email avançado: {str(e)}")
            return False
    
    def testar_configuracao_avancada(self):
        """Testar configuração avançada"""
        print("🧪 TESTANDO CONFIGURAÇÃO AVANÇADA")
        print("="*40)
        
        test_email = "suport.newplataforma@gmail.com"  # Enviar para o mesmo email
        
        try:
            # Criar mensagem de teste
            message = MIMEMultipart("alternative")
            message["Subject"] = "🧪 Teste Anti-Spam Avançado - EDU Plataforma"
            message["From"] = formataddr(("EDU Plataforma", self.sender_email))
            message["To"] = test_email
            message["Reply-To"] = self.sender_email
            
            # Aplicar headers avançados
            message = self.criar_headers_anti_spam_avancados(message, 999, 999)
            
            # Conteúdo de teste
            html_content = self.criar_template_html_avancado(
                "Teste Anti-Spam Avançado",
                "Usuário Teste",
                "Este é um teste das configurações anti-spam avançadas",
                "30/07/2025 às 19:00",
                999
            )
            
            html_part = MIMEText(html_content, "html", "utf-8")
            message.attach(html_part)
            
            # Enviar
            context = ssl.create_default_context()
            context.check_hostname = False
            context.verify_mode = ssl.CERT_NONE
            
            with smtplib.SMTP(self.smtp_server, self.smtp_port, timeout=30) as server:
                server.starttls(context=context)
                server.login(self.sender_email, self.sender_password)
                server.send_message(message)
            
            print("✅ Email de teste avançado enviado!")
            print(f"📧 Verifique: {test_email}")
            print("🎯 Se chegou na caixa principal, as configurações avançadas estão funcionando!")
            
        except Exception as e:
            print(f"❌ Erro ao enviar email de teste: {str(e)}")

# Instância global
email_notifier_avancado = EmailNotifierAvancado()

if __name__ == "__main__":
    email_notifier_avancado.testar_configuracao_avancada() 