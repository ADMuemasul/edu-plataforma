#!/usr/bin/env python3
"""
Teste de criação de tarefa com notificação por email
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import app
from database import db, User
from kanban import KanbanTask
from email_notifications import email_notifier
from datetime import datetime, timedelta

def testar_criacao_tarefa():
    """Testar criação de tarefa com email"""
    
    with app.app_context():
        print("🧪 TESTANDO CRIAÇÃO DE TAREFA COM EMAIL")
        print("="*50)
        
        # Buscar um usuário para atribuir
        try:
            usuario = User.query.first()
            if not usuario:
                print("❌ Nenhum usuário encontrado no banco")
                return False
            
            print(f"👤 Usuário encontrado: {usuario.name} ({usuario.email})")
            
            # Criar tarefa de teste
            nova_tarefa = KanbanTask(
                title="🧪 Teste de Email - Atividade",
                description="Esta é uma atividade de teste para verificar se o sistema de email está funcionando corretamente.",
                status="A Fazer",
                priority="Alta",
                assignee_id=usuario.id,
                created_by=usuario.id,
                deadline=datetime.now() + timedelta(days=7),
                created_at=datetime.now(),
                updated_at=datetime.now()
            )
            
            print("📝 Criando tarefa de teste...")
            db.session.add(nova_tarefa)
            db.session.commit()
            
            print(f"✅ Tarefa criada com ID: {nova_tarefa.id}")
            
            # Testar envio de email
            print("📧 Testando envio de email...")
            try:
                result = email_notifier.send_task_assignment_email(nova_tarefa.id, usuario.id, User, KanbanTask)
                if result:
                    print("✅ Email enviado com sucesso!")
                    print(f"📧 Verifique a caixa de entrada de: {usuario.email}")
                else:
                    print("❌ Falha ao enviar email")
            except Exception as e:
                print(f"❌ Erro ao enviar email: {str(e)}")
            
            # Limpar tarefa de teste
            print("🧹 Removendo tarefa de teste...")
            db.session.delete(nova_tarefa)
            db.session.commit()
            print("✅ Tarefa de teste removida")
            
            return True
            
        except Exception as e:
            print(f"❌ Erro durante o teste: {str(e)}")
            return False

if __name__ == "__main__":
    testar_criacao_tarefa() 