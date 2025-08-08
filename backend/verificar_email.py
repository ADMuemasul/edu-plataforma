#!/usr/bin/env python3
"""
Verificar status do sistema de email
"""

from email_notifications import email_notifier

print("🔍 VERIFICANDO SISTEMA DE EMAIL")
print("="*40)

print(f"✅ Habilitado: {email_notifier.enabled}")
print(f"📧 Email: {email_notifier.sender_email}")
print(f"🔐 Senha configurada: {'Sim' if email_notifier.sender_password else 'Não'}")
print(f"🌐 Servidor: {email_notifier.smtp_server}:{email_notifier.smtp_port}")

if email_notifier.enabled:
    print("\n🧪 Testando conexão...")
    try:
        result = email_notifier.test_email_configuration()
        print(f"✅ Conexão: {'OK' if result else 'FALHA'}")
    except Exception as e:
        print(f"❌ Erro no teste: {str(e)}")
else:
    print("❌ Sistema de email não está habilitado")

print("\n📋 Verificando integração com Kanban...")
try:
    from kanban import KanbanTask
    print("✅ Módulo Kanban importado com sucesso")
except Exception as e:
    print(f"❌ Erro ao importar Kanban: {str(e)}")

print("\n🎯 Sistema pronto para uso!") 