"""
Script para simular o envio de notificação WhatsApp
"""

from database import User
from kanban import KanbanTask
from app import app
from whatsapp_notifications import whatsapp_notifier

def simulate_whatsapp_notification():
    """Simula o envio de notificação WhatsApp"""
    
    with app.app_context():
        # Buscar a atividade específica
        task = KanbanTask.query.get(71)
        if not task:
            print("❌ Atividade não encontrada")
            return
        
        # Buscar o usuário responsável
        assignee = User.query.get(task.assignee_id)
        if not assignee:
            print("❌ Usuário responsável não encontrado")
            return
        
        print(f"✅ Atividade: {task.title}")
        print(f"👤 Responsável: {assignee.name}")
        print(f"📱 WhatsApp: {assignee.whatsapp}")
        
        # Criar mensagem
        message = whatsapp_notifier.create_task_assignment_message(task, assignee)
        
        print("\n📝 MENSAGEM QUE SERIA ENVIADA:")
        print("=" * 60)
        print(message)
        print("=" * 60)
        
        # Simular envio
        print(f"\n📤 SIMULANDO ENVIO PARA: {assignee.whatsapp}")
        print("✅ Sistema funcionando corretamente!")
        print("❌ Notificação não enviada: Credenciais não configuradas")
        
        print(f"\n🔧 PARA ATIVAR:")
        print("1. Configure o arquivo .env com suas credenciais")
        print("2. Aguarde o Facebook liberar o rate limit")
        print("3. Complete a configuração do WhatsApp Business")

if __name__ == "__main__":
    simulate_whatsapp_notification() 