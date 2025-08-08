#!/usr/bin/env python3
"""
Script para configurar a nova chave da OpenAI
"""

import os
import sys

def configurar_openai():
    """Configura a chave da OpenAI fornecida pelo usuário"""
    
    # Nova chave fornecida pelo usuário
    nova_chave = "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"
    
    # Configurar variável de ambiente
    os.environ['OPENAI_API_KEY'] = nova_chave
    
    print("✅ Chave OpenAI configurada com sucesso!")
    print(f"✅ Chave configurada: {nova_chave[:20]}...{nova_chave[-10:]}")
    
    # Verificar se o arquivo .env existe
    env_file = os.path.join(os.path.dirname(__file__), '.env')
    
    try:
        # Ler arquivo .env existente ou criar novo
        env_content = ""
        if os.path.exists(env_file):
            with open(env_file, 'r', encoding='utf-8') as f:
                env_content = f.read()
        
        # Verificar se já existe OPENAI_API_KEY
        lines = env_content.split('\n')
        new_lines = []
        found_openai = False
        
        for line in lines:
            if line.strip().startswith('OPENAI_API_KEY='):
                new_lines.append(f'OPENAI_API_KEY={nova_chave}')
                found_openai = True
                print("✅ Chave OpenAI atualizada no arquivo .env")
            else:
                new_lines.append(line)
        
        # Se não encontrou, adicionar no final
        if not found_openai:
            new_lines.append(f'OPENAI_API_KEY={nova_chave}')
            print("✅ Chave OpenAI adicionada ao arquivo .env")
        
        # Escrever arquivo atualizado
        with open(env_file, 'w', encoding='utf-8') as f:
            f.write('\n'.join(new_lines))
        
        print(f"✅ Arquivo .env atualizado: {env_file}")
        
    except Exception as e:
        print(f"⚠️ Não foi possível atualizar o arquivo .env: {e}")
        print("📝 Configure manualmente adicionando a linha:")
        print(f"OPENAI_API_KEY={nova_chave}")
    
    return nova_chave

if __name__ == "__main__":
    configurar_openai() 