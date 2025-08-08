#!/usr/bin/env python3
"""
Verificar se o email foi enviado
"""

from app import app
from database import User, db
from kanban import KanbanTask

def verificar_tarefa_criada():
    """Verificar se a tarefa foi criada e se o email foi enviado"""
    with app.app_context():
        print("🔍 VERIFICANDO TAREFA CRIADA")
        print("="*30)
        
        # Buscar a tarefa mais recente
        tarefa = KanbanTask.query.order_by(KanbanTask.id.desc()).first()
        if tarefa:
            print(f"📋 Tarefa encontrada:")
            print(f"   ID: {tarefa.id}")
            print(f"   Título: {tarefa.title}")
            print(f"   Status: {tarefa.status}")
            print(f"   Criado por: {tarefa.creator.name if tarefa.creator else 'N/A'}")
            print(f"   Responsável: {tarefa.assignee.name if tarefa.assignee else 'N/A'}")
            print(f"   Email responsável: {tarefa.assignee.email if tarefa.assignee else 'N/A'}")
            print(f"   Data criação: {tarefa.created_at}")
            print(f"   Deadline: {tarefa.deadline}")
            
            if tarefa.assignee:
                print(f"\n📧 Email do responsável: {tarefa.assignee.email}")
                print("✅ Verifique a caixa de entrada deste email!")
            else:
                print("⚠️ Nenhum responsável atribuído")
        else:
            print("❌ Nenhuma tarefa encontrada")

def listar_usuarios():
    """Listar usuários para verificar emails"""
    with app.app_context():
        print("\n👥 USUÁRIOS DO SISTEMA")
        print("="*25)
        
        usuarios = User.query.all()
        for user in usuarios:
            print(f"ID {user.id}: {user.name} - {user.email} - {user.tipo_usuario}")

if __name__ == "__main__":
    verificar_tarefa_criada()
    listar_usuarios() 