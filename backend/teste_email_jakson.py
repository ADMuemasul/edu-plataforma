#!/usr/bin/env python3
"""
Teste de email para o usuário Jakson
"""

from app import app
from database import User, db
from kanban import KanbanTask
from email_notifications import email_notifier
from datetime import datetime, timedelta

def testar_email_jakson():
    """Testar email para o usuário Jakson"""
    
    with app.app_context():
        # Buscar usuário Jakson
        user = User.query.get(11)  # ID do Jakson
        if not user:
            print("❌ Usuário Jakson não encontrado")
            return False
        
        print(f"🧪 TESTANDO EMAIL PARA: {user.name}")
        print(f"📧 Email: {user.email}")
        
        # Criar tarefa de teste
        nova_tarefa = KanbanTask(
            title="🧪 Teste de Email - Jakson",
            description="Teste para verificar se o email está sendo enviado para o Jakson.",
            status="A Fazer",
            priority="Alta",
            assignee_id=user.id,
            created_by=user.id,
            deadline=datetime.now() + timedelta(days=7),
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        
        db.session.add(nova_tarefa)
        db.session.commit()
        
        print(f"✅ Tarefa criada com ID: {nova_tarefa.id}")
        
        # Testar envio de email
        try:
            result = email_notifier.send_task_assignment_email(nova_tarefa.id, user.id, User, KanbanTask)
            if result:
                print("✅ Email enviado com sucesso!")
                print(f"📧 Verifique: {user.email}")
            else:
                print("❌ Falha ao enviar email")
        except Exception as e:
            print(f"❌ Erro ao enviar email: {str(e)}")
        
        # Limpar tarefa de teste
        db.session.delete(nova_tarefa)
        db.session.commit()
        print("🧹 Tarefa de teste removida")
        
        return True

if __name__ == "__main__":
    testar_email_jakson() 