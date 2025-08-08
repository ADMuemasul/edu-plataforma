#!/usr/bin/env python3
"""
Teste do sistema de email avançado
"""

from app import app
from database import User, db
from kanban import KanbanTask
from email_notifications_avancado import email_notifier_avancado
from datetime import datetime, timedelta

def testar_email_avancado():
    """Testar o sistema de email avançado"""
    with app.app_context():
        print("🧪 TESTANDO SISTEMA DE EMAIL AVANÇADO")
        print("="*45)
        
        # Buscar usuário Jakson
        jakson = User.query.get(11)
        if not jakson:
            print("❌ Usuário Jakson não encontrado")
            return False
        
        print(f"👤 Testando com: {jakson.name} ({jakson.email})")
        
        # Criar tarefa de teste
        nova_tarefa = KanbanTask(
            title="🧪 Teste Email Avançado - Anti-Spam",
            description="Teste do sistema de email avançado com headers anti-spam melhorados",
            status="todo",
            priority="high",
            assignee_id=jakson.id,
            created_by=5,  # Mateus
            deadline=datetime.now() + timedelta(days=7),
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        
        db.session.add(nova_tarefa)
        db.session.commit()
        
        print(f"✅ Tarefa criada: {nova_tarefa.id}")
        
        # Testar envio de email avançado
        print("\n📧 Enviando email avançado...")
        result = email_notifier_avancado.send_task_assignment_email_avancado(
            nova_tarefa.id, 
            jakson.id, 
            User, 
            KanbanTask
        )
        
        if result:
            print("✅ Email avançado enviado com sucesso!")
            print(f"📧 Verifique: {jakson.email}")
            print("🎯 Este email deve chegar na caixa principal (não spam)")
        else:
            print("❌ Falha ao enviar email avançado")
        
        # Limpar tarefa de teste
        db.session.delete(nova_tarefa)
        db.session.commit()
        print("🧹 Tarefa de teste removida")
        
        return result

def comparar_sistemas():
    """Comparar sistema antigo vs avançado"""
    print("\n🔄 COMPARANDO SISTEMAS DE EMAIL")
    print("="*35)
    
    print("📧 Sistema Antigo:")
    print("  • Headers básicos anti-spam")
    print("  • Template HTML simples")
    print("  • Método send_message()")
    
    print("\n📧 Sistema Avançado:")
    print("  • Headers anti-spam avançados")
    print("  • Message-ID único")
    print("  • Template HTML profissional")
    print("  • Headers de reputação")
    print("  • Configurações SSL otimizadas")
    print("  • Timeout aumentado")
    print("  • Headers de autenticação")

if __name__ == "__main__":
    testar_email_avancado()
    comparar_sistemas() 