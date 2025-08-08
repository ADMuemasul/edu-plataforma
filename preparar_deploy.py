#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para verificar se o projeto está pronto para deploy
"""

import os
import sys

# Fix encoding issues on Windows
if sys.platform.startswith('win'):
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

def verificar_arquivos_essenciais():
    """Verifica se todos os arquivos essenciais estão presentes"""
    arquivos_necessarios = [
        'requirements.txt',
        'Procfile',
        'railway.toml',
        'backend/app.py',
        'backend/config.py',
        'backend/database.py',
        'backend/init_database.py'
    ]
    
    print(">> Verificando arquivos essenciais...")
    for arquivo in arquivos_necessarios:
        if os.path.exists(arquivo):
            print(f"[OK] {arquivo}")
        else:
            print(f"[ERRO] {arquivo} - FALTANDO!")
            return False
    return True

def verificar_dependencias():
    """Verifica se as dependências estão corretas"""
    print("\n>> Verificando dependências...")
    try:
        with open('requirements.txt', 'r') as f:
            deps = f.read()
            deps_necessarias = ['flask', 'gunicorn', 'psycopg2-binary', 'flask-sqlalchemy']
            for dep in deps_necessarias:
                if dep in deps.lower():
                    print(f"[OK] {dep}")
                else:
                    print(f"[ERRO] {dep} - FALTANDO!")
                    return False
    except FileNotFoundError:
        print("[ERRO] requirements.txt não encontrado!")
        return False
    return True

def verificar_estrutura_projeto():
    """Verifica se a estrutura do projeto está correta"""
    print("\n>> Verificando estrutura do projeto...")
    estrutura = [
        'backend/',
        'frontend/',
        'frontend/static/',
        'frontend/css/',
        'frontend/js/'
    ]
    
    for pasta in estrutura:
        if os.path.exists(pasta):
            print(f"[OK] {pasta}")
        else:
            print(f"[AVISO] {pasta} - Pasta não encontrada")
    return True

def gerar_comandos_git():
    """Gera os comandos Git necessários"""
    print("""
>> COMANDOS PARA FAZER DEPLOY:

1. Adicionar arquivos ao Git:
   git add .
   git commit -m "Preparação para deploy - configurações otimizadas"

2. Fazer push para o GitHub:
   git push origin main

3. No Railway:
   - Acesse railway.app
   - Faça login com GitHub
   - Clique em "New Project"
   - Selecione "Deploy from GitHub repo"
   - Escolha seu repositório
   - Adicione PostgreSQL plugin
   - Configure as variáveis de ambiente

4. Variáveis obrigatórias no Railway:
   FLASK_ENV=production
   SECRET_KEY=seu-secret-key-super-seguro
   DATABASE_URL=${{Postgres.DATABASE_URL}}
   PYTHONPATH=/app
   PORT=${{PORT}}
   
5. Variável opcional:
   OPENAI_API_KEY=sua-chave-openai (para planos de aula com IA)

6. Após deploy, execute no Railway Console:
   python backend/init_database.py
""")

def main():
    print("=" * 60)
    print("    VERIFICAÇÃO PRÉ-DEPLOY - EDU PLATAFORMA")
    print("=" * 60)
    
    arquivos_ok = verificar_arquivos_essenciais()
    deps_ok = verificar_dependencias()
    estrutura_ok = verificar_estrutura_projeto()
    
    print("\n" + "=" * 60)
    
    if arquivos_ok and deps_ok and estrutura_ok:
        print(">> PROJETO PRONTO PARA DEPLOY!")
        print("[OK] Todos os arquivos necessários estão presentes")
        print("[OK] Dependências corretas")
        print("[OK] Estrutura do projeto OK")
        gerar_comandos_git()
    else:
        print("[ERRO] PROJETO NÃO ESTÁ PRONTO!")
        print("[AVISO] Corrija os problemas encontrados antes do deploy")
        sys.exit(1)

if __name__ == "__main__":
    main() 