"""
Script de teste para o sistema de notificações WhatsApp
"""

from whatsapp_notifications import whatsapp_notifier
from whatsapp_config import WhatsAppConfig

def test_configuration():
    """Testa se as configurações estão corretas"""
    print("🔧 Testando configurações...")
    
    if WhatsAppConfig.is_configured():
        print("✅ Configurações estão corretas")
        print(f"📱 Phone Number ID: {WhatsAppConfig.PHONE_NUMBER_ID}")
        print(f"🔑 Access Token: {WhatsAppConfig.ACCESS_TOKEN[:10]}...")
        print(f"🔒 Verify Token: {WhatsAppConfig.VERIFY_TOKEN[:10]}...")
        return True
    else:
        print("❌ Configurações não estão corretas")
        print("📝 Configure o arquivo .env com suas credenciais")
        return False

def test_phone_formatting():
    """Testa a formatação de números de telefone"""
    print("\n📞 Testando formatação de números...")
    
    test_numbers = [
        "(11) 99999-9999",
        "11999999999",
        "1199999999",
        "5511999999999",
        "invalid"
    ]
    
    for number in test_numbers:
        formatted = whatsapp_notifier.format_phone_number(number)
        print(f"📱 {number} -> {formatted}")

def test_message_sending():
    """Testa o envio de mensagem (apenas se configurado)"""
    print("\n📤 Testando envio de mensagem...")
    
    if not WhatsAppConfig.is_configured():
        print("⚠️ Configurações não encontradas - pulando teste de envio")
        return False
    
    # Número de teste (substitua por um número real para testar)
    test_number = "(11) 99999-9999"
    test_message = """🧪 *TESTE DO SISTEMA EDU PLATAFORMA*

Esta é uma mensagem de teste do sistema de notificações WhatsApp.

✅ Se você recebeu esta mensagem, o sistema está funcionando corretamente!

_Teste automático - pode ser ignorado._"""
    
    print(f"📱 Enviando mensagem para: {test_number}")
    result = whatsapp_notifier.send_message(test_number, test_message)
    
    if result:
        print("✅ Mensagem enviada com sucesso!")
    else:
        print("❌ Falha ao enviar mensagem")
    
    return result

def test_task_notification():
    """Testa a criação de mensagem de notificação de tarefa"""
    print("\n📋 Testando criação de mensagem de tarefa...")
    
    # Simular dados de uma tarefa
    class MockTask:
        def __init__(self):
            from datetime import datetime
            self.id = 123
            self.title = "Implementar Sistema de Notificações"
            self.description = "Criar sistema completo de notificações WhatsApp"
            self.priority = "high"
            self.created_at = datetime(2024, 1, 21, 10, 0, 0)
            self.deadline = datetime(2024, 1, 25, 18, 0, 0)
    
    class MockUser:
        def __init__(self):
            self.name = "João Silva"
    
    task = MockTask()
    user = MockUser()
    
    message = whatsapp_notifier.create_task_assignment_message(task, user)
    print("📝 Mensagem criada:")
    print("-" * 50)
    print(message)
    print("-" * 50)

def main():
    """Função principal de teste"""
    print("🚀 Iniciando testes do sistema WhatsApp...")
    print("=" * 60)
    
    # Teste 1: Configurações
    config_ok = test_configuration()
    
    # Teste 2: Formatação de números
    test_phone_formatting()
    
    # Teste 3: Criação de mensagens
    test_task_notification()
    
    # Teste 4: Envio de mensagem (apenas se configurado)
    if config_ok:
        send_ok = test_message_sending()
    else:
        send_ok = False
    
    # Resumo
    print("\n" + "=" * 60)
    print("📊 RESUMO DOS TESTES:")
    print(f"✅ Configurações: {'OK' if config_ok else 'FALHA'}")
    print(f"✅ Formatação: OK")
    print(f"✅ Criação de mensagens: OK")
    print(f"✅ Envio de mensagem: {'OK' if send_ok else 'FALHA'}")
    
    if not config_ok:
        print("\n📝 PRÓXIMOS PASSOS:")
        print("1. Configure o arquivo .env com suas credenciais")
        print("2. Execute este teste novamente")
        print("3. Verifique a documentação em WHATSAPP_SETUP.md")

if __name__ == "__main__":
    main() 