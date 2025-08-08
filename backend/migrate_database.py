#!/usr/bin/env python3
"""
Script de migração do banco de dados para adicionar as novas colunas da tabela user
"""
import sys
import os

# Adicionar o diretório backend ao path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import get_database_uri
import pymysql
import sqlite3

def conectar_banco():
    """Conecta ao banco baseado na configuração"""
    database_uri = get_database_uri()
    
    if 'sqlite' in database_uri:
        # SQLite
        db_path = database_uri.replace('sqlite:///', '')
        return sqlite3.connect(db_path), 'sqlite'
    elif 'mysql' in database_uri:
        # MySQL
        # Extrair informações da URI
        from urllib.parse import urlparse
        parsed = urlparse(database_uri)
        
        connection = pymysql.connect(
            host=parsed.hostname,
            user=parsed.username,
            password=parsed.password,
            database=parsed.path[1:],  # Remove a barra inicial
            charset='utf8mb4'
        )
        return connection, 'mysql'
    else:
        raise Exception(f"Tipo de banco não suportado: {database_uri}")

def verificar_coluna_existe(cursor, tabela, coluna, db_type):
    """Verifica se uma coluna existe na tabela"""
    try:
        if db_type == 'sqlite':
            cursor.execute(f"PRAGMA table_info({tabela})")
            colunas = [row[1] for row in cursor.fetchall()]
            return coluna in colunas
        elif db_type == 'mysql':
            cursor.execute(f"""
                SELECT COUNT(*) 
                FROM INFORMATION_SCHEMA.COLUMNS 
                WHERE TABLE_NAME = '{tabela}' 
                AND COLUMN_NAME = '{coluna}'
                AND TABLE_SCHEMA = DATABASE()
            """)
            return cursor.fetchone()[0] > 0
    except Exception:
        return False

