#!/usr/bin/env python3
"""
Finalizar Migração MySQL: Remove escola_id
Remove constraint restante e coluna escola_id
"""

import pymysql

# Configurações do banco MySQL
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '20220015779Ma@',
    'database': 'eduplataforma',
    'charset': 'utf8mb4'
}

def finalizar_migracao_mysql():
    """Finalizar migração removendo escola_id"""
    print("🔧 Finalizando Migração MySQL")
    print("=" * 40)
    
    try:
        conn = pymysql.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        # 1. Verificar constraints existentes
        print("\n📋 Verificando constraints...")
        cursor.execute("SHOW CREATE TABLE questao")
        create_table = cursor.fetchone()[1]
        print("✅ Estrutura da tabela obtida")
        
        # 2. Remover constraint fk_questao_escola
        try:
            cursor.execute("ALTER TABLE questao DROP FOREIGN KEY fk_questao_escola")
            print("✅ Constraint fk_questao_escola removida")
        except Exception as e:
            print(f"⚠️  Aviso ao remover constraint: {e}")
        
        # 3. Remover coluna escola_id
        try:
            cursor.execute("ALTER TABLE questao DROP COLUMN escola_id")
            print("✅ Coluna escola_id removida com sucesso!")
        except Exception as e:
            print(f"⚠️  Aviso ao remover escola_id: {e}")
        
        # Commit das alterações
        conn.commit()
        
        # 4. Verificar estrutura final
        print("\n📋 Verificando estrutura final...")
        cursor.execute("DESCRIBE questao")
        colunas_finais = cursor.fetchall()
        
        print("📋 Estrutura final:")
        for col in colunas_finais:
            print(f"   ✓ {col[0]} ({col[1]})")
        
        # Verificar se escola_id foi removida
        colunas_nomes = [col[0] for col in colunas_finais]
        if 'escola_id' not in colunas_nomes:
            print("\n🎉 SUCESSO! escola_id foi removida!")
            print("✅ Questões agora são compartilhadas nacionalmente")
        else:
            print("\n⚠️  escola_id ainda está presente")
        
        cursor.execute("SELECT COUNT(*) FROM questao")
        total_questoes = cursor.fetchone()[0]
        print(f"\n📊 Total de questões: {total_questoes}")
        
        conn.close()
        return True
        
    except Exception as e:
        print(f"❌ Erro durante finalização: {e}")
        return False

if __name__ == "__main__":
    sucesso = finalizar_migracao_mysql()
    
    if sucesso:
        print("\n✅ Migração MySQL FINALIZADA!")
        print("🎯 Dashboard.html deve funcionar agora")
        print("🇧🇷 Sistema totalmente migrado para questões compartilhadas")
    else:
        print("\n❌ Falha na finalização") 