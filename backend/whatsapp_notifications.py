"""
Módulo de notificações WhatsApp para o sistema EDU Plataforma
"""

import requests
import json
from datetime import datetime

class WhatsAppNotifier:
    def __init__(self):
        # Importar configurações
        from whatsapp_config import WhatsAppConfig
        
        # Configurações da API do WhatsApp Business
        self.api_url = WhatsAppConfig.API_URL
        self.phone_number_id = WhatsAppConfig.PHONE_NUMBER_ID
        self.access_token = WhatsAppConfig.ACCESS_TOKEN
        self.verify_token = WhatsAppConfig.VERIFY_TOKEN
        
        # Headers para as requisições
        self.headers = WhatsAppConfig.get_headers()
        
        # Verificar se está configurado
        self.is_configured = WhatsAppConfig.is_configured()
        if not self.is_configured:
            print("⚠️ WhatsApp Business API não está configurada. Configure as credenciais no arquivo .env")
    
    def format_phone_number(self, phone_number):
        """
        Formata o número de telefone para o padrão internacional
        Remove caracteres especiais e adiciona código do país
        """
        if not phone_number:
            return None
        
        # Remove todos os caracteres não numéricos
        clean_number = ''.join(filter(str.isdigit, phone_number))
        
        # Se não tem código do país, adiciona +55 (Brasil)
        if len(clean_number) == 11:  # DDD + 9 dígitos
            return f"55{clean_number}"
        elif len(clean_number) == 10:  # DDD + 8 dígitos (sem 9)
            return f"55{clean_number}"
        elif clean_number.startswith('55') and len(clean_number) >= 12:
            return clean_number
        else:
            return None
    
    def send_message(self, phone_number, message):
        """
        Envia uma mensagem via WhatsApp
        """
        # Verificar se está configurado
        if not self.is_configured:
            print("❌ WhatsApp Business API não está configurada")
            return False
            
        try:
            formatted_number = self.format_phone_number(phone_number)
            if not formatted_number:
                print(f"❌ Número de telefone inválido: {phone_number}")
                return False
            
            url = f"{self.api_url}/{self.phone_number_id}/messages"
            
            payload = {
                "messaging_product": "whatsapp",
                "to": formatted_number,
                "type": "text",
                "text": {
                    "body": message
                }
            }
            
            response = requests.post(url, headers=self.headers, json=payload)
            
            if response.status_code == 200:
                print(f"✅ Mensagem WhatsApp enviada com sucesso para {phone_number}")
                return True
            else:
                print(f"❌ Erro ao enviar mensagem WhatsApp: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            print(f"❌ Erro ao enviar mensagem WhatsApp: {str(e)}")
            return False
    
    def send_task_assignment_notification(self, task_id, assignee_id):
        """
        Envia notificação de atribuição de tarefa via WhatsApp
        """
        try:
            # Importar modelos quando necessário
            from database import KanbanTask, User
            
            # Buscar a tarefa e o usuário responsável
            task = KanbanTask.query.get(task_id)
            assignee = User.query.get(assignee_id)
            
            if not task or not assignee:
                print(f"❌ Tarefa {task_id} ou usuário {assignee_id} não encontrado")
                return False
            
            if not assignee.whatsapp:
                print(f"❌ Usuário {assignee.name} não possui WhatsApp cadastrado")
                return False
            
            # Criar mensagem personalizada
            message = self.create_task_assignment_message(task, assignee)
            
            # Enviar mensagem
            return self.send_message(assignee.whatsapp, message)
            
        except Exception as e:
            print(f"❌ Erro ao enviar notificação WhatsApp: {str(e)}")
            return False
    
    def create_task_assignment_message(self, task, assignee):
        """
        Cria mensagem personalizada para atribuição de tarefa
        """
        # Formatar data de criação
        created_date = task.created_at.strftime("%d/%m/%Y às %H:%M")
        
        # Formatar deadline se existir
        deadline_text = ""
        if task.deadline:
            deadline_date = task.deadline.strftime("%d/%m/%Y às %H:%M")
            deadline_text = f"\n📅 *Prazo:* {deadline_date}"
        
        # Mapear prioridade para emoji
        priority_emoji = {
            'lowest': '🟢',
            'low': '🟡', 
            'medium': '🟠',
            'high': '🔴'
        }
        
        priority_text = priority_emoji.get(task.priority, '⚪')
        
        # Criar mensagem
        message = f"""🎯 *NOVA ATIVIDADE ATRIBUÍDA*

Olá *{assignee.name}*! Você foi designado para uma nova atividade.

📋 *Título:* {task.title}
{priority_text} *Prioridade:* {task.priority.upper()}
📝 *Descrição:* {task.description or 'Nenhuma descrição fornecida'}
📅 *Criada em:* {created_date}{deadline_text}

🔗 Acesse o sistema para mais detalhes: http://localhost:5000/kanban

_Esta é uma notificação automática do sistema EDU Plataforma._"""
        
        return message
    
    def send_task_status_update_notification(self, task_id, assignee_id, new_status):
        """
        Envia notificação de atualização de status da tarefa
        """
        try:
            # Importar modelos quando necessário
            from database import KanbanTask, User
            
            task = KanbanTask.query.get(task_id)
            assignee = User.query.get(assignee_id)
            
            if not task or not assignee or not assignee.whatsapp:
                return False
            
            # Mapear status para emoji
            status_emoji = {
                'todo': '📋',
                'doing': '🔄',
                'review': '👀',
                'done': '✅'
            }
            
            status_text = {
                'todo': 'A FAZER',
                'doing': 'EM ANDAMENTO',
                'review': 'EM REVISÃO',
                'done': 'CONCLUÍDA'
            }
            
            emoji = status_emoji.get(new_status, '📋')
            status = status_text.get(new_status, new_status.upper())
            
            message = f"""🔄 *STATUS ATUALIZADO*

Olá *{assignee.name}*! O status da sua atividade foi atualizado.

📋 *Título:* {task.title}
{emoji} *Novo Status:* {status}
⏰ *Atualizado em:* {datetime.now().strftime("%d/%m/%Y às %H:%M")}

🔗 Acesse o sistema: http://localhost:5000/kanban

_Esta é uma notificação automática do sistema EDU Plataforma._"""
            
            return self.send_message(assignee.whatsapp, message)
            
        except Exception as e:
            print(f"❌ Erro ao enviar notificação de status: {str(e)}")
            return False
    
    def send_deadline_reminder(self, task_id, assignee_id):
        """
        Envia lembrete de deadline próximo
        """
        try:
            # Importar modelos quando necessário
            from database import KanbanTask, User
            
            task = KanbanTask.query.get(task_id)
            assignee = User.query.get(assignee_id)
            
            if not task or not assignee or not assignee.whatsapp:
                return False
            
            if not task.deadline:
                return False
            
            # Calcular dias restantes
            now = datetime.now()
            days_left = (task.deadline - now).days
            
            if days_left < 0:
                message = f"""⚠️ *DEADLINE EXCEDIDO*

Olá *{assignee.name}*! A atividade abaixo está com prazo vencido.

📋 *Título:* {task.title}
⏰ *Prazo:* {task.deadline.strftime("%d/%m/%Y às %H:%M")}
📅 *Vencida há:* {abs(days_left)} dia(s)

🔗 Acesse o sistema: http://localhost:5000/kanban

_Esta é uma notificação automática do sistema EDU Plataforma._"""
            else:
                message = f"""⏰ *LEMBRETE DE DEADLINE*

Olá *{assignee.name}*! A atividade abaixo está próxima do prazo.

📋 *Título:* {task.title}
⏰ *Prazo:* {task.deadline.strftime("%d/%m/%Y às %H:%M")}
📅 *Dias restantes:* {days_left} dia(s)

🔗 Acesse o sistema: http://localhost:5000/kanban

_Esta é uma notificação automática do sistema EDU Plataforma._"""
            
            return self.send_message(assignee.whatsapp, message)
            
        except Exception as e:
            print(f"❌ Erro ao enviar lembrete: {str(e)}")
            return False

# Instância global do notificador
whatsapp_notifier = WhatsAppNotifier()

def send_whatsapp_task_notification(task_id, assignee_id):
    """
    Função para enviar notificação WhatsApp de nova tarefa
    """
    return whatsapp_notifier.send_task_assignment_notification(task_id, assignee_id)

def send_whatsapp_status_notification(task_id, assignee_id, new_status):
    """
    Função para enviar notificação WhatsApp de mudança de status
    """
    return whatsapp_notifier.send_task_status_update_notification(task_id, assignee_id, new_status)

def send_whatsapp_deadline_reminder(task_id, assignee_id):
    """
    Função para enviar lembrete de deadline via WhatsApp
    """
    return whatsapp_notifier.send_deadline_reminder(task_id, assignee_id) 