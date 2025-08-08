#!/usr/bin/env python3
"""
Migração Automática: Questões Compartilhadas
Remove turma_id automaticamente sem interação
"""

import sqlite3
import os

def executar_migracao_automatica():
    """Executar migração automática"""
    db_path = 'eduplataforma.db'
    
    if not os.path.exists(db_path):
        print(f"❌ Banco SQLite não encontrado: {db_path}")
        return False
    
    print("🚀 Migração Automática: Questões Compartilhadas")
    print("=" * 50)
    
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # 1. Verificar estrutura atual
        print("\n📋 1. Estrutura atual:")
        cursor.execute("PRAGMA table_info(questao)")
        colunas_atuais = [col[1] for col in cursor.fetchall()]
        
        for coluna in colunas_atuais:
            print(f"   • {coluna}")
        
        # Verificar se já foi migrado
        if 'turma_id' not in colunas_atuais:
            print("✅ Migração já executada (turma_id não encontrado)")
            conn.close()
            return True
        
        # 2. Verificar questões
        cursor.execute("SELECT COUNT(*) FROM questao")
        total_questoes = cursor.fetchone()[0]
        print(f"\n📊 Total de questões: {total_questoes}")
        
        # 3. Executar migração
        print("\n🔄 2. Executando migração automática...")
        
        # Renomear tabela atual
        cursor.execute("ALTER TABLE questao RENAME TO questao_old")
        
        # Criar nova tabela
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
        
        # Migrar dados se existirem
        if total_questoes > 0:
            print(f"🔄 Migrando {total_questoes} questões...")
            cursor.execute("""
                INSERT INTO questao (
                    id, enunciado, imagem, habilidade_id, ano, user_id,
                    criado_em, componente, dificuldade, alternativa_a,
                    alternativa_b, alternativa_c, alternativa_d, resposta_correta
                )
                SELECT 
                    id, enunciado, imagem, habilidade_id, 
                    COALESCE(ano, 5) as ano,  -- Ano padrão 5º
                    user_id, criado_em, componente, dificuldade,
                    alternativa_a, alternativa_b, alternativa_c, alternativa_d, resposta_correta
                FROM questao_old
            """)
        
        # Remover tabela antiga
        cursor.execute("DROP TABLE questao_old")
        
        # Commit
        conn.commit()
        
        # 4. Verificar resultado
        print("\n📋 3. Estrutura final:")
        cursor.execute("PRAGMA table_info(questao)")
        colunas_finais = cursor.fetchall()
        
        for col in colunas_finais:
            print(f"   ✓ {col[1]} ({col[2]})")
        
        cursor.execute("SELECT COUNT(*) FROM questao")
        total_final = cursor.fetchone()[0]
        print(f"\n📊 Total de questões após migração: {total_final}")
        
        conn.close()
        
        print("\n✅ Migração concluída com sucesso!")
        print("🎯 turma_id removido - questões são compartilhadas")
        print("📚 Sistema pronto para biblioteca nacional BNCC")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro durante migração: {e}")
        return False

if __name__ == "__main__":
    sucesso = executar_migracao_automatica()
    
    if sucesso:
        print("\n🔄 Próximos passos:")
        print("   1. ✅ Banco de dados atualizado")
        print("   2. Atualizar database.py")
        print("   3. Atualizar questoes.html")
        print("   4. Testar sistema") 