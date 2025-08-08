"""
Teste manual com o novo Access Token
"""

import requests
import json

def test_new_token_manual():
    """Testa o novo token manualmente"""
    
    print("🔍 TESTE MANUAL DO NOVO ACCESS TOKEN")
    print("=" * 50)
    
    # Configurações com novo token
    phone_number_id = "773901892465790"
    new_access_token = "EAAbrx23BXEABPHPZB1c3BGjpRxeJHO6Tvq6ILKnpBDwldcIZAKJj2aZBl4TH5F8bG94byiZAWNRFEnk6sRZB7VmPO5ipwbCakxgZA5IXlnc4AsOZC2Fh88kFPJbVmcvqFJZCi1ZAYsHgNoq8jfpPmyYLZAbz2nV8278CO7eGXCCfULBBcZBuHVNgVEbLDzvwqC1HKr13It3hWa6eSeKWep4dVl03B1K688AQZCItfbSGywXTpYZBlLAZDZD"
    
    # URL da API
    url = f"https://graph.facebook.com/v22.0/{phone_number_id}/messages"
    
    # Headers
    headers = {
        'Authorization': f'Bearer {new_access_token}',
        'Content-Type': 'application/json'
    }
    
    # Payload de teste
    payload = {
        "messaging_product": "whatsapp",
        "to": "5599984738903",  # Seu número sem formatação
        "type": "text",
        "text": {
            "body": "🎉 NOVO TOKEN TESTE - EDU PLATAFORMA FUNCIONANDO!"
        }
    }
    
    print(f"📱 Phone Number ID: {phone_number_id}")
    print(f"🔑 Novo Access Token: {new_access_token[:20]}...")
    print(f"📞 Número de teste: 5599984738903")
    print(f"\n🚀 Enviando requisição com novo token...")
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        
        print(f"📊 Status Code: {response.status_code}")
        print(f"📄 Response: {response.text}")
        
        if response.status_code == 200:
            print("✅ NOVO TOKEN FUNCIONANDO!")
            print("🎉 Sistema pronto para uso!")
            return True
        else:
            print("❌ NOVO TOKEN AINDA COM PROBLEMA")
            print("🔧 Verifique se o token foi gerado corretamente")
            return False
            
    except Exception as e:
        print(f"❌ Erro na requisição: {str(e)}")
        return False

def check_token_info():
    """Verifica informações do token"""
    
    print(f"\n🔍 VERIFICANDO INFORMAÇÕES DO TOKEN")
    print("=" * 50)
    
    new_access_token = "EAAbrx23BXEABPHPZB1c3BGjpRxeJHO6Tvq6ILKnpBDwldcIZAKJj2aZBl4TH5F8bG94byiZAWNRFEnk6sRZB7VmPO5ipwbCakxgZA5IXlnc4AsOZC2Fh88kFPJbVmcvqFJZCi1ZAYsHgNoq8jfpPmyYLZAbz2nV8278CO7eGXCCfULBBcZBuHVNgVEbLDzvwqC1HKr13It3hWa6eSeKWep4dVl03B1K688AQZCItfbSGywXTpYZBlLAZDZD"
    
    # URL para verificar token
    url = f"https://graph.facebook.com/v22.0/me?access_token={new_access_token}"
    
    try:
        response = requests.get(url)
        print(f"📊 Status Code: {response.status_code}")
        print(f"📄 Response: {response.text}")
        
        if response.status_code == 200:
            print("✅ Token válido - informações obtidas")
        else:
            print("❌ Token inválido ou expirado")
            
    except Exception as e:
        print(f"❌ Erro ao verificar token: {str(e)}")

if __name__ == "__main__":
    success = test_new_token_manual()
    check_token_info()
    
    if not success:
        print(f"\n📋 SOLUÇÃO ALTERNATIVA:")
        print("=" * 50)
        print("1. Verifique se o token foi copiado corretamente")
        print("2. Gere um token 'Permanent' se possível")
        print("3. Verifique se o app tem permissões WhatsApp Business")
        print("4. Tente gerar token em outro navegador") 