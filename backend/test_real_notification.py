"""
Teste real de envio de notificação WhatsApp
"""

from whatsapp_notifications import whatsapp_notifier

def test_real_notification():
    """Testa o envio real de uma notificação"""
    
    print("🧪 TESTANDO ENVIO REAL DE NOTIFICAÇÃO WHATSAPP")
    print("=" * 60)
    
    # Número de teste (seu WhatsApp)
    test_number = "(55) 98858-5269"
    
    # Mensagem de teste
    test_message = """🧪 *TESTE DO SISTEMA EDU PLATAFORMA*

Esta é uma mensagem de teste do sistema de notificações WhatsApp.

✅ Se você recebeu esta mensagem, o sistema está funcionando perfeitamente!

🎉 Parabéns! As notificações automáticas estão ativas!

_Teste automático - pode ser ignorado._"""
    
    print(f"📱 Enviando mensagem para: {test_number}")
    print("⏳ Aguarde...")
    
    # Tentar enviar
    result = whatsapp_notifier.send_message(test_number, test_message)
    
    if result:
        print("✅ MENSAGEM ENVIADA COM SUCESSO!")
        print("📱 Verifique seu WhatsApp: (55) 98858-5269")
    else:
        print("❌ FALHA NO ENVIO")
        print("🔍 Verifique:")
        print("   • Se o número está correto")
        print("   • Se as credenciais estão válidas")
        print("   • Se o número está aprovado para receber mensagens")

if __name__ == "__main__":
    test_real_notification() 