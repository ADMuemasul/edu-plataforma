"""
Teste manual final com token que funcionou no Postman
"""

import requests
import json

def test_final_working():
    """Testa manualmente com token que funcionou"""
    
    print("🎯 TESTE FINAL COM TOKEN FUNCIONANDO")
    print("=" * 50)
    
    # Configuração que funcionou no Postman
    phone_number_id = "765108636680587"
    access_token = "EAAbrx23BXEABPM4V9O50NjwZBv6Fh3wtcqIytWQmhSDrKrBym2aQo254W4qyKbp9aABdnivubKy6qWnZCG1VhrHr7C40nRvs5ZA5JstYvWPDddZAX3zW6duk4U0HlVyPDqMVh4JzALcgZBMLYKWl8P0iAfHQKQHOxCR4JdT8ZAJvcdOL6UUEwKZC9YCMpTvrpeBsB3nGQ8f8Ps72gG8Di79ZA2hKOr4ZCY1v1IEHmZBlMIIn4ZD"
    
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
            "body": "🎉 TESTE FINAL - EDU PLATAFORMA FUNCIONANDO!"
        }
    }
    
    print(f"📱 Phone Number ID: {phone_number_id}")
    print(f"🔑 Access Token: {access_token[:20]}...")
    print(f"📞 Número de teste: 5599984738903")
    print(f"\n🚀 Enviando requisição final...")
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        
        print(f"📊 Status Code: {response.status_code}")
        print(f"📄 Response: {response.text}")
        
        if response.status_code == 200:
            print("✅ MENSAGEM ENVIADA COM SUCESSO!")
            print("🎉 SISTEMA FUNCIONANDO PERFEITAMENTE!")
            return True
        else:
            print("❌ Falha no envio")
            analyze_error(response.text)
            return False
            
    except Exception as e:
        print(f"❌ Erro na requisição: {str(e)}")
        return False

def analyze_error(error_response):
    """Analisa o erro retornado"""
    
    print(f"\n🔍 ANÁLISE DO ERRO:")
    print("=" * 30)
    
    try:
        error_data = json.loads(error_response)
        error = error_data.get('error', {})
        
        error_type = error.get('type', 'Unknown')
        error_code = error.get('code', 'Unknown')
        error_message = error.get('message', 'Unknown error')
        
        print(f"📋 Tipo: {error_type}")
        print(f"🔢 Código: {error_code}")
        print(f"💬 Mensagem: {error_message}")
        
        if "Application has been deleted" in error_message:
            print(f"\n💡 SOLUÇÃO:")
            print("• O app foi deletado ou o token expirou")
            print("• Gere um novo token no Facebook Developer Console")
            print("• Verifique se o app ainda está ativo")
            
    except:
        print("❌ Erro ao analisar resposta")

def test_token_info():
    """Testa informações do token"""
    
    print(f"\n🔍 VERIFICANDO TOKEN")
    print("=" * 50)
    
    access_token = "EAAbrx23BXEABPM4V9O50NjwZBv6Fh3wtcqIytWQmhSDrKrBym2aQo254W4qyKbp9aABdnivubKy6qWnZCG1VhrHr7C40nRvs5ZA5JstYvWPDddZAX3zW6duk4U0HlVyPDqMVh4JzALcgZBMLYKWl8P0iAfHQKQHOxCR4JdT8ZAJvcdOL6UUEwKZC9YCMpTvrpeBsB3nGQ8f8Ps72gG8Di79ZA2hKOr4ZCY1v1IEHmZBlMIIn4ZD"
    
    # Testar token
    url = f"https://graph.facebook.com/v22.0/me?access_token={access_token}"
    
    try:
        response = requests.get(url)
        print(f"📊 Status: {response.status_code}")
        print(f"📄 Response: {response.text}")
        
        if response.status_code == 200:
            print("✅ Token válido!")
        else:
            print("❌ Token inválido ou expirado")
            
    except Exception as e:
        print(f"❌ Erro: {str(e)}")

if __name__ == "__main__":
    success = test_final_working()
    test_token_info()
    
    if not success:
        print(f"\n📋 PRÓXIMOS PASSOS:")
        print("=" * 50)
        print("1. Verifique se o app ainda está ativo")
        print("2. Gere um novo token se necessário")
        print("3. Confirme se o número de teste está funcionando")
        print("4. Teste novamente no Postman primeiro") 