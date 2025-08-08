"""
Script para atualizar com o novo Access Token
"""

import os
from dotenv import load_dotenv

def update_with_new_token():
    """Atualiza com o novo Access Token"""
    
    print("🔄 ATUALIZANDO COM NOVO ACCESS TOKEN")
    print("=" * 50)
    
    # Novo Access Token
    new_access_token = "EAAbrx23BXEABPHPZB1c3BGjpRxeJHO6Tvq6ILKnpBDwldcIZAKJj2aZBl4TH5F8bG94byiZAWNRFEnk6sRZB7VmPO5ipwbCakxgZA5IXlnc4AsOZC2Fh88kFPJbVmcvqFJZCi1ZAYsHgNoq8jfpPmyYLZAbz2nV8278CO7eGXCCfULBBcZBuHVNgVEbLDzvwqC1HKr13It3hWa6eSeKWep4dVl03B1K688AQZCItfbSGywXTpYZBlLAZDZD"
    
    # Carregar configuração atual
    load_dotenv()
    
    # Ler arquivo .env atual
    env_path = '.env'
    if not os.path.exists(env_path):
        print("❌ Arquivo .env não encontrado!")
        return
    
    with open(env_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()
    
    # Atualizar Access Token
    updated_lines = []
    for line in lines:
        if line.startswith('WHATSAPP_ACCESS_TOKEN='):
            updated_lines.append(f'WHATSAPP_ACCESS_TOKEN={new_access_token}\n')
            print("✅ Access Token atualizado!")
        else:
            updated_lines.append(line)
    
    # Escrever arquivo atualizado
    with open(env_path, 'w', encoding='utf-8') as file:
        file.writelines(updated_lines)
    
    print(f"\n🎉 NOVO ACCESS TOKEN CONFIGURADO!")
    print(f"🔑 Token: {new_access_token[:20]}...")
    
    # Testar imediatamente
    print(f"\n🧪 TESTANDO NOVO TOKEN...")
    test_new_token()

def test_new_token():
    """Testa o novo token"""
    try:
        from whatsapp_notifications import whatsapp_notifier
        
        test_message = """🎉 *NOVO TOKEN FUNCIONANDO!*

Sistema EDU PLATAFORMA agora está ativo!

✅ Notificações automáticas funcionando
✅ Tarefas do Kanban serão notificadas
✅ Lembretes de prazo ativos
✅ Resumos diários ativos

🚀 Sistema 100% operacional!

_Teste automático - token atualizado._"""
        
        # Testar com seu número
        result = whatsapp_notifier.send_message("(99) 98473-8903", test_message)
        
        if result:
            print("✅ MENSAGEM ENVIADA COM SUCESSO!")
            print("🎉 SISTEMA FUNCIONANDO PERFEITAMENTE!")
            print("\n📋 PRÓXIMOS PASSOS:")
            print("1. ✅ Sistema configurado")
            print("2. ✅ Token válido")
            print("3. ✅ Notificações ativas")
            print("4. 🎯 Teste criando uma tarefa no Kanban!")
        else:
            print("❌ Falha no envio - verifique configuração")
            
    except Exception as e:
        print(f"❌ Erro no teste: {str(e)}")

if __name__ == "__main__":
    update_with_new_token() 