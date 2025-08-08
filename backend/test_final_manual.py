"""
Teste manual final com token correto do WhatsApp Business
"""

import requests
import json

def test_final_manual():
    """Testa manualmente com configuração final"""
    
    print("🎯 TESTE MANUAL FINAL")
    print("=" * 50)
    
    # Configuração final
    phone_number_id = "773901892465790"
    access_token = "EAAIdwwzDXqcBPIThNZAWRpcaJlFWUyAveMIazzZCmU5DJLv8xpBZAIpZA2geGLWAyFoueIY3hwMnHAeicQspPaA9ou28OC0e8tXQLZC69yCCCFWipQzQYE63UWJGI1zhvx8HmZAZA7M1Only91yiO97ui483VNquonPGNBnxDV8DrHPtwfJ679wd51P1lPw8G8oQsIKeBv13ymOKZAnqRFOzyEkvuh10bSvnUBup6ImiyKpy9gZDZD"
    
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
        
        if "Object with ID" in error_message and "does not exist" in error_message:
            print(f"\n💡 SOLUÇÃO:")
            print("• Verifique se o Phone Number ID está correto")
            print("• Confirme se o número está ativo no WhatsApp Business")
            print("• Verifique se o token tem permissões para este número")
            
        elif "permissions" in error_message:
            print(f"\n💡 SOLUÇÃO:")
            print("• O token não tem permissões suficientes")
            print("• Gere um novo token com permissões WhatsApp Business")
            
    except:
        print("❌ Erro ao analisar resposta")

def test_token_permissions():
    """Testa permissões do token"""
    
    print(f"\n🔍 TESTANDO PERMISSÕES DO TOKEN")
    print("=" * 50)
    
    access_token = "EAAIdwwzDXqcBPIThNZAWRpcaJlFWUyAveMIazzZCmU5DJLv8xpBZAIpZA2geGLWAyFoueIY3hwMnHAeicQspPaA9ou28OC0e8tXQLZC69yCCCFWipQzQYE63UWJGI1zhvx8HmZAZA7M1Only91yiO97ui483VNquonPGNBnxDV8DrHPtwfJ679wd51P1lPw8G8oQsIKeBv13ymOKZAnqRFOzyEkvuh10bSvnUBup6ImiyKpy9gZDZD"
    
    # Testar diferentes endpoints
    endpoints = [
        "me",
        "me/permissions",
        "me/accounts"
    ]
    
    for endpoint in endpoints:
        url = f"https://graph.facebook.com/v22.0/{endpoint}?access_token={access_token}"
        print(f"\n🔗 Testando: {endpoint}")
        
        try:
            response = requests.get(url)
            print(f"📊 Status: {response.status_code}")
            if response.status_code == 200:
                data = response.json()
                print(f"✅ Dados: {json.dumps(data, indent=2)[:200]}...")
            else:
                print(f"❌ Erro: {response.text[:100]}...")
        except Exception as e:
            print(f"❌ Erro: {str(e)}")

if __name__ == "__main__":
    success = test_final_manual()
    test_token_permissions()
    
    if not success:
        print(f"\n📋 PRÓXIMOS PASSOS:")
        print("=" * 50)
        print("1. Verifique se o número está ativo no WhatsApp Business")
        print("2. Confirme se o Phone Number ID está correto")
        print("3. Verifique se o token tem permissões WhatsApp Business")
        print("4. Tente gerar um novo token se necessário") 