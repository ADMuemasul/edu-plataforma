#!/usr/bin/env python3
"""
Configuração de Email para EDU Plataforma
"""

import os

# Configurações de Email
EMAIL_SENDER = "suport.newplataforma@gmail.com"
EMAIL_PASSWORD = "hxnt niah mepn zcxm"

# Definir variáveis de ambiente
os.environ['EMAIL_SENDER'] = EMAIL_SENDER
os.environ['EMAIL_PASSWORD'] = EMAIL_PASSWORD

print("✅ Configuração de email carregada:")
print(f"📧 Email: {EMAIL_SENDER}")
print(f"🔐 Senha: {'*' * len(EMAIL_PASSWORD)}")
print("🚀 Sistema de notificações por email habilitado!") 