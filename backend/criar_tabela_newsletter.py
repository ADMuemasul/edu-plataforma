#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Script para criar a tabela newsletter no banco MySQL
"""

import os
import pymysql
from datetime import datetime

# Configuração MySQL
MYSQL_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '20220015779Ma@',
    'database': 'eduplataforma',
    'charset': 'utf8mb4'
}

def criar_tabela_newsletter():
    """Cria a tabela newsletter no banco MySQL"""
    
    # SQL para criar a tabela
    sql_criar_tabela = """
    CREATE TABLE IF NOT EXISTS newsletter (
        id INT AUTO_INCREMENT PRIMARY KEY,
        nome VARCHAR(100) NOT NULL,
        email VARCHAR(100) NOT NULL UNIQUE,
        whatsapp VARCHAR(20) NOT NULL,
        ativo BOOLEAN DEFAULT TRUE,
        criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        atualizado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
        INDEX idx_email (email),
        INDEX idx_ativo (ativo),
        INDEX idx_criado_em (criado_em)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
    """
    
    try:
        # Conectar ao MySQL
        print("🔌 Conectando ao MySQL...")
        connection = pymysql.connect(**MYSQL_CONFIG)
        cursor = connection.cursor()
        
        print("✅ Conectado com sucesso!")
        
        # Criar tabela
        print("📋 Criando tabela newsletter...")
        cursor.execute(sql_criar_tabela)
        
        # Verificar se a tabela foi criada
        cursor.execute("SHOW TABLES LIKE 'newsletter'")
        tabela_existe = cursor.fetchone()
        
        if tabela_existe:
            print("✅ Tabela 'newsletter' criada/verificada com sucesso!")
            
            # Verificar estrutura da tabela
            cursor.execute("DESCRIBE newsletter")
            colunas = cursor.fetchall()
            
            print("\n📊 Estrutura da tabela newsletter:")
            print("-" * 60)
            for coluna in colunas:
                print(f"  {coluna[0]:<15} {coluna[1]:<20} {coluna[2]:<10} {coluna[3]}")
            print("-" * 60)
            
            # Verificar se há dados
            cursor.execute("SELECT COUNT(*) FROM newsletter")
            total_inscritos = cursor.fetchone()[0]
            print(f"\n📈 Total de inscritos: {total_inscritos}")
            
            if total_inscritos > 0:
                # Mostrar últimos inscritos
                cursor.execute("""
                    SELECT nome, email, whatsapp, criado_em 
                    FROM newsletter 
                    WHERE ativo = TRUE 
                    ORDER BY criado_em DESC 
                    LIMIT 5
                """)
                inscritos = cursor.fetchall()
                
                print("\n👥 Últimos inscritos:")
                for inscrito in inscritos:
                    print(f"  • {inscrito[0]} ({inscrito[1]}) - {inscrito[2]} - {inscrito[3]}")
            
        else:
            print("❌ Erro: Tabela não foi criada!")
            return False
        
        connection.commit()
        cursor.close()
        connection.close()
        
        print("\n🎉 Tabela newsletter configurada com sucesso!")
        print("📝 Agora você pode usar a API /api/newsletter/inscrever")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro ao criar tabela: {str(e)}")
        return False

def testar_api_newsletter():
    """Testa a API de newsletter"""
    import requests
    import json
    
    print("\n🧪 Testando API de newsletter...")
    
    # Dados de teste
    dados_teste = {
        "nome": "Teste Newsletter",
        "email": f"teste{datetime.now().strftime('%Y%m%d%H%M%S')}@teste.com",
        "whatsapp": "(99) 99999-9999"
    }
    
    try:
        # Testar inscrição
        response = requests.post(
            'http://localhost:5000/api/newsletter/inscrever',
            json=dados_teste,
            headers={'Content-Type': 'application/json'}
        )
        
        if response.status_code == 201:
            print("✅ API funcionando! Inscrição criada com sucesso.")
            print(f"📧 Email de teste: {dados_teste['email']}")
        else:
            print(f"❌ Erro na API: {response.status_code}")
            print(f"Resposta: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Servidor não está rodando. Inicie o servidor Flask primeiro.")
    except Exception as e:
        print(f"❌ Erro ao testar API: {str(e)}")

if __name__ == "__main__":
    print("🚀 CRIANDO TABELA NEWSLETTER")
    print("=" * 50)
    
    # Criar tabela
    sucesso = criar_tabela_newsletter()
    
    if sucesso:
        print("\n" + "=" * 50)
        print("📋 PRÓXIMOS PASSOS:")
        print("1. Inicie o servidor Flask: python app.py")
        print("2. Acesse: https://premium-novel-ibex.ngrok-free.app/index")
        print("3. Teste o formulário de newsletter")
        print("4. Verifique os dados no MySQL Workbench")
        
        # Perguntar se quer testar a API
        resposta = input("\n🧪 Deseja testar a API agora? (s/n): ").lower()
        if resposta in ['s', 'sim', 'y', 'yes']:
            testar_api_newsletter()
    else:
        print("\n❌ Falha ao criar tabela. Verifique as configurações do MySQL.") 