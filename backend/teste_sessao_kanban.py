#!/usr/bin/env python3
"""
Teste de sessão e criação de tarefas no Kanban
"""

from app import app
from database import User, db
from kanban import KanbanTask
from email_notifications import email_notifier
from datetime import datetime, timedelta
from flask import session

def verificar_sessao():
    """Verificar status da sessão"""
    with app.app_context():
        print("🔍 VERIFICANDO SESSÃO")
        print("="*30)
        
        # Verificar se há sessão ativa
        if 'user_id' in session:
            user_id = session['user_id']
            print(f"✅ Sessão ativa - User ID: {user_id}")
            
            # Buscar usuário
            user = User.query.get(user_id)
            if user:
                print(f"👤 Usuário: {user.name}")
                print(f"📧 Email: {user.email}")
                print(f"🔑 Tipo: {user.tipo_usuario}")
                print(f"👑 Admin: {user.is_admin()}")
                return user
            else:
                print("❌ Usuário não encontrado no banco")
                return None
        else:
            print("❌ Nenhuma sessão ativa")
            return None

def simular_login(user_id):
    """Simular login de um usuário"""
    with app.app_context():
        print(f"\n🔐 SIMULANDO LOGIN - User ID: {user_id}")
        
        # Buscar usuário
        user = User.query.get(user_id)
        if not user:
            print("❌ Usuário não encontrado")
            return False
        
        # Simular sessão
        session['user_id'] = user_id
        print(f"✅ Login simulado para: {user.name}")
        print(f"👑 Admin: {user.is_admin()}")
        return True

def testar_criacao_tarefa_com_sessao():
    """Testar criação de tarefa com sessão ativa"""
    with app.app_context():
        print("\n🧪 TESTANDO CRIAÇÃO DE TAREFA COM SESSÃO")
        print("="*45)
        
        # Verificar sessão atual
        user = verificar_sessao()
        if not user:
            print("❌ Nenhuma sessão ativa")
            return False
        
        # Buscar usuário para atribuir (Jakson)
        assignee = User.query.get(11)  # ID do Jakson
        if not assignee:
            print("❌ Usuário Jakson não encontrado")
            return False
        
        print(f"📧 Atribuindo para: {assignee.name} ({assignee.email})")
        
        # Criar tarefa de teste
        nova_tarefa = KanbanTask(
            title="🧪 Teste Sessão - Email Automático",
            description="Teste para verificar se o email é enviado com sessão ativa",
            status="todo",
            priority="high",
            assignee_id=assignee.id,
            created_by=user.id,
            deadline=datetime.now() + timedelta(days=7),
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        
        db.session.add(nova_tarefa)
        db.session.commit()
        
        print(f"✅ Tarefa criada com ID: {nova_tarefa.id}")
        print(f"👤 Criado por: {user.name}")
        print(f"📧 Responsável: {assignee.name}")
        
        # Testar envio de email
        print("\n📧 Testando envio de email...")
        try:
            result = email_notifier.send_task_assignment_email(nova_tarefa.id, assignee.id, User, KanbanTask)
            if result:
                print("✅ Email enviado com sucesso!")
                print(f"📧 Verifique: {assignee.email}")
            else:
                print("❌ Falha ao enviar email")
        except Exception as e:
            print(f"❌ Erro ao enviar email: {str(e)}")
        
        # Limpar tarefa de teste
        db.session.delete(nova_tarefa)
        db.session.commit()
        print("🧹 Tarefa de teste removida")
        
        return True

def testar_diferentes_usuarios():
    """Testar com diferentes usuários"""
    with app.app_context():
        print("\n👥 TESTANDO DIFERENTES USUÁRIOS")
        print("="*35)
        
        # Listar usuários admin
        admins = User.query.filter_by(tipo_usuario='admin').all()
        print(f"👑 Usuários admin encontrados: {len(admins)}")
        
        for admin in admins:
            print(f"  • ID {admin.id}: {admin.name} ({admin.email})")
        
        # Testar com o primeiro admin
        if admins:
            admin = admins[0]
            print(f"\n🧪 Testando com admin: {admin.name}")
            
            # Simular login
            session['user_id'] = admin.id
            
            # Testar criação
            testar_criacao_tarefa_com_sessao()
        else:
            print("❌ Nenhum usuário admin encontrado")

def main():
    """Menu principal"""
    print("🔍 TESTE DE SESSÃO E KANBAN")
    print("="*35)
    
    while True:
        print("\n📋 Opções:")
        print("1. Verificar sessão atual")
        print("2. Simular login (Mateus)")
        print("3. Simular login (Jakson)")
        print("4. Testar criação de tarefa")
        print("5. Testar diferentes usuários")
        print("6. Sair")
        
        opcao = input("\nEscolha uma opção (1-6): ").strip()
        
        if opcao == "1":
            verificar_sessao()
            
        elif opcao == "2":
            simular_login(5)  # ID do Mateus
            
        elif opcao == "3":
            simular_login(11)  # ID do Jakson
            
        elif opcao == "4":
            testar_criacao_tarefa_com_sessao()
            
        elif opcao == "5":
            testar_diferentes_usuarios()
            
        elif opcao == "6":
            print("👋 Até logo!")
            break
            
        else:
            print("❌ Opção inválida!")

if __name__ == "__main__":
    main() 