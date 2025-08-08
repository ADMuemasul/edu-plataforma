"""
Teste manual para verificar se o Access Token está funcionando
"""

import requests
import json

def test_token_manual():
    """Testa o token manualmente"""
    
    print("🔍 TESTE MANUAL DO ACCESS TOKEN")
    print("=" * 50)
    
    # Configurações
    phone_number_id = "773901892465790"
    access_token = "EAAbrx23BXEABPIuxsSJPIGDfDLmVfQggU5xeUiZCLNXfrPZAi4y69wQU0FoXS24StHXheZCkqSaM5mtniCbFFCn4La0wfaLpI2Ocyed3iylZAFNtp0gEIMaVBILSiWbPbk8JD8PaOenYvDuLCZChI8EZBRB1ICFsDLYT6jKGGCQ4R0EDSQOcMOf2HIW0Pun8PUTuGL9WZAco39D8XHifNNuyoS3z8q9hZCNhRjZAtfHANjZASIUAZDZD"
    
    # URL da API
    url = f"https://graph.facebook.com/v22.0/{phone_number_id}/messages"
    
    # Headers
    headers = {
        'Authorization': f'Bearer {access_token}',
        'Content-Type': 'application/json'
    }
    
    # Payload de teste
    payload = {
        "messaging_product": "whatsapp",
        "to": "5599984738903",  # Seu número sem formatação
        "type": "text",
        "text": {
            "body": "🧪 Teste manual do token - EDU PLATAFORMA"
        }
    }
    
    print(f"📱 Phone Number ID: {phone_number_id}")
    print(f"🔑 Access Token: {access_token[:20]}...")
    print(f"📞 Número de teste: 5599984738903")
    print(f"\n🚀 Enviando requisição...")
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        
        print(f"📊 Status Code: {response.status_code}")
        print(f"📄 Response: {response.text}")
        
        if response.status_code == 200:
            print("✅ TOKEN FUNCIONANDO!")
            print("🎉 Sistema pronto para uso!")
        else:
            print("❌ TOKEN INVÁLIDO OU EXPIRADO")
            print("🔧 Precisa gerar novo token no Facebook Developer Console")
            
    except Exception as e:
        print(f"❌ Erro na requisição: {str(e)}")

def show_instructions():
    """Mostra instruções para gerar novo token"""
    
    print(f"\n📋 INSTRUÇÕES PARA GERAR NOVO TOKEN:")
    print("=" * 50)
    print("1. Acesse: https://developers.facebook.com")
    print("2. Vá em seu app > WhatsApp > API Setup")
    print("3. Clique em 'Generate access token'")
    print("4. Copie o novo token")
    print("5. Execute este script novamente com o novo token")
    print("\n💡 Dica: Tokens expiram em 60 dias")
    print("💡 Dica: Use token 'Permanent' se possível")

if __name__ == "__main__":
    test_token_manual()
    show_instructions() 