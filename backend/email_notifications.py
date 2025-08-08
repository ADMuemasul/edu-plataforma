#!/usr/bin/env python3
"""
Sistema de Notificações por Email para EDU Plataforma
"""

import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import os

# Importações condicionais para evitar erro de importação circular
User = None
KanbanTask = None

class EmailNotifier:
    def __init__(self):
        # Configurações de email
        self.smtp_server = "smtp.gmail.com"
        self.smtp_port = 587
        
        # Usar configurações diretas ou variáveis de ambiente
        self.sender_email = os.getenv('EMAIL_SENDER', 'suport.newplataforma@gmail.com')
        self.sender_password = os.getenv('EMAIL_PASSWORD', 'hxnt niah mepn zcxm')
        
        # Verificar se as credenciais estão configuradas
        if not self.sender_password:
            print("⚠️ EMAIL_PASSWORD não configurada. Notificações por email desabilitadas.")
            self.enabled = False
        else:
            self.enabled = True
            print(f"✅ Sistema de email configurado: {self.sender_email}")
    
    def send_task_assignment_email(self, task_id, assignee_id, User_model=None, KanbanTask_model=None):
        """
        Envia email de notificação quando uma atividade é atribuída
        """
        if not self.enabled:
            print(f"📧 Email desabilitado - Atividade {task_id} atribuída ao usuário {assignee_id}")
            return False
        
        # Usar modelos passados como parâmetros ou tentar importar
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
            # Buscar dados da tarefa e do usuário
            task = KanbanTask_model.query.get(task_id)
            assignee = User_model.query.get(assignee_id)
            
            if not task or not assignee:
                print(f"❌ Tarefa {task_id} ou usuário {assignee_id} não encontrado")
                return False
            
            # Buscar dados do criador da tarefa
            creator = User_model.query.get(task.created_by)
            creator_name = creator.name if creator else "Sistema"
            
            # Configurar email com headers anti-spam
            subject = f"🎯 Nova Atividade Atribuída: {task.title}"
            
            # Criar mensagem com headers anti-spam
            message = MIMEMultipart("alternative")
            message["Subject"] = subject
            message["From"] = f"EDU Plataforma <{self.sender_email}>"
            message["To"] = assignee.email
            message["Reply-To"] = self.sender_email
            
            # Headers anti-spam
            message["X-Mailer"] = "EDU Plataforma v1.0"
            message["X-Priority"] = "3"
            message["X-MSMail-Priority"] = "Normal"
            message["Importance"] = "Normal"
            message["List-Unsubscribe"] = f"<mailto:{self.sender_email}?subject=unsubscribe>"
            message["Precedence"] = "bulk"
            
            # Adicionar cabeçalhos personalizados
            message["X-EDU-Platform"] = "Task Notification"
            message["X-EDU-Task-ID"] = str(task_id)
            message["X-EDU-User-ID"] = str(assignee_id)
            
            # Formatar deadline
            deadline_text = "Não definido"
            if task.deadline:
                deadline_text = task.deadline.strftime("%d/%m/%Y às %H:%M")
            
            # Formatar prioridade
            priority_labels = {
                'lowest': 'Muito Baixa',
                'low': 'Baixa', 
                'medium': 'Média',
                'high': 'Alta'
            }
            priority_text = priority_labels.get(task.priority, task.priority)
            
            # Criar corpo do email
            html_content = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <meta charset="UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <title>Nova Atividade Atribuída</title>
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
                    .email-container {{
                        background: white;
                        border-radius: 10px;
                        padding: 30px;
                        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                    }}
                    .header {{
                        background: linear-gradient(135deg, #3498db, #2980b9);
                        color: white;
                        padding: 20px;
                        border-radius: 8px;
                        text-align: center;
                        margin-bottom: 25px;
                    }}
                    .header h1 {{
                        margin: 0;
                        font-size: 24px;
                    }}
                    .task-details {{
                        background: #f8f9fa;
                        border-left: 4px solid #3498db;
                        padding: 20px;
                        margin: 20px 0;
                        border-radius: 5px;
                    }}
                    .task-title {{
                        font-size: 20px;
                        font-weight: bold;
                        color: #2c3e50;
                        margin-bottom: 15px;
                    }}
                    .task-info {{
                        display: grid;
                        grid-template-columns: 1fr 1fr;
                        gap: 15px;
                        margin-bottom: 15px;
                    }}
                    .info-item {{
                        display: flex;
                        align-items: center;
                        gap: 8px;
                    }}
                    .info-label {{
                        font-weight: bold;
                        color: #7f8c8d;
                        min-width: 80px;
                    }}
                    .priority-high {{
                        color: #e74c3c;
                        font-weight: bold;
                    }}
                    .priority-medium {{
                        color: #f39c12;
                        font-weight: bold;
                    }}
                    .priority-low {{
                        color: #27ae60;
                        font-weight: bold;
                    }}
                    .priority-lowest {{
                        color: #95a5a6;
                        font-weight: bold;
                    }}
                    .task-description {{
                        background: white;
                        padding: 15px;
                        border-radius: 5px;
                        border: 1px solid #e1e8ed;
                        margin-top: 15px;
                    }}
                    .footer {{
                        text-align: center;
                        margin-top: 30px;
                        padding-top: 20px;
                        border-top: 1px solid #e1e8ed;
                        color: #7f8c8d;
                        font-size: 14px;
                    }}
                    .btn {{
                        display: inline-block;
                        background: #3498db;
                        color: white;
                        padding: 12px 25px;
                        text-decoration: none;
                        border-radius: 5px;
                        margin-top: 15px;
                        font-weight: bold;
                    }}
                    .btn:hover {{
                        background: #2980b9;
                    }}
                    @media (max-width: 600px) {{
                        .task-info {{
                            grid-template-columns: 1fr;
                        }}
                    }}
                </style>
            </head>
            <body>
                <div class="email-container">
                    <div class="header">
                        <h1>🎯 Nova Atividade Atribuída</h1>
                        <p>Olá {assignee.name}, você tem uma nova atividade para realizar!</p>
                    </div>
                    
                    <div class="task-details">
                        <div class="task-title">{task.title}</div>
                        
                        <div class="task-info">
                            <div class="info-item">
                                <span class="info-label">📅 Prazo:</span>
                                <span>{deadline_text}</span>
                            </div>
                            <div class="info-item">
                                <span class="info-label">⚡ Prioridade:</span>
                                <span class="priority-{task.priority}">{priority_text}</span>
                            </div>
                            <div class="info-item">
                                <span class="info-label">👤 Criado por:</span>
                                <span>{creator_name}</span>
                            </div>
                            <div class="info-item">
                                <span class="info-label">📊 Status:</span>
                                <span>🆕 A Fazer</span>
                            </div>
                        </div>
                        
                        {f'<div class="task-description"><strong>📝 Descrição:</strong><br>{task.description}</div>' if task.description else ''}
                    </div>
                    
                    <div style="text-align: center; margin: 25px 0;">
                        <a href="https://educ.eduplataforma.work/dashboard" class="btn">
                            🚀 Acessar Plataforma
                        </a>
                    </div>
                    
                    <div class="footer">
                        <p><strong>🎓 EDU PLATAFORMA</strong></p>
                        <p>Sistema Educacional Inteligente</p>
                        <p>Este email foi enviado automaticamente. Não responda a este email.</p>
                        <p>Data: {datetime.now().strftime('%d/%m/%Y às %H:%M')}</p>
                    </div>
                </div>
            </body>
            </html>
            """
            
            # Adicionar conteúdo HTML
            html_part = MIMEText(html_content, "html")
            message.attach(html_part)
            
            # Enviar email com configurações anti-spam
            context = ssl.create_default_context()
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls(context=context)
                server.login(self.sender_email, self.sender_password)
                
                # Configurações adicionais anti-spam
                server.send_message(message)
                
                # Log detalhado
                print(f"✅ Email enviado com sucesso para {assignee.email}")
                print(f"📧 Assunto: {subject}")
                print(f"📋 Atividade: {task.title}")
                print(f"👤 Responsável: {assignee.name}")
                print(f"🔧 Headers anti-spam configurados")
            return True
            
        except Exception as e:
            print(f"❌ Erro ao enviar email: {str(e)}")
            return False
    
    def send_task_update_email(self, task_id, assignee_id, old_status, new_status, User_model=None, KanbanTask_model=None):
        """
        Envia email de notificação quando o status de uma atividade é alterado
        """
        if not self.enabled:
            print(f"📧 Email desabilitado - Status da atividade {task_id} alterado de {old_status} para {new_status}")
            return False
        
        # Usar modelos passados como parâmetros ou tentar importar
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
            # Buscar dados da tarefa e do usuário
            task = KanbanTask_model.query.get(task_id)
            assignee = User_model.query.get(assignee_id)
            
            if not task or not assignee:
                return False
            
            # Mapear status para labels
            status_labels = {
                'todo': 'A Fazer',
                'doing': 'Fazendo', 
                'review': 'Em Análise',
                'done': 'Concluído'
            }
            
            old_status_label = status_labels.get(old_status, old_status)
            new_status_label = status_labels.get(new_status, new_status)
            
            # Configurar email
            subject = f"🔄 Status Atualizado: {task.title}"
            
            # Criar corpo do email
            html_content = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <meta charset="UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <title>Status da Atividade Atualizado</title>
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
                    .email-container {{
                        background: white;
                        border-radius: 10px;
                        padding: 30px;
                        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                    }}
                    .header {{
                        background: linear-gradient(135deg, #f39c12, #e67e22);
                        color: white;
                        padding: 20px;
                        border-radius: 8px;
                        text-align: center;
                        margin-bottom: 25px;
                    }}
                    .status-change {{
                        background: #f8f9fa;
                        border-left: 4px solid #f39c12;
                        padding: 20px;
                        margin: 20px 0;
                        border-radius: 5px;
                        text-align: center;
                    }}
                    .status-arrow {{
                        font-size: 24px;
                        margin: 10px 0;
                    }}
                    .old-status {{
                        color: #7f8c8d;
                        text-decoration: line-through;
                    }}
                    .new-status {{
                        color: #f39c12;
                        font-weight: bold;
                        font-size: 18px;
                    }}
                    .task-details {{
                        background: #f8f9fa;
                        border-left: 4px solid #3498db;
                        padding: 20px;
                        margin: 20px 0;
                        border-radius: 5px;
                    }}
                    .footer {{
                        text-align: center;
                        margin-top: 30px;
                        padding-top: 20px;
                        border-top: 1px solid #e1e8ed;
                        color: #7f8c8d;
                        font-size: 14px;
                    }}
                </style>
            </head>
            <body>
                <div class="email-container">
                    <div class="header">
                        <h1>🔄 Status Atualizado</h1>
                        <p>Olá {assignee.name}, o status de uma atividade foi alterado!</p>
                    </div>
                    
                    <div class="status-change">
                        <h2>{task.title}</h2>
                        <div class="status-arrow">
                            <span class="old-status">{old_status_label}</span>
                            <br>⬇️<br>
                            <span class="new-status">{new_status_label}</span>
                        </div>
                    </div>
                    
                    <div class="footer">
                        <p><strong>🎓 EDU PLATAFORMA</strong></p>
                        <p>Data: {datetime.now().strftime('%d/%m/%Y às %H:%M')}</p>
                    </div>
                </div>
            </body>
            </html>
            """
            
            # Criar mensagem
            message = MIMEMultipart("alternative")
            message["Subject"] = subject
            message["From"] = self.sender_email
            message["To"] = assignee.email
            
            # Adicionar conteúdo HTML
            html_part = MIMEText(html_content, "html")
            message.attach(html_part)
            
            # Enviar email
            context = ssl.create_default_context()
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls(context=context)
                server.login(self.sender_email, self.sender_password)
                server.sendmail(self.sender_email, assignee.email, message.as_string())
            
            print(f"✅ Email de atualização enviado para {assignee.email} - Status: {old_status} → {new_status}")
            return True
            
        except Exception as e:
            print(f"❌ Erro ao enviar email de atualização: {str(e)}")
            return False
    
    def send_newsletter_welcome_email(self, nome, email, whatsapp):
        """
        Envia email de boas-vindas quando alguém se inscreve na newsletter
        """
        if not self.enabled:
            print(f"📧 Email desabilitado - Inscrição newsletter: {nome} ({email})")
            return False
        
        try:
            # Configurar email
            subject = "🎉 Bem-vindo à EDU Plataforma! Sua inscrição foi confirmada"
            
            # Criar mensagem HTML
            html_content = f"""
            <!DOCTYPE html>
            <html lang="pt-BR">
            <head>
                <meta charset="UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <title>Bem-vindo à EDU Plataforma</title>
                <style>
                    body {{
                        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                        line-height: 1.6;
                        color: #333;
                        max-width: 600px;
                        margin: 0 auto;
                        padding: 20px;
                        background-color: #f8f9fa;
                    }}
                    .email-container {{
                        background: white;
                        border-radius: 10px;
                        padding: 30px;
                        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                    }}
                    .header {{
                        text-align: center;
                        margin-bottom: 30px;
                        padding-bottom: 20px;
                        border-bottom: 2px solid #6C63FF;
                    }}
                    .header h1 {{
                        color: #6C63FF;
                        margin: 0;
                        font-size: 28px;
                    }}
                    .header p {{
                        color: #666;
                        margin: 10px 0 0 0;
                        font-size: 16px;
                    }}
                    .welcome-message {{
                        background: linear-gradient(135deg, #6C63FF, #4D44DB);
                        color: white;
                        padding: 25px;
                        border-radius: 10px;
                        margin: 20px 0;
                        text-align: center;
                    }}
                    .welcome-message h2 {{
                        margin: 0 0 15px 0;
                        font-size: 24px;
                    }}
                    .welcome-message p {{
                        margin: 0;
                        font-size: 16px;
                        opacity: 0.9;
                    }}
                    .benefits {{
                        background: #f8f9fa;
                        padding: 25px;
                        border-radius: 10px;
                        margin: 20px 0;
                    }}
                    .benefits h3 {{
                        color: #6C63FF;
                        margin: 0 0 15px 0;
                        font-size: 20px;
                    }}
                    .benefit-item {{
                        display: flex;
                        align-items: center;
                        margin: 15px 0;
                        padding: 10px;
                        background: white;
                        border-radius: 8px;
                        border-left: 4px solid #6C63FF;
                    }}
                    .benefit-icon {{
                        font-size: 20px;
                        margin-right: 15px;
                        color: #6C63FF;
                    }}
                    .benefit-text {{
                        flex: 1;
                    }}
                    .cta-button {{
                        display: inline-block;
                        background: #FF6584;
                        color: white;
                        padding: 15px 30px;
                        text-decoration: none;
                        border-radius: 25px;
                        font-weight: bold;
                        margin: 20px 0;
                        text-align: center;
                    }}
                    .footer {{
                        text-align: center;
                        margin-top: 30px;
                        padding-top: 20px;
                        border-top: 1px solid #e1e8ed;
                        color: #666;
                        font-size: 14px;
                    }}
                    .social-links {{
                        margin: 20px 0;
                    }}
                    .social-links a {{
                        display: inline-block;
                        margin: 0 10px;
                        color: #6C63FF;
                        text-decoration: none;
                        font-weight: bold;
                    }}
                    .unsubscribe {{
                        text-align: center;
                        margin-top: 20px;
                        padding-top: 20px;
                        border-top: 1px solid #e1e8ed;
                        color: #999;
                        font-size: 12px;
                    }}
                </style>
            </head>
            <body>
                <div class="email-container">
                    <div class="header">
                        <h1>🎓 EDU PLATAFORMA</h1>
                        <p>Planejamento Educacional Inteligente</p>
                    </div>
                    
                    <div class="welcome-message">
                        <h2>🎉 Bem-vindo, {nome}!</h2>
                        <p>Sua inscrição na nossa Plataforma foi confirmada com sucesso!</p>
                    </div>
                    
                    <p>Olá <strong>{nome}</strong>,</p>
                    
                    <p>É com grande satisfação que damos as boas-vindas a você na <strong>EDU Plataforma</strong>! 🚀</p>
                    
                    <p>A partir de agora, você receberá em primeira mão:</p>
                    
                    <div class="benefits">
                        <h3>📬 O que você vai receber:</h3>
                        
                        <div class="benefit-item">
                            <div class="benefit-icon">🚀</div>
                            <div class="benefit-text">
                                <strong>Novidades em primeira mão</strong><br>
                                Seja o primeiro a conhecer novas funcionalidades
                            </div>
                        </div>
                        
                        <div class="benefit-item">
                            <div class="benefit-icon">🎁</div>
                            <div class="benefit-text">
                                <strong>Conteúdo exclusivo</strong><br>
                                Dicas pedagógicas e materiais especiais
                            </div>
                        </div>
                        
                        <div class="benefit-item">
                            <div class="benefit-icon">📊</div>
                            <div class="benefit-text">
                                <strong>Relatórios e insights</strong><br>
                                Análises sobre educação e tecnologia
                            </div>
                        </div>
                        
                        <div class="benefit-item">
                            <div class="benefit-icon">🛡️</div>
                            <div class="benefit-text">
                                <strong>Sem spam</strong><br>
                                Apenas conteúdo útil e relevante
                            </div>
                        </div>
                    </div>
                    
                    <div style="text-align: center;">
                        <a href="https://educ.eduplataforma.work" class="cta-button">
                            🌟 Conheça Nossa Plataforma
                        </a>
                    </div>
                    
                    <div class="social-links">
                        <p><strong>Conecte-se conosco:</strong></p>
                        <a href="#">📘 Facebook</a> |
                        <a href="#">📷 Instagram</a> |
                        <a href="#">💼 LinkedIn</a> |
                        <a href="#">📺 YouTube</a>
                    </div>
                    
                    <div class="footer">
                        <p><strong>🎓 EDU PLATAFORMA</strong></p>
                        <p>Transformando a educação brasileira através da tecnologia</p>
                        <p>📧 contato@eduplataforma.com.br | 📱 (99) 98858-5269</p>
                        <p>📍 Senador La Rocque - MA</p>
                    </div>
                    
                    <div class="unsubscribe">
                        <p>Se você não se inscreveu nesta Plataforma, pode ignorar este email.</p>
                        <p>Para cancelar a inscrição, responda este email com "CANCELAR".</p>
                    </div>
                </div>
            </body>
            </html>
            """
            
            # Criar mensagem
            message = MIMEMultipart("alternative")
            message["Subject"] = subject
            message["From"] = f"EDU Plataforma <{self.sender_email}>"
            message["To"] = email
            message["Reply-To"] = self.sender_email
            
            # Headers anti-spam
            message["X-Mailer"] = "EDU Plataforma v1.0"
            message["X-Priority"] = "3"
            message["X-MSMail-Priority"] = "Normal"
            message["Importance"] = "Normal"
            message["List-Unsubscribe"] = f"<mailto:{self.sender_email}?subject=unsubscribe>"
            message["Precedence"] = "bulk"
            
            # Adicionar cabeçalhos personalizados
            message["X-EDU-Platform"] = "Newsletter Welcome"
            message["X-EDU-Newsletter"] = "Welcome Email"
            
            # Adicionar conteúdo HTML
            html_part = MIMEText(html_content, "html")
            message.attach(html_part)
            
            # Enviar email
            context = ssl.create_default_context()
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls(context=context)
                server.login(self.sender_email, self.sender_password)
                server.sendmail(self.sender_email, email, message.as_string())
            
            print(f"✅ Email de boas-vindas enviado para {nome} ({email})")
            return True
            
        except Exception as e:
            print(f"❌ Erro ao enviar email de boas-vindas: {str(e)}")
            return False

    def test_email_configuration(self):
        """
        Testa a configuração de email
        """
        if not self.enabled:
            print("❌ Email não está habilitado. Configure EMAIL_PASSWORD.")
            return False
        
        try:
            context = ssl.create_default_context()
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls(context=context)
                server.login(self.sender_email, self.sender_password)
                print("✅ Configuração de email testada com sucesso!")
                return True
        except Exception as e:
            print(f"❌ Erro ao testar configuração de email: {str(e)}")
            return False

# Instância global do notificador
email_notifier = EmailNotifier() 