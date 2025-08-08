"""
Script para configurar as credenciais do WhatsApp Business API
"""

import os

def create_env_file():
    """Cria o arquivo .env com as credenciais do WhatsApp"""
    
    env_content = """# Configurações do WhatsApp Business API
WHATSAPP_PHONE_NUMBER_ID=765108636680587
WHATSAPP_ACCESS_TOKEN=EAAbrx23BXEABPIuxsSJPIGDfDLmVfQggU5xeUiZCLNXfrPZAi4y69wQU0FoXS24StHXheZCkqSaM5mtniCbFFCn4La0wfaLpI2Ocyed3iylZAFNtp0gEIMaVBILSiWbPbk8JD8PaOenYvDuLCZChI8EZBRB1ICFsDLYT6jKGGCQ4R0EDSQOcMOf2HIW0Pun8PUTuGL9WZAco39D8XHifNNuyoS3z8q9hZCNhRjZAtfHANjZASIUAZDZD
WHATSAPP_VERIFY_TOKEN=edu_plataforma_2024_secure_token

# Configurações de notificação
WHATSAPP_ENABLE_NOTIFICATIONS=true
WHATSAPP_ENABLE_DAILY_SUMMARY=true
WHATSAPP_ENABLE_DEADLINE_REMINDERS=true

# Dias antes do deadline para enviar lembretes
WHATSAPP_DEADLINE_REMINDER_DAYS=3
"""
    
    try:
        with open('.env', 'w', encoding='utf-8') as f:
            f.write(env_content)
        
        print("✅ Arquivo .env criado com sucesso!")
        print("📱 Credenciais do WhatsApp configuradas:")
        print(f"   • Phone Number ID: 765108636680587")
        print(f"   • Access Token: EAAbrx23BXEABPIuxsSJPIGDfDLmVfQggU5xeUiZCLNXfrPZAi4y69wQU0FoXS24StHXheZCkqSaM5mtniCbFFCn4La0wfaLpI2Ocyed3iylZAFNtp0gEIMaVBILSiWbPbk8JD8PaOenYvDuLCZChI8EZBRB1ICFsDLYT6jKGGCQ4R0EDSQOcMOf2HIW0Pun8PUTuGL9WZAco39D8XHifNNuyoS3z8q9hZCNhRjZAtfHANjZASIUAZDZD")
        print(f"   • Verify Token: edu_plataforma_2024_secure_token")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro ao criar arquivo .env: {str(e)}")
        return False

if __name__ == "__main__":
    print("🔧 Configurando credenciais do WhatsApp Business API...")
    success = create_env_file()
    
    if success:
        print("\n🎉 Configuração concluída!")
        print("📝 Agora execute: python test_whatsapp.py")
    else:
        print("\n❌ Falha na configuração") 