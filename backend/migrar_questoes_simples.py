#!/usr/bin/env python3
"""
Migração Simples: Questões Compartilhadas Nacionalmente
Remove escola_id da tabela questao - SQL direto
"""

import sqlite3
import json
from datetime import datetime
import os

def executar_migracao_sqlite():
    """Executar migração no SQLite local"""
    db_path = 'eduplataforma.db'
    
    if not os.path.exists(db_path):
        print(f"❌ Banco SQLite não encontrado: {db_path}")
        return False
    
    print("🚀 Migração: Questões Compartilhadas (SQLite)")
    print("=" * 50)
    
    try:
        # Conectar ao banco
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row  # Para acessar colunas por nome
        cursor = conn.cursor()
        
        # 1. Verificar estrutura atual
        print("\n📋 1. Verificando estrutura atual...")
        cursor.execute("PRAGMA table_info(questao)")
        colunas_info = cursor.fetchall()
        
        colunas = [col[1] for col in colunas_info]
        print("📋 Colunas atuais da tabela questao:")
        for coluna in colunas:
            print(f"   - {coluna}")
        
        if 'escola_id' not in colunas:
            print("✅ Coluna escola_id já não existe. Migração não necessária.")
            conn.close()
            return True
        
        # 2. Criar backup
        print("\n💾 2. Criando backup...")
        cursor.execute("SELECT * FROM questao")
        questoes = []
        for row in cursor.fetchall():
            questao_dict = dict(row)
            questoes.append(questao_dict)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_filename = f"questao_backup_compartilhadas_{timestamp}.json"
        
        with open(backup_filename, 'w', encoding='utf-8') as f:
            json.dump(questoes, f, indent=2, ensure_ascii=False, default=str)
        
        print(f"✅ Backup criado: {backup_filename}")
        print(f"📊 {len(questoes)} questões salvas no backup")
        
        # 3. Analisar distribuição
        print("\n📊 3. Analisando questões por escola...")
        cursor.execute("SELECT escola_id, COUNT(*) as total FROM questao WHERE escola_id IS NOT NULL GROUP BY escola_id")
        distribuicao = cursor.fetchall()
        
        if distribuicao:
            print("📊 Distribuição atual:")
            for row in distribuicao:
                print(f"   - Escola {row[0]}: {row[1]} questões")
        else:
            print("📊 Nenhuma questão vinculada a escolas")
        
        # 4. Confirmar migração
        print(f"\n⚠️  ATENÇÃO: Esta migração irá:")
        print(f"   - Remover coluna escola_id de {len(questoes)} questões")
        print(f"   - Tornar todas as questões compartilhadas nacionalmente")
        print(f"   - Backup foi criado: {backup_filename}")
        
        resposta = input("\n❓ Continuar com a migração? (s/N): ").lower()
        
        if resposta != 's':
            print("❌ Migração cancelada pelo usuário")
            conn.close()
            return False
        
        # 5. Executar migração no SQLite
        print("\n🔄 4. Executando migração...")
        
        # No SQLite, precisamos recriar a tabela para remover uma coluna
        print("🔄 Recriando tabela questao sem escola_id...")
        
        # Passo 1: Renomear tabela atual
        cursor.execute("ALTER TABLE questao RENAME TO questao_backup_temp")
        
        # Passo 2: Criar nova tabela sem escola_id
        cursor.execute("""
            CREATE TABLE questao (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                enunciado TEXT NOT NULL,
                imagem TEXT,
                habilidade_id INTEGER NOT NULL,
                ano INTEGER NOT NULL,
                user_id INTEGER NOT NULL,
                criado_em DATETIME DEFAULT CURRENT_TIMESTAMP,
                componente VARCHAR(50),
                dificuldade VARCHAR(20),
                alternativa_a TEXT,
                alternativa_b TEXT,
                alternativa_c TEXT,
                alternativa_d TEXT,
                resposta_correta VARCHAR(1),
                FOREIGN KEY (habilidade_id) REFERENCES habilidade (id),
                FOREIGN KEY (user_id) REFERENCES user (id)
            )
        """)
        
        # Passo 3: Copiar dados (excluindo escola_id)
        cursor.execute("""
            INSERT INTO questao (
                id, enunciado, imagem, habilidade_id, ano, user_id, 
                criado_em, componente, dificuldade, alternativa_a, 
                alternativa_b, alternativa_c, alternativa_d, resposta_correta
            )
            SELECT 
                id, enunciado, imagem, habilidade_id, ano, user_id,
                criado_em, componente, dificuldade, alternativa_a,
                alternativa_b, alternativa_c, alternativa_d, resposta_correta
            FROM questao_backup_temp
        """)
        
        # Passo 4: Remover tabela temporária
        cursor.execute("DROP TABLE questao_backup_temp")
        
        # Confirmar alterações
        conn.commit()
        
        # Verificar resultado
        cursor.execute("PRAGMA table_info(questao)")
        colunas_finais = [col[1] for col in cursor.fetchall()]
        
        print("\n📋 Estrutura final da tabela questao:")
        for coluna in colunas_finais:
            print(f"   ✓ {coluna}")
        
        # Verificar se dados foram preservados
        cursor.execute("SELECT COUNT(*) FROM questao")
        total_final = cursor.fetchone()[0]
        print(f"📊 Total de questões após migração: {total_final}")
        
        conn.close()
        
        print("\n✅ Migração SQLite concluída com sucesso!")
        print("🎯 Questões agora são compartilhadas nacionalmente")
        print("📚 Todas as escolas podem acessar todas as questões")
        print("🇧🇷 Sistema alinhado com padrão BNCC nacional")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro durante migração SQLite: {e}")
        return False

def main():
    """Executar migração"""
    print("🔍 Detectando tipo de banco de dados...")
    
    # Tentar SQLite primeiro (mais simples)
    if os.path.exists('eduplataforma.db'):
        print("📱 Banco SQLite detectado")
        sucesso = executar_migracao_sqlite()
    else:
        print("❌ Banco SQLite não encontrado")
        print("💡 Execute este script no diretório que contém eduplataforma.db")
        return
    
    if sucesso:
        print("\n🔄 Próximos passos:")
        print("   1. ✓ Migração do banco concluída")
        print("   2. Atualizar modelo Questao em database.py")
        print("   3. Atualizar frontend questoes.html")
        print("   4. Testar criação de questões")
    else:
        print("\n❌ Migração falhou")

if __name__ == "__main__":
    main() 