def migrar_database():
    """Executa a migração do banco de dados"""
    print("🔄 Iniciando migração do banco de dados...")
    
    try:
        # Conectar ao banco
        conn, db_type = conectar_banco()
        cursor = conn.cursor()
        
        print(f"✅ Conectado ao banco: {db_type}")
        
        # Lista de colunas para adicionar
        colunas_para_adicionar = [
            {
                'nome': 'tipo_usuario',
                'definicao_mysql': 'VARCHAR(20) DEFAULT "normal"',
                'definicao_sqlite': 'VARCHAR(20) DEFAULT "normal"'
            },
            {
                'nome': 'ativo',
                'definicao_mysql': 'BOOLEAN DEFAULT TRUE',
                'definicao_sqlite': 'BOOLEAN DEFAULT 1'
            },
            {
                'nome': 'criado_em',
                'definicao_mysql': 'DATETIME DEFAULT CURRENT_TIMESTAMP',
                'definicao_sqlite': 'DATETIME DEFAULT CURRENT_TIMESTAMP'
            }
        ]
        
        # Verificar e adicionar colunas
        for coluna in colunas_para_adicionar:
            nome_coluna = coluna['nome']
            
            if not verificar_coluna_existe(cursor, 'user', nome_coluna, db_type):
                try:
                    if db_type == 'mysql':
                        sql = f"ALTER TABLE user ADD COLUMN {nome_coluna} {coluna['definicao_mysql']}"
                    else:  # sqlite
                        sql = f"ALTER TABLE user ADD COLUMN {nome_coluna} {coluna['definicao_sqlite']}"
                    
                    cursor.execute(sql)
                    print(f"✅ Coluna '{nome_coluna}' adicionada com sucesso")
                except Exception as e:
                    print(f"⚠️  Erro ao adicionar coluna '{nome_coluna}': {str(e)}")
            else:
                print(f"ℹ️  Coluna '{nome_coluna}' já existe")
        
        # Atualizar usuários existentes para definir valores padrão
        print("\n🔄 Atualizando usuários existentes...")
        
        # Definir tipo_usuario para usuários que não têm
        if db_type == 'mysql':
            cursor.execute("""
                UPDATE user 
                SET tipo_usuario = 'admin' 
                WHERE (tipo_usuario IS NULL OR tipo_usuario = '') 
                AND (email = 'admin@escola.com' OR id = 1)
            """)
            
            cursor.execute("""
                UPDATE user 
                SET tipo_usuario = 'normal' 
                WHERE (tipo_usuario IS NULL OR tipo_usuario = '') 
                AND email != 'admin@escola.com' AND id != 1
            """)
            
            cursor.execute("""
                UPDATE user 
                SET ativo = TRUE 
                WHERE ativo IS NULL
            """)
        else:  # sqlite
            cursor.execute("""
                UPDATE user 
                SET tipo_usuario = 'admin' 
                WHERE (tipo_usuario IS NULL OR tipo_usuario = '') 
                AND (email = 'admin@escola.com' OR id = 1)
            """)
            
            cursor.execute("""
                UPDATE user 
                SET tipo_usuario = 'normal' 
                WHERE (tipo_usuario IS NULL OR tipo_usuario = '') 
                AND email != 'admin@escola.com' AND id != 1
            """)
            
            cursor.execute("""
                UPDATE user 
                SET ativo = 1 
                WHERE ativo IS NULL
            """)
        
        # Verificar se há admin
        cursor.execute("SELECT COUNT(*) FROM user WHERE tipo_usuario = 'admin'")
        admin_count = cursor.fetchone()[0]
        
        if admin_count == 0:
            print("⚠️  Nenhum administrador encontrado. Criando admin padrão...")
            
            # Verificar se admin@escola.com já existe
            cursor.execute("SELECT id FROM user WHERE email = 'admin@escola.com'")
            admin_existente = cursor.fetchone()
            
            if admin_existente:
                # Atualizar usuário existente para admin
                cursor.execute("""
                    UPDATE user 
                    SET tipo_usuario = 'admin', ativo = %s 
                    WHERE email = 'admin@escola.com'
                """ if db_type == 'mysql' else """
                    UPDATE user 
                    SET tipo_usuario = 'admin', ativo = 1 
                    WHERE email = 'admin@escola.com'
                """, (True,) if db_type == 'mysql' else ())
                print("✅ Usuário admin@escola.com convertido para administrador")
            else:
                # Criar novo admin
                from werkzeug.security import generate_password_hash
                senha_hash = generate_password_hash('senha123')
                
                if db_type == 'mysql':
                    cursor.execute("""
                        INSERT INTO user (name, email, password_hash, school, tipo_usuario, ativo) 
                        VALUES (%s, %s, %s, %s, %s, %s)
                    """, ('Administrador', 'admin@escola.com', senha_hash, 'Escola Modelo', 'admin', True))
                else:
                    cursor.execute("""
                        INSERT INTO user (name, email, password_hash, school, tipo_usuario, ativo) 
                        VALUES (?, ?, ?, ?, ?, ?)
                    """, ('Administrador', 'admin@escola.com', senha_hash, 'Escola Modelo', 'admin', 1))
                
                print("✅ Administrador padrão criado")
        
        # Commit das mudanças
        conn.commit()
        print("\n🎉 Migração do banco de dados concluída com sucesso!")
        
        # Mostrar estatísticas
        cursor.execute("SELECT COUNT(*) FROM user")
        total_usuarios = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM user WHERE tipo_usuario = 'admin'")
        total_admins = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM user WHERE tipo_usuario = 'normal'")
        total_normais = cursor.fetchone()[0]
        
        print(f"\n📊 Estatísticas finais:")
        print(f"   Total de usuários: {total_usuarios}")
        print(f"   Administradores: {total_admins}")
        print(f"   Usuários normais: {total_normais}")
        
        conn.close()
        return True
        
    except Exception as e:
        print(f"❌ Erro durante a migração: {str(e)}")
        try:
            conn.rollback()
            conn.close()
        except:
            pass
        return False

if __name__ == '__main__':
    print("=" * 60)
    print("    MIGRAÇÃO DO BANCO DE DADOS - EDU PLATAFORMA")
    print("=" * 60)
    
    if migrar_database():
        print("\n✅ Migração concluída com sucesso!")
        print("\n📋 Próximos passos:")
        print("1. Reinicie o servidor: python app.py")
        print("2. Faça login com: admin@escola.com / senha123")
        print("3. Acesse a gestão de usuários no dashboard")
    else:
        print("\n❌ Migração falhou!")
        print("Verifique os logs acima para mais detalhes.")
        sys.exit(1) 