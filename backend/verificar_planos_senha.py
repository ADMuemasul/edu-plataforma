#!/usr/bin/env python
# -*- coding: utf-8 -*-

import os
import sqlalchemy
from sqlalchemy import create_engine, text
import urllib.parse

def testar_conexao():
    # Usar a senha fornecida pelo usuário
    senha = '20220015779Ma@'
    
    try:
        # Codificar a senha para URL
        senha_encoded = urllib.parse.quote_plus(senha)
        uri = f'mysql+pymysql://root:{senha_encoded}@localhost/eduplataforma?charset=utf8mb4'
        
        print(f"Testando conexão MySQL com senha fornecida...")
        print(f"URI: mysql+pymysql://root:***@localhost/eduplataforma")
        
        # Tentar conectar
        engine = create_engine(uri)
        with engine.connect() as conn:
            # Verificar se a tabela existe
            result = conn.execute(text("SHOW TABLES LIKE 'plano_aula'"))
            tabela_existe = result.fetchone()
            
            if not tabela_existe:
                print("❌ Tabela 'plano_aula' não existe!")
                print("Verificando outras tabelas de planos...")
                
                # Verificar outras possíveis tabelas
                result = conn.execute(text("SHOW TABLES"))
                tabelas = result.fetchall()
                print("Tabelas disponíveis:")
                for tabela in tabelas:
                    print(f"  - {tabela[0]}")
                    
                # Tentar encontrar tabelas relacionadas a planos
                for tabela in tabelas:
                    nome_tabela = tabela[0]
                    if 'plano' in nome_tabela.lower():
                        print(f"\n🔍 Verificando tabela: {nome_tabela}")
                        try:
                            result = conn.execute(text(f"SELECT COUNT(*) as total FROM {nome_tabela}"))
                            total = result.fetchone()[0]
                            print(f"   Total de registros: {total}")
                            
                            if total > 0:
                                # Mostrar estrutura da tabela
                                result = conn.execute(text(f"DESCRIBE {nome_tabela}"))
                                colunas = result.fetchall()
                                print(f"   Colunas:")
                                for coluna in colunas:
                                    print(f"     - {coluna[0]} ({coluna[1]})")
                                
                                # Mostrar primeiros registros
                                result = conn.execute(text(f"SELECT * FROM {nome_tabela} LIMIT 3"))
                                registros = result.fetchall()
                                print(f"   Primeiros registros:")
                                for registro in registros:
                                    print(f"     {registro}")
                        except Exception as e:
                            print(f"   Erro ao verificar: {e}")
                
                return False
            
            # Tabela existe, verificar planos
            result = conn.execute(text("SELECT COUNT(*) as total FROM plano_aula"))
            total = result.fetchone()[0]
            print(f"✅ CONEXÃO MYSQL OK! Total de planos: {total}")
            
            if total > 0:
                # Buscar primeiros planos
                result = conn.execute(text("SELECT id, titulo, componente, ano, user_id, criado_em FROM plano_aula ORDER BY criado_em DESC LIMIT 5"))
                planos = result.fetchall()
                
                print(f"\n📋 Últimos {len(planos)} planos salvos:")
                for plano in planos:
                    print(f"ID: {plano[0]} | Título: {plano[1][:50]}{'...' if len(plano[1]) > 50 else ''}")
                    print(f"   Componente: {plano[2]} | Ano: {plano[3]} | User: {plano[4]} | Data: {plano[5]}")
                    print()
            else:
                print("📝 Tabela existe mas não há planos salvos ainda.")
            
            return True
            
    except Exception as e:
        print(f"❌ Erro de conexão: {str(e)}")
        return False

if __name__ == "__main__":
    print("🔍 Verificando planos salvos no MySQL...")
    print("=" * 50)
    
    if testar_conexao():
        print("\n✅ Verificação concluída com sucesso!")
    else:
        print("\n❌ Falha na verificação do banco de dados.") 