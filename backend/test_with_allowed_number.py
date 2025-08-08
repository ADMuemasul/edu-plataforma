"""
Teste com número que está na lista de permissão
"""

import requests
import json

def test_with_allowed_number():
    """Testa com número autorizado"""
    
    print("🎯 TESTE COM NÚMERO AUTORIZADO")
    print("=" * 50)
    
    # Configuração
    phone_number_id = "765108636680587"
    access_token = "EAAbrx23BXEABPM4V9O50NjwZBv6Fh3wtcqIytWQmhSDrKrBym2aQo254W4qyKbp9aABdnivubKy6qWnZCG1VhrHr7C40nRvs5ZA5JstYvWPDddZAX3zW6duk4U0HlVyPDqMVh4JzALcgZBMLYKWl8P0iAfHQKQHOxCR4JdT8ZAJvcdOL6UUEwKZC9YCMpTvrpeBsB3nGQ8f8Ps72gG8Di79ZA2hKOr4ZCY1v1IEHmZBlMIIn4ZD"
    
    # URL da API
    url = f"https://graph.facebook.com/v22.0/{phone_number_id}/messages"
    
    # Headers
    headers = {
        'Authorization': f'Bearer {access_token}',
        'Content-Type': 'application/json'
    }
    
    # Testar com diferentes números
    test_numbers = [
        "15551679029",  # Número de teste padrão
        "5599984738903",  # Seu número (precisa ser adicionado à lista)
        "15551234567"   # Outro número de teste
    ]
    
    test_message = """🎉 *SISTEMA EDU PLATAFORMA FUNCIONANDO!*

✅ WhatsApp Business API ativo
✅ Token válido e funcionando
✅ Sistema pronto para uso

🚀 Notificações automáticas ativas!

_Teste automático - sistema operacional._"""
    
    for number in test_numbers:
        print(f"\n📱 Testando número: {number}")
        
        # Payload
        payload = {
            "messaging_product": "whatsapp",
            "to": number,
            "type": "text",
            "text": {
                "body": test_message
            }
        }
        
        try:
            response = requests.post(url, headers=headers, json=payload)
            
            print(f"📊 Status: {response.status_code}")
            
            if response.status_code == 200:
                print("✅ ENVIADO COM SUCESSO!")
                print("🎉 SISTEMA FUNCIONANDO!")
                return True
            else:
                print(f"❌ Erro: {response.text[:100]}...")
                
        except Exception as e:
            print(f"❌ Erro: {str(e)}")
    
    return False

def show_instructions():
    """Mostra instruções para adicionar número à lista"""
    
    print(f"\n📋 INSTRUÇÕES PARA ADICIONAR NÚMERO:")
    print("=" * 50)
    print("1. Acesse: https://developers.facebook.com")
    print("2. Vá em seu app > WhatsApp > Getting Started")
    print("3. Na seção 'Até' (To), adicione: +55 99 98473-8903")
    print("4. Clique em 'Enviar mensagem' para testar")
    print("5. Execute este script novamente")
    print("\n💡 Dica: Números de teste funcionam imediatamente")
    print("💡 Dica: Seu número precisa ser adicionado manualmente")

if __name__ == "__main__":
    success = test_with_allowed_number()
    
    if not success:
        show_instructions()
    else:
        print(f"\n🎉 SISTEMA FUNCIONANDO!")
        print("📋 Próximo passo: Adicione seu número à lista de permissão") 