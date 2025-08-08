#!/usr/bin/env python
# -*- coding: utf-8 -*-

import sqlite3
import subprocess
import json
import os

def exportar_mysql_para_json():
    """Exporta dados do MySQL para JSON usando o cliente mysql"""
    print("Exportando planos do MySQL...")
    
    # Comando MySQL para exportar como JSON
    cmd = [
        'mysql', 
        '-u', 'root', 
        '-p020403',
        '-D', 'eduplataforma',
        '-e', 'SELECT id, titulo, conteudo, user_id, criado_em FROM plano_aula ORDER BY criado_em DESC;',
        '--batch',
        '--raw'
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        lines = result.stdout.strip().split('\n')
        
        if len(lines) < 2:
            print("Nenhum dado encontrado no MySQL")
            return []
        
        # Primeira linha são os headers
        headers = lines[0].split('\t')
        planos = []
        
        # Processar cada linha de dados
        for line in lines[1:]:
            values = line.split('\t')
            plano = dict(zip(headers, values))
            planos.append(plano)
        
        print(f"Exportados {len(planos)} planos do MySQL")
        return planos
        
    except subprocess.CalledProcessError as e:
        print(f"Erro ao exportar do MySQL: {e}")
        print(f"Output: {e.stdout}")
        print(f"Error: {e.stderr}")
        return []

def criar_sqlite_e_importar(planos):
    """Cria banco SQLite e importa os planos"""
    db_path = 'eduplataforma.db'
    
    # Remover banco existente
    if os.path.exists(db_path):
        os.remove(db_path)
    
    print(f"Criando banco SQLite: {db_path}")
    
    # Conectar ao SQLite
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Criar tabela plano_aula
    cursor.execute('''
        CREATE TABLE plano_aula (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo VARCHAR(255) NOT NULL,
            conteudo TEXT NOT NULL,
            user_id INTEGER NOT NULL,
            criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Importar dados
    for plano in planos:
        cursor.execute('''
            INSERT INTO plano_aula (id, titulo, conteudo, user_id, criado_em)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            plano['id'],
            plano['titulo'],
            plano['conteudo'],
            plano['user_id'],
            plano['criado_em']
        ))
    
    conn.commit()
    
    # Verificar importação
    cursor.execute('SELECT COUNT(*) FROM plano_aula')
    total = cursor.fetchone()[0]
    
    print(f"✅ Importados {total} planos para SQLite")
    
    # Mostrar alguns planos
    cursor.execute('SELECT id, titulo, user_id, criado_em FROM plano_aula ORDER BY criado_em DESC LIMIT 3')
    planos_importados = cursor.fetchall()
    
    print("\nPrimeiros 3 planos importados:")
    for plano in planos_importados:
        print(f"  ID: {plano[0]} | Título: {plano[1]} | User: {plano[2]} | Data: {plano[3]}")
    
    conn.close()
    return db_path

def main():
    print("🔄 Migrando dados do MySQL para SQLite...")
    
    # Exportar do MySQL
    planos = exportar_mysql_para_json()
    
    if not planos:
        print("❌ Falha ao exportar dados do MySQL")
        return
    
    # Importar para SQLite
    db_path = criar_sqlite_e_importar(planos)
    
    print(f"\n🎉 Migração concluída!")
    print(f"📄 Banco SQLite criado: {db_path}")
    print(f"💡 Configure a variável USE_SQLITE=true para usar o SQLite")

if __name__ == "__main__":
    main() 