"""
Script para encontrar o Phone Number ID correto
"""

import requests
import json

def find_phone_number_id():
    """Encontra o Phone Number ID correto"""
    
    print("🔍 PROCURANDO PHONE NUMBER ID CORRETO")
    print("=" * 50)
    
    access_token = "EAAbrx23BXEABPHPZB1c3BGjpRxeJHO6Tvq6ILKnpBDwldcIZAKJj2aZBl4TH5F8bG94byiZAWNRFEnk6sRZB7VmPO5ipwbCakxgZA5IXlnc4AsOZC2Fh88kFPJbVmcvqFJZCi1ZAYsHgNoq8jfpPmyYLZAbz2nV8278CO7eGXCCfULBBcZBuHVNgVEbLDzvwqC1HKr13It3hWa6eSeKWep4dVl03B1K688AQZCItfbSGywXTpYZBlLAZDZD"
    
    # URL para buscar números de telefone
    url = f"https://graph.facebook.com/v22.0/me/phone_numbers?access_token={access_token}"
    
    print(f"🔑 Token: {access_token[:20]}...")
    print(f"🔗 URL: {url}")
    print(f"\n🚀 Buscando números de telefone...")
    
    try:
        response = requests.get(url)
        
        print(f"📊 Status Code: {response.status_code}")
        print(f"📄 Response: {response.text}")
        
        if response.status_code == 200:
            data = response.json()
            print("\n✅ NÚMEROS ENCONTRADOS:")
            print("=" * 30)
            
            if 'data' in data and data['data']:
                for phone in data['data']:
                    print(f"📱 Phone Number ID: {phone.get('id')}")
                    print(f"📞 Número: {phone.get('phone_number')}")
                    print(f"🔗 Verificação: {phone.get('verification_status')}")
                    print(f"📋 Qualidade: {phone.get('quality_rating')}")
                    print("-" * 30)
            else:
                print("❌ Nenhum número encontrado")
                
        else:
            print("❌ Erro ao buscar números")
            
    except Exception as e:
        print(f"❌ Erro na requisição: {str(e)}")

def test_alternative_endpoints():
    """Testa endpoints alternativos"""
    
    print(f"\n🔍 TESTANDO ENDPOINTS ALTERNATIVOS")
    print("=" * 50)
    
    access_token = "EAAbrx23BXEABPHPZB1c3BGjpRxeJHO6Tvq6ILKnpBDwldcIZAKJj2aZBl4TH5F8bG94byiZAWNRFEnk6sRZB7VmPO5ipwbCakxgZA5IXlnc4AsOZC2Fh88kFPJbVmcvqFJZCi1ZAYsHgNoq8jfpPmyYLZAbz2nV8278CO7eGXCCfULBBcZBuHVNgVEbLDzvwqC1HKr13It3hWa6eSeKWep4dVl03B1K688AQZCItfbSGywXTpYZBlLAZDZD"
    
    # Testar diferentes endpoints
    endpoints = [
        "me/phone_numbers",
        "me/whatsapp_business_account",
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
    find_phone_number_id()
    test_alternative_endpoints() 