"""
Script para enviar lembretes de deadline via WhatsApp
Pode ser executado via cron job ou agendador de tarefas
"""

from datetime import datetime, timedelta
from database import db, KanbanTask, User
from whatsapp_notifications import send_whatsapp_deadline_reminder
from app import app

def check_deadlines():
    """
    Verifica tarefas com deadline próximo e envia lembretes
    """
    try:
        with app.app_context():
            # Buscar tarefas com deadline nos próximos 3 dias ou vencidas
            now = datetime.now()
            three_days_from_now = now + timedelta(days=3)
            
            # Tarefas com deadline próximo ou vencidas
            tasks = KanbanTask.query.filter(
                KanbanTask.deadline.isnot(None),
                KanbanTask.deadline <= three_days_from_now,
                KanbanTask.status.in_(['todo', 'doing', 'review']),  # Apenas tarefas não concluídas
                KanbanTask.assignee_id.isnot(None)  # Apenas tarefas atribuídas
            ).all()
            
            print(f"🔍 Encontradas {len(tasks)} tarefas com deadline próximo ou vencidas")
            
            sent_count = 0
            for task in tasks:
                try:
                    # Verificar se o usuário tem WhatsApp cadastrado
                    assignee = User.query.get(task.assignee_id)
                    if assignee and assignee.whatsapp:
                        # Enviar lembrete
                        result = send_whatsapp_deadline_reminder(task.id, task.assignee_id)
                        if result:
                            sent_count += 1
                            print(f"✅ Lembrete enviado para {assignee.name} - Tarefa: {task.title}")
                        else:
                            print(f"❌ Falha ao enviar lembrete para {assignee.name} - Tarefa: {task.title}")
                    else:
                        print(f"⚠️ Usuário {task.assignee_id} não possui WhatsApp cadastrado")
                        
                except Exception as e:
                    print(f"❌ Erro ao processar tarefa {task.id}: {str(e)}")
            
            print(f"📊 Resumo: {sent_count} lembretes enviados com sucesso")
            return sent_count
            
    except Exception as e:
        print(f"❌ Erro geral no check_deadlines: {str(e)}")
        return 0

def send_daily_summary():
    """
    Envia resumo diário das tarefas para todos os usuários com WhatsApp
    """
    try:
        with app.app_context():
            # Buscar todos os usuários com WhatsApp cadastrado
            users = User.query.filter(
                User.whatsapp.isnot(None),
                User.whatsapp != '',
                User.ativo == True
            ).all()
            
            print(f"📱 Enviando resumo diário para {len(users)} usuários")
            
            for user in users:
                try:
                    # Buscar tarefas do usuário
                    tasks = KanbanTask.query.filter_by(assignee_id=user.id).all()
                    
                    if tasks:
                        # Criar resumo
                        todo_count = len([t for t in tasks if t.status == 'todo'])
                        doing_count = len([t for t in tasks if t.status == 'doing'])
                        review_count = len([t for t in tasks if t.status == 'review'])
                        done_count = len([t for t in tasks if t.status == 'done'])
                        
                        # Tarefas vencidas
                        overdue_tasks = [t for t in tasks if t.deadline and t.deadline < datetime.now() and t.status != 'done']
                        
                        message = f"""📊 *RESUMO DIÁRIO - EDU PLATAFORMA*

Olá *{user.name}*! Aqui está o resumo das suas atividades:

📋 *Suas Tarefas:*
• A Fazer: {todo_count}
• Em Andamento: {doing_count}
• Em Revisão: {review_count}
• Concluídas: {done_count}

"""
                        
                        if overdue_tasks:
                            message += f"⚠️ *ATENÇÃO:* Você tem {len(overdue_tasks)} tarefa(s) vencida(s)!\n\n"
                        
                        message += """🔗 Acesse o sistema: http://localhost:5000/kanban

_Resumo automático do sistema EDU Plataforma._"""
                        
                        # Enviar mensagem
                        from whatsapp_notifications import whatsapp_notifier
                        result = whatsapp_notifier.send_message(user.whatsapp, message)
                        
                        if result:
                            print(f"✅ Resumo enviado para {user.name}")
                        else:
                            print(f"❌ Falha ao enviar resumo para {user.name}")
                            
                except Exception as e:
                    print(f"❌ Erro ao enviar resumo para {user.name}: {str(e)}")
                    
    except Exception as e:
        print(f"❌ Erro geral no send_daily_summary: {str(e)}")

if __name__ == "__main__":
    print("🚀 Iniciando verificação de deadlines...")
    check_deadlines()
    
    print("\n📊 Enviando resumo diário...")
    send_daily_summary()
    
    print("\n✅ Processo concluído!") 