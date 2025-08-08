"""
Configurações para WhatsApp Business API
"""

import os
from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()

class WhatsAppConfig:
    # Configurações da API do WhatsApp Business
    API_URL = "https://graph.facebook.com/v17.0"
    
    # Credenciais (substitua pelos seus valores reais)
    PHONE_NUMBER_ID = os.getenv('WHATSAPP_PHONE_NUMBER_ID', 'SEU_PHONE_NUMBER_ID')
    ACCESS_TOKEN = os.getenv('WHATSAPP_ACCESS_TOKEN', 'SEU_ACCESS_TOKEN')
    VERIFY_TOKEN = os.getenv('WHATSAPP_VERIFY_TOKEN', 'SEU_VERIFY_TOKEN')
    
    # Configurações de notificação
    ENABLE_NOTIFICATIONS = os.getenv('WHATSAPP_ENABLE_NOTIFICATIONS', 'true').lower() == 'true'
    ENABLE_DAILY_SUMMARY = os.getenv('WHATSAPP_ENABLE_DAILY_SUMMARY', 'true').lower() == 'true'
    ENABLE_DEADLINE_REMINDERS = os.getenv('WHATSAPP_ENABLE_DEADLINE_REMINDERS', 'true').lower() == 'true'
    
    # Configurações de lembretes
    DEADLINE_REMINDER_DAYS = int(os.getenv('WHATSAPP_DEADLINE_REMINDER_DAYS', '3'))
    
    @classmethod
    def is_configured(cls):
        """
        Verifica se as credenciais estão configuradas
        """
        return (
            cls.PHONE_NUMBER_ID != 'SEU_PHONE_NUMBER_ID' and
            cls.ACCESS_TOKEN != 'SEU_ACCESS_TOKEN' and
            cls.VERIFY_TOKEN != 'SEU_VERIFY_TOKEN'
        )
    
    @classmethod
    def get_headers(cls):
        """
        Retorna os headers para as requisições da API
        """
        return {
            "Authorization": f"Bearer {cls.ACCESS_TOKEN}",
            "Content-Type": "application/json"
        } 