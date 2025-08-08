#!/usr/bin/env python3
import sqlite3

# Conectar ao banco
conn = sqlite3.connect('eduplataforma.db')
cursor = conn.cursor()

# Verificar estrutura
cursor.execute('PRAGMA table_info(questao)')
colunas = cursor.fetchall()

print("📋 Estrutura atual da tabela questao:")
for col in colunas:
    print(f"  {col[1]} ({col[2]})")

# Contar questões
cursor.execute('SELECT COUNT(*) FROM questao')
total = cursor.fetchone()[0]
print(f"\n📊 Total de questões: {total}")

# Verificar se há questões com turma_id
if total > 0:
    cursor.execute('SELECT COUNT(*) FROM questao WHERE turma_id IS NOT NULL')
    com_turma = cursor.fetchone()[0]
    print(f"📊 Questões com turma_id: {com_turma}")
    
    # Mostrar algumas questões de exemplo
    cursor.execute('SELECT id, enunciado, turma_id, ano FROM questao LIMIT 3')
    exemplos = cursor.fetchall()
    
    if exemplos:
        print("\n📝 Exemplos de questões:")
        for questao in exemplos:
            print(f"  ID: {questao[0]} | Turma: {questao[2]} | Ano: {questao[3]} | Enunciado: {questao[1][:50]}...")

conn.close() 