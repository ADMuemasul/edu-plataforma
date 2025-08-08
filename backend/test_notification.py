from database import User
from kanban import KanbanTask
from app import app
from whatsapp_notifications import whatsapp_notifier

with app.app_context():
    # Buscar a atividade específica
    task = KanbanTask.query.get(71)
    if task:
        print(f"✅ Atividade encontrada: {task.title}")
        print(f"📋 Status: {task.status}")
        print(f"👤 Responsável ID: {task.assignee_id}")
        
        # Buscar o usuário responsável
        assignee = User.query.get(task.assignee_id)
        if assignee:
            print(f"👤 Responsável: {assignee.name}")
            print(f"📱 WhatsApp: {assignee.whatsapp}")
            
            # Criar mensagem de notificação
            message = whatsapp_notifier.create_task_assignment_message(task, assignee)
            print("\n📝 MENSAGEM QUE SERIA ENVIADA:")
            print("-" * 50)
            print(message)
            print("-" * 50)
            
            print(f"\n❌ NOTIFICAÇÃO NÃO ENVIADA: Credenciais do WhatsApp Business não configuradas")
            print("📝 Para ativar, configure o arquivo .env com suas credenciais")
            
        else:
            print("❌ Usuário responsável não encontrado")
    else:
        print("❌ Atividade não encontrada") 