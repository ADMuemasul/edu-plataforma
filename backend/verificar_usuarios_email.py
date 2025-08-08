#!/usr/bin/env python3
"""
Verificar usuários e testar sistema de email
"""

from app import app
from database import User, db
from kanban import KanbanTask
from email_notifications import email_notifier

def verificar_usuarios():
    """Verificar usuários no sistema"""
    with app.app_context():
        print("👥 USUÁRIOS NO SISTEMA")
        print("="*40)
        
        users = User.query.all()
        for user in users:
            print(f"ID: {user.id}, Nome: {user.name}, Email: {user.email}")
        
        print(f"\n📊 Total de usuários: {len(users)}")
        return users

def verificar_tarefas():
    """Verificar tarefas recentes"""
    with app.app_context():
        print("\n📋 TAREFAS RECENTES")
        print("="*30)
        
        tasks = KanbanTask.query.order_by(KanbanTask.id.desc()).limit(5).all()
        for task in tasks:
            assignee = User.query.get(task.assignee_id) if task.assignee_id else None
            creator = User.query.get(task.created_by) if task.created_by else None
            
            print(f"ID: {task.id}")
            print(f"  Título: {task.title}")
            print(f"  Status: {task.status}")
            print(f"  Responsável: {assignee.name if assignee else 'Não atribuído'}")
            print(f"  Criado por: {creator.name if creator else 'Desconhecido'}")
            print(f"  Email responsável: {assignee.email if assignee else 'N/A'}")
            print("  ---")
        
        return tasks

def testar_email_usuario(user_id):
    """Testar email para um usuário específico"""
    with app.app_context():
        user = User.query.get(user_id)
        if not user:
            print(f"❌ Usuário {user_id} não encontrado")
            return False
        
        print(f"\n🧪 TESTANDO EMAIL PARA: {user.name}")
        print(f"📧 Email: {user.email}")
        
        # Criar tarefa de teste
        from datetime import datetime, timedelta
        
        nova_tarefa = KanbanTask(
            title="🧪 Teste de Email - Usuário Específico",
            description="Teste para verificar se o email está sendo enviado para o usuário correto.",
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

def main():
    """Menu principal"""
    print("🔍 VERIFICADOR DE USUÁRIOS E EMAIL")
    print("="*50)
    
    # Verificar usuários
    users = verificar_usuarios()
    
    # Verificar tarefas
    tasks = verificar_tarefas()
    
    # Menu de opções
    while True:
        print("\n📋 Opções:")
        print("1. Testar email para um usuário específico")
        print("2. Verificar usuários novamente")
        print("3. Verificar tarefas novamente")
        print("4. Sair")
        
        opcao = input("\nEscolha uma opção (1-4): ").strip()
        
        if opcao == "1":
            user_id = input("Digite o ID do usuário para testar: ").strip()
            try:
                testar_email_usuario(int(user_id))
            except ValueError:
                print("❌ ID inválido")
        
        elif opcao == "2":
            verificar_usuarios()
        
        elif opcao == "3":
            verificar_tarefas()
        
        elif opcao == "4":
            print("👋 Até logo!")
            break
        
        else:
            print("❌ Opção inválida!")

if __name__ == "__main__":
    main() 