"""
Script final para atualizar com token correto do WhatsApp Business
"""

import os
from dotenv import load_dotenv

def update_final_config():
    """Atualiza com configuração final correta"""
    
    print("🎯 ATUALIZANDO CONFIGURAÇÃO FINAL")
    print("=" * 50)
    
    # Configuração correta do WhatsApp Business
    correct_config = {
        'WHATSAPP_PHONE_NUMBER_ID': '773901892465790',
        'WHATSAPP_ACCESS_TOKEN': 'EAAIdwwzDXqcBPIThNZAWRpcaJlFWUyAveMIazzZCmU5DJLv8xpBZAIpZA2geGLWAyFoueIY3hwMnHAeicQspPaA9ou28OC0e8tXQLZC69yCCCFWipQzQYE63UWJGI1zhvx8HmZAZA7M1Only91yiO97ui483VNquonPGNBnxDV8DrHPtwfJ679wd51P1lPw8G8oQsIKeBv13ymOKZAnqRFOzyEkvuh10bSvnUBup6ImiyKpy9gZDZD'
    }
    
    # Carregar configuração atual
    load_dotenv()
    
    # Ler arquivo .env atual
    env_path = '.env'
    if not os.path.exists(env_path):
        print("❌ Arquivo .env não encontrado!")
        return
    
    with open(env_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()
    
    # Atualizar configurações
    updated_lines = []
    for line in lines:
        updated = False
        for key, value in correct_config.items():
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
    
    print(f"\n🎉 CONFIGURAÇÃO FINAL ATUALIZADA!")
    print(f"📱 Phone Number ID: {correct_config['WHATSAPP_PHONE_NUMBER_ID']}")
    print(f"🔑 Access Token: {correct_config['WHATSAPP_ACCESS_TOKEN'][:20]}...")
    
    # Testar imediatamente
    print(f"\n🧪 TESTANDO CONFIGURAÇÃO FINAL...")
    test_final_config()

def test_final_config():
    """Testa a configuração final"""
    try:
        from whatsapp_notifications import whatsapp_notifier
        
        test_message = """🎉 *SISTEMA EDU PLATAFORMA ATIVO!*

✅ WhatsApp Business API configurado
✅ Notificações automáticas funcionando
✅ Token válido e funcionando
✅ Phone Number ID correto

🚀 Sistema 100% operacional!

Agora você receberá notificações automáticas:
• 📋 Novas tarefas atribuídas
• 🔄 Atualizações de status
• ⏰ Lembretes de prazo
• 📊 Resumos diários

_Teste automático - sistema ativo!_"""
        
        # Testar com seu número
        result = whatsapp_notifier.send_message("(99) 98473-8903", test_message)
        
        if result:
            print("✅ MENSAGEM ENVIADA COM SUCESSO!")
            print("🎉 SISTEMA FUNCIONANDO PERFEITAMENTE!")
            print("\n📋 SISTEMA PRONTO:")
            print("1. ✅ WhatsApp Business configurado")
            print("2. ✅ Token válido")
            print("3. ✅ Phone Number ID correto")
            print("4. ✅ Notificações ativas")
            print("5. 🎯 Teste criando uma tarefa no Kanban!")
            print("\n🚀 AGORA É SÓ USAR!")
        else:
            print("❌ Falha no envio - verifique configuração")
            
    except Exception as e:
        print(f"❌ Erro no teste: {str(e)}")

if __name__ == "__main__":
    update_final_config() 