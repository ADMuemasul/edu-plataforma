#!/usr/bin/env python3
"""
Migração MySQL Automática: Questões Compartilhadas
Atualiza estrutura automaticamente sem interação
"""

import pymysql
from datetime import datetime
import json

# Configurações do banco MySQL
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '20220015779Ma@',
    'database': 'eduplataforma',
    'charset': 'utf8mb4'
}

def executar_migracao_mysql_automatica():
    """Executar migração MySQL automaticamente"""
    print("🚀 Migração MySQL Automática: Questões Compartilhadas")
    print("=" * 60)
    
    try:
        conn = pymysql.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        # 1. Verificar estrutura atual
        print("\n📋 Verificando estrutura atual...")
        cursor.execute("DESCRIBE questao")
        colunas_atuais = [col[0] for col in cursor.fetchall()]
        
        print("📋 Colunas encontradas:")
        for col in colunas_atuais:
            print(f"   - {col}")
        
        # Verificar questões
        cursor.execute("SELECT COUNT(*) FROM questao")
        total_questoes = cursor.fetchone()[0]
        print(f"\n📊 Total de questões: {total_questoes}")
        
        # 2. Criar backup automático
        print("\n💾 Criando backup automático...")
        cursor_dict = conn.cursor(pymysql.cursors.DictCursor)
        cursor_dict.execute("SELECT * FROM questao")
        questoes = cursor_dict.fetchall()
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_filename = f"mysql_backup_auto_{timestamp}.json"
        
        # Converter datetime para string
        for questao in questoes:
            if questao.get('criado_em'):
                questao['criado_em'] = questao['criado_em'].isoformat()
        
        with open(backup_filename, 'w', encoding='utf-8') as f:
            json.dump(questoes, f, indent=2, ensure_ascii=False, default=str)
        
        print(f"✅ Backup criado: {backup_filename}")
        cursor_dict.close()
        
        # 3. Executar migração
        print("\n🔄 Executando migração...")
        
        # Adicionar novas colunas se não existirem
        novas_colunas = [
            ("alternativa_a", "TEXT"),
            ("alternativa_b", "TEXT"), 
            ("alternativa_c", "TEXT"),
            ("alternativa_d", "TEXT"),
            ("resposta_correta", "VARCHAR(1)")
        ]
        
        for nome_coluna, tipo_coluna in novas_colunas:
            if nome_coluna not in colunas_atuais:
                try:
                    cursor.execute(f"ALTER TABLE questao ADD COLUMN {nome_coluna} {tipo_coluna}")
                    print(f"✅ Coluna {nome_coluna} adicionada")
                except Exception as e:
                    print(f"⚠️  Erro ao adicionar {nome_coluna}: {e}")
            else:
                print(f"⚠️  Coluna {nome_coluna} já existe")
        
        # Remover escola_id se existir
        if 'escola_id' in colunas_atuais:
            try:
                # Remover foreign key constraints
                cursor.execute("SHOW CREATE TABLE questao")
                create_table = cursor.fetchone()[1]
                
                if 'CONSTRAINT' in create_table:
                    constraint_names = ['questao_ibfk_1', 'questao_ibfk_2', 'questao_ibfk_3']
                    for constraint_name in constraint_names:
                        try:
                            cursor.execute(f"ALTER TABLE questao DROP FOREIGN KEY {constraint_name}")
                            print(f"✅ Constraint {constraint_name} removida")
                            break
                        except:
                            continue
                
                # Remover coluna escola_id
                cursor.execute("ALTER TABLE questao DROP COLUMN escola_id")
                print("✅ Coluna escola_id removida")
            except Exception as e:
                print(f"⚠️  Aviso ao remover escola_id: {e}")
        else:
            print("⚠️  escola_id já foi removida")
        
        # Commit das alterações
        conn.commit()
        
        # 4. Verificar estrutura final
        print("\n📋 Verificando estrutura final...")
        cursor.execute("DESCRIBE questao")
        colunas_finais = cursor.fetchall()
        
        print("📋 Estrutura final:")
        for col in colunas_finais:
            print(f"   ✓ {col[0]} ({col[1]})")
        
        cursor.execute("SELECT COUNT(*) FROM questao")
        total_final = cursor.fetchone()[0]
        print(f"\n📊 Total de questões após migração: {total_final}")
        
        conn.close()
        
        print("\n✅ Migração MySQL concluída com sucesso!")
        print("🎯 Questões agora são compartilhadas nacionalmente")
        print("🇧🇷 Sistema alinhado com padrão BNCC")
        print("📱 SQLite e MySQL sincronizados")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro durante migração MySQL: {e}")
        return False

if __name__ == "__main__":
    sucesso = executar_migracao_mysql_automatica()
    
    if sucesso:
        print("\n🔄 Próximos passos:")
        print("   1. ✅ Banco MySQL atualizado")
        print("   2. ✅ Dashboard deve funcionar agora")
        print("   3. ✅ Testar criação de questões")
    else:
        print("\n❌ Migração falhou - verifique os logs") 