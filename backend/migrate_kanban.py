#!/usr/bin/env python3
"""
Script para adicionar a tabela kanban_tasks ao banco de dados
"""

import os
import sys
import sqlite3
from pathlib import Path

def migrate_kanban():
    """Criar tabela kanban_tasks se não existir"""
    print("Iniciando migração do Kanban...")
    
    try:
        # Encontrar arquivo do banco SQLite
        db_path = Path(__file__).parent / 'eduplataforma.db'
        if not db_path.exists():
            # Tentar outros locais
            db_path = Path(__file__).parent / 'instance' / 'eduplataforma.db'
            if not db_path.exists():
                print(f"❌ Banco de dados não encontrado em {db_path}")
                return False
        
        print(f"📁 Usando banco de dados: {db_path}")
        
        # Conectar ao SQLite
        conn = sqlite3.connect(str(db_path))
        cursor = conn.cursor()
        
        # Verificar se a tabela já existe
        cursor.execute("""
            SELECT name FROM sqlite_master 
            WHERE type='table' AND name='kanban_tasks'
        """)
        
        if cursor.fetchone():
            print("✅ Tabela kanban_tasks já existe!")
        else:
            # Criar tabela kanban_tasks
            create_table_sql = """
            CREATE TABLE kanban_tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title VARCHAR(200) NOT NULL,
                description TEXT,
                status VARCHAR(20) DEFAULT 'todo',
                priority VARCHAR(10) DEFAULT 'medium',
                assignee_id INTEGER,
                created_by INTEGER NOT NULL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (assignee_id) REFERENCES user (id),
                FOREIGN KEY (created_by) REFERENCES user (id)
            )
            """
            
            cursor.execute(create_table_sql)
            conn.commit()
            print("✅ Tabela kanban_tasks criada com sucesso!")
        
        # Verificar estrutura da tabela
        cursor.execute("PRAGMA table_info(kanban_tasks)")
        columns = cursor.fetchall()
        
        print("\n📋 Estrutura da tabela kanban_tasks:")
        for col in columns:
            print(f"   - {col[1]}: {col[2]}")
        
        conn.close()
        
    except Exception as e:
        print(f"❌ Erro na migração: {str(e)}")
        return False
    
    return True

if __name__ == '__main__':
    print("🚀 Executando migração do sistema Kanban...")
    success = migrate_kanban()
    
    if success:
        print("\n✅ Migração concluída com sucesso!")
        print("Agora você pode usar o sistema Kanban na plataforma.")
    else:
        print("\n❌ Falha na migração!")
        sys.exit(1) 