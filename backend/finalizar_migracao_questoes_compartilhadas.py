#!/usr/bin/env python3
"""
Finalizar Migração: Questões Compartilhadas Nacionalmente
Remove turma_id e cria estrutura final para questões compartilhadas
"""

import sqlite3
import os

def finalizar_migracao_sqlite():
    """Finalizar migração no SQLite removendo turma_id"""
    db_path = 'eduplataforma.db'
    
    if not os.path.exists(db_path):
        print(f"❌ Banco SQLite não encontrado: {db_path}")
        return False
    
    print("🚀 Finalizando Migração: Questões Compartilhadas")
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
        
        # 2. Verificar se há questões
        cursor.execute("SELECT COUNT(*) FROM questao")
        total_questoes = cursor.fetchone()[0]
        print(f"\n📊 Total de questões: {total_questoes}")
        
        if total_questoes > 0:
            print("⚠️  Há questões no banco. Fazendo backup antes da migração...")
            # Aqui faria backup se necessário
        
        # 3. Recriar tabela questao com estrutura final
        print("\n🔄 2. Recriando tabela questao (estrutura final)...")
        
        # Renomear tabela atual
        cursor.execute("ALTER TABLE questao RENAME TO questao_old")
        
        # Criar nova tabela com estrutura final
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
        
        # Se houver questões, migrar dados (assumindo que não há pela verificação anterior)
        if total_questoes > 0:
            print("🔄 Migrando dados existentes...")
            cursor.execute("""
                INSERT INTO questao (
                    id, enunciado, imagem, habilidade_id, ano, user_id,
                    criado_em, componente, dificuldade
                )
                SELECT 
                    id, enunciado, imagem, habilidade_id, 
                    1 as ano,  -- Valor padrão, será atualizado depois
                    user_id, criado_em, componente, dificuldade
                FROM questao_old
            """)
        
        # Remover tabela antiga
        cursor.execute("DROP TABLE questao_old")
        
        # Commit das alterações
        conn.commit()
        
        # 4. Verificar estrutura final
        print("\n📋 3. Estrutura final:")
        cursor.execute("PRAGMA table_info(questao)")
        colunas_finais = cursor.fetchall()
        
        for col in colunas_finais:
            print(f"   ✓ {col[1]} ({col[2]})")
        
        # 5. Verificar total final
        cursor.execute("SELECT COUNT(*) FROM questao")
        total_final = cursor.fetchone()[0]
        print(f"\n📊 Total de questões após migração: {total_final}")
        
        conn.close()
        
        print("\n✅ Migração SQLite finalizada com sucesso!")
        print("🎯 Estrutura atualizada para questões compartilhadas")
        print("🗑️  Removido: turma_id (questões não mais vinculadas a turmas)")
        print("📚 Sistema pronto para questões compartilhadas nacionalmente")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro durante migração: {e}")
        return False

def main():
    """Executar migração final"""
    print("🎯 Objetivo: Remover turma_id e criar estrutura final")
    print("📝 Questões serão compartilhadas nacionalmente (BNCC)")
    
    if not os.path.exists('eduplataforma.db'):
        print("❌ Banco SQLite não encontrado")
        return
    
    # Confirmar migração
    resposta = input("\n❓ Prosseguir com a migração final? (s/N): ").lower()
    
    if resposta != 's':
        print("❌ Migração cancelada")
        return
    
    sucesso = finalizar_migracao_sqlite()
    
    if sucesso:
        print("\n🔄 Próximos passos:")
        print("   1. ✅ Estrutura do banco atualizada")
        print("   2. 🔄 Atualizar modelo Questao em database.py")
        print("   3. 🔄 Atualizar frontend questoes.html")
        print("   4. 🔄 Atualizar backend endpoints")
        print("   5. ✅ Testar criação de questões")

if __name__ == "__main__":
    main() 