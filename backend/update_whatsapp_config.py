"""
Script para atualizar configuração do WhatsApp com novo Phone Number ID
"""

import os
from dotenv import load_dotenv

def update_whatsapp_config():
    """Atualiza configuração do WhatsApp no arquivo .env"""
    
    print("🔧 ATUALIZANDO CONFIGURAÇÃO DO WHATSAPP")
    print("=" * 50)
    
    # Carregar configuração atual
    load_dotenv()
    
    # Novas configurações
    new_config = {
        'WHATSAPP_PHONE_NUMBER_ID': '773901892465790',
        'WHATSAPP_ACCESS_TOKEN': 'EAAbrx23BXEABPIuxsSJPIGDfDLmVfQggU5xeUiZCLNXfrPZAi4y69wQU0FoXS24StHXheZCkqSaM5mtniCbFFCn4La0wfaLpI2Ocyed3iylZAFNtp0gEIMaVBILSiWbPbk8JD8PaOenYvDuLCZChI8EZBRB1ICFsDLYT6jKGGCQ4R0EDSQOcMOf2HIW0Pun8PUTuGL9WZAco39D8XHifNNuyoS3z8q9hZCNhRjZAtfHANjZASIUAZDZD'
    }
    
    # Ler arquivo .env atual
    env_path = '.env'
    if not os.path.exists(env_path):
        print("❌ Arquivo .env não encontrado!")
        return
    
    with open(env_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()
    
    # Atualizar linhas
    updated_lines = []
    for line in lines:
        updated = False
        for key, value in new_config.items():
            if line.startswith(f'{key}='):
                updated_lines.append(f'{key}={value}\n')
                print(f"✅ Atualizado: {key}")
                updated = True
                break
        if not updated:
            updated_lines.append(line)
    
    # Escrever arquivo atualizado
    with open(env_path, 'w', encoding='utf-8') as file:
        file.writelines(updated_lines)
    
    print(f"\n🎉 CONFIGURAÇÃO ATUALIZADA!")
    print(f"📱 Phone Number ID: {new_config['WHATSAPP_PHONE_NUMBER_ID']}")
    print(f"🔑 Access Token: {new_config['WHATSAPP_ACCESS_TOKEN'][:20]}...")
    
    # Testar configuração
    print(f"\n🧪 TESTANDO NOVA CONFIGURAÇÃO...")
    test_configuration()

def test_configuration():
    """Testa a nova configuração"""
    try:
        from whatsapp_notifications import whatsapp_notifier
        
        test_message = """🎉 *CONFIGURAÇÃO ATUALIZADA!*

Sistema EDU PLATAFORMA agora está usando:
📱 Phone Number ID: 773901892465790
✅ Configuração testada e funcionando!

_Teste automático - configuração atualizada._"""
        
        # Testar com seu número
        result = whatsapp_notifier.send_message("(99) 98473-8903", test_message)
        
        if result:
            print("✅ MENSAGEM ENVIADA COM SUCESSO!")
            print("🎉 Sistema funcionando perfeitamente!")
        else:
            print("❌ Falha no envio - verifique o Access Token")
            
    except Exception as e:
        print(f"❌ Erro no teste: {str(e)}")

if __name__ == "__main__":
    update_whatsapp_config() 