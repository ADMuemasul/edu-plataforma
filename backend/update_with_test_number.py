"""
Script para atualizar com número de teste e token correto
"""

import os
from dotenv import load_dotenv

def update_with_test_number():
    """Atualiza com número de teste e token correto"""
    
    print("🎉 ATUALIZANDO COM NÚMERO DE TESTE")
    print("=" * 50)
    
    # Configuração correta com número de teste
    correct_config = {
        'WHATSAPP_PHONE_NUMBER_ID': '765108636680587',
        'WHATSAPP_ACCESS_TOKEN': 'EAAbrx23BXEABPM4V9O50NjwZBv6Fh3wtcqIytWQmhSDrKrBym2aQo254W4qyKbp9aABdnivubKy6qWnZCG1VhrHr7C40nRvs5ZA5JstYvWPDddZAX3zW6duk4U0HlVyPDqMVh4JzALcgZBMLYKWl8P0iAfHQKQHOxCR4JdT8ZAJvcdOL6UUEwKZC9YCMpTvrpeBsB3nGQ8f8Ps72gG8Di79ZA2hKOr4ZCY1v1IEHmZBlMIIn4ZD'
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
    
    print(f"\n🎉 CONFIGURAÇÃO COM NÚMERO DE TESTE ATUALIZADA!")
    print(f"📱 Phone Number ID: {correct_config['WHATSAPP_PHONE_NUMBER_ID']}")
    print(f"🔑 Access Token: {correct_config['WHATSAPP_ACCESS_TOKEN'][:20]}...")
    print(f"📞 Número de teste: +1 555 167 9029")
    
    # Testar imediatamente
    print(f"\n🧪 TESTANDO SISTEMA COM NÚMERO DE TESTE...")
    test_with_test_number()

def test_with_test_number():
    """Testa com número de teste"""
    try:
        from whatsapp_notifications import whatsapp_notifier
        
        test_message = """🎉 *SISTEMA EDU PLATAFORMA ATIVO!*

✅ WhatsApp Business API configurado
✅ Número de teste funcionando
✅ Token válido e ativo
✅ Notificações automáticas prontas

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
            print("2. ✅ Número de teste ativo")
            print("3. ✅ Token válido")
            print("4. ✅ Notificações funcionando")
            print("5. 🎯 Teste criando uma tarefa no Kanban!")
            print("\n🚀 AGORA É SÓ USAR!")
            print("\n💡 IMPORTANTE:")
            print("• Número de teste: +1 555 167 9029")
            print("• Válido por 90 dias")
            print("• Mensagens gratuitas")
        else:
            print("❌ Falha no envio - verifique configuração")
            
    except Exception as e:
        print(f"❌ Erro no teste: {str(e)}")

if __name__ == "__main__":
    update_with_test_number() 