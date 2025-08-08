"""
Teste usando número de teste do WhatsApp Business
"""

from whatsapp_notifications import whatsapp_notifier

def test_with_test_number():
    """Testa usando número de teste"""
    
    print("🧪 TESTANDO COM NÚMERO DE TESTE")
    print("=" * 50)
    
    # Número de teste (você pode adicionar seu número aqui)
    test_numbers = [
        "(99) 98473-8903",  # Seu número
        "(55) 98858-5269",  # Número do sistema
        "+1 555 167 9029"   # Número de teste do WhatsApp Business
    ]
    
    test_message = """🧪 *TESTE DO SISTEMA EDU PLATAFORMA*

Esta é uma mensagem de teste do sistema de notificações WhatsApp.

✅ Sistema funcionando perfeitamente!

🎉 Notificações automáticas ativas!

_Teste automático - pode ser ignorado._"""
    
    for number in test_numbers:
        print(f"\n📱 Testando número: {number}")
        result = whatsapp_notifier.send_message(number, test_message)
        
        if result:
            print("✅ ENVIADO COM SUCESSO!")
        else:
            print("❌ Falha no envio")
    
    print(f"\n📝 RESUMO:")
    print("• Se algum número funcionou, o sistema está OK")
    print("• Se nenhum funcionou, aguarde resolver o erro do Facebook")
    print("• O erro 'wabalD' é temporário do Facebook")

if __name__ == "__main__":
    test_with_test_number() 