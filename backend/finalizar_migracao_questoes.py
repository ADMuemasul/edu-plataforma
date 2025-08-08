#!/usr/bin/env python3
"""
Finalizar Migração: Remover turma_id das questões
===============================================

Este script finaliza a migração removendo a coluna turma_id
e suas constraints de chave estrangeira.
"""

import pymysql

# Configuração MySQL
MYSQL_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '20220015779Ma@',
    'database': 'eduplataforma',
    'charset': 'utf8mb4'
}

def conectar_mysql():
    """Conecta ao MySQL"""
    try:
        return pymysql.connect(
            host=MYSQL_CONFIG['host'],
            user=MYSQL_CONFIG['user'],
            password=MYSQL_CONFIG['password'],
            database=MYSQL_CONFIG['database'],
            charset=MYSQL_CONFIG['charset'],
            cursorclass=pymysql.cursors.DictCursor
        )
    except Exception as e:
        print(f"❌ Erro ao conectar MySQL: {e}")
        return None

def listar_foreign_keys():
    """Lista todas as foreign keys da tabela questao"""
    conn = conectar_mysql()
    if not conn:
        return []
    
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
            SELECT 
                CONSTRAINT_NAME,
                COLUMN_NAME,
                REFERENCED_TABLE_NAME,
                REFERENCED_COLUMN_NAME
            FROM INFORMATION_SCHEMA.KEY_COLUMN_USAGE 
            WHERE 
                TABLE_SCHEMA = 'eduplataforma' 
                AND TABLE_NAME = 'questao' 
                AND REFERENCED_TABLE_NAME IS NOT NULL
            """)
            return cursor.fetchall()
    except Exception as e:
        print(f"❌ Erro ao listar foreign keys: {e}")
        return []
    finally:
        conn.close()

def remover_constraint_turma():
    """Remove a constraint de turma_id"""
    conn = conectar_mysql()
    if not conn:
        return False
    
    try:
        with conn.cursor() as cursor:
            # Listar constraints
            print("📋 Foreign keys atuais:")
            fks = listar_foreign_keys()
            
            turma_constraint = None
            for fk in fks:
                print(f"  - {fk['CONSTRAINT_NAME']}: {fk['COLUMN_NAME']} -> {fk['REFERENCED_TABLE_NAME']}.{fk['REFERENCED_COLUMN_NAME']}")
                if fk['COLUMN_NAME'] == 'turma_id':
                    turma_constraint = fk['CONSTRAINT_NAME']
            
            if turma_constraint:
                print(f"\n🗑️ Removendo constraint: {turma_constraint}")
                cursor.execute(f"ALTER TABLE questao DROP FOREIGN KEY {turma_constraint}")
                
                print(f"🗑️ Removendo coluna turma_id...")
                cursor.execute("ALTER TABLE questao DROP COLUMN turma_id")
                
                conn.commit()
                print("✅ Constraint e coluna removidas com sucesso!")
                return True
            else:
                print("ℹ️ Nenhuma constraint de turma_id encontrada")
                
                # Tentar remover a coluna diretamente
                try:
                    print("🗑️ Tentando remover coluna turma_id diretamente...")
                    cursor.execute("ALTER TABLE questao DROP COLUMN turma_id")
                    conn.commit()
                    print("✅ Coluna turma_id removida!")
                    return True
                except Exception as e:
                    print(f"❌ Erro ao remover coluna: {e}")
                    return False
            
    except Exception as e:
        print(f"❌ Erro durante remoção: {e}")
        conn.rollback()
        return False
    finally:
        conn.close()

def verificar_estrutura_final():
    """Verifica a estrutura final da tabela questao"""
    conn = conectar_mysql()
    if not conn:
        return False
    
    try:
        with conn.cursor() as cursor:
            cursor.execute("DESCRIBE questao")
            colunas = cursor.fetchall()
            
            print("📋 Estrutura final da tabela 'questao':")
            for coluna in colunas:
                nome = coluna['Field']
                tipo = coluna['Type']
                nulo = coluna['Null']
                chave = coluna['Key']
                print(f"  - {nome}: {tipo} (NULL: {nulo}, KEY: {chave})")
            
            # Verificar as colunas importantes
            colunas_nomes = [col['Field'] for col in colunas]
            
            possui_escola_id = 'escola_id' in colunas_nomes
            possui_ano = 'ano' in colunas_nomes
            possui_turma_id = 'turma_id' in colunas_nomes
            
            print(f"\n📊 Status final:")
            print(f"  - turma_id: {'❌ Removida' if not possui_turma_id else '⚠️ Ainda existe'}")
            print(f"  - escola_id: {'✅ Existe' if possui_escola_id else '❌ Não existe'}")
            print(f"  - ano: {'✅ Existe' if possui_ano else '❌ Não existe'}")
            
            # Contar questões migradas
            if possui_escola_id and possui_ano:
                cursor.execute("SELECT COUNT(*) as total FROM questao WHERE escola_id IS NOT NULL AND ano IS NOT NULL")
                migradas = cursor.fetchone()['total']
                print(f"  - Questões migradas: {migradas}")
            
            return not possui_turma_id and possui_escola_id and possui_ano
            
    except Exception as e:
        print(f"❌ Erro ao verificar estrutura final: {e}")
        return False
    finally:
        conn.close()

def main():
    print("🔧 FINALIZANDO MIGRAÇÃO DE QUESTÕES")
    print("=" * 40)
    print("Removendo coluna turma_id e suas constraints...")
    print()
    
    # Testar conexão
    print("🔌 Testando conexão MySQL...")
    conn = conectar_mysql()
    if not conn:
        print("❌ Não foi possível conectar ao MySQL")
        return
    
    print("✅ Conexão MySQL estabelecida!")
    conn.close()
    
    # Listar foreign keys atuais
    print("\n1️⃣ Verificando foreign keys...")
    fks = listar_foreign_keys()
    
    # Remover constraint e coluna
    print("\n2️⃣ Removendo constraint e coluna turma_id...")
    sucesso = remover_constraint_turma()
    
    if not sucesso:
        print("❌ Erro ao remover constraint/coluna")
        return
    
    # Verificar resultado final
    print("\n3️⃣ Verificando estrutura final...")
    final_ok = verificar_estrutura_final()
    
    if final_ok:
        print("\n" + "=" * 50)
        print("🎉 MIGRAÇÃO FINALIZADA COM SUCESSO!")
        print("=" * 50)
        print("✅ Estrutura final:")
        print("  - questao.turma_id: REMOVIDA ❌")
        print("  - questao.escola_id: ADICIONADA ✅")
        print("  - questao.ano: ADICIONADA ✅")
        print()
        print("🔄 Questões agora são vinculadas a ESCOLA+ANO")
        print("📚 Podem ser reutilizadas em várias turmas do mesmo ano!")
        print()
        print("🚀 Próximos passos:")
        print("  1. Atualizar model database.py")
        print("  2. Atualizar endpoints de questões")
        print("  3. Testar funcionalidades")
    else:
        print("\n❌ MIGRAÇÃO NÃO FOI FINALIZADA CORRETAMENTE")

if __name__ == "__main__":
    main() 