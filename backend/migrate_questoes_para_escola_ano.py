#!/usr/bin/env python3
"""
Migração: Alterar questões de vinculadas à turma para vinculadas à escola+ano
==========================================================================

PROBLEMA:
- Questões estão vinculadas a turmas específicas (turma_id)
- Isso limita o reuso de questões entre turmas do mesmo ano

SOLUÇÃO:
- Remover turma_id das questões
- Adicionar escola_id e ano às questões
- Questões ficam disponíveis para todas as turmas do mesmo ano da escola

ESTRUTURA NOVA:
- questao.escola_id (FK para escola.id)
- questao.ano (integer, ex: 5 para 5º ano)
- remover questao.turma_id
"""

import os
import sys
import pymysql
from datetime import datetime

# Configuração MySQL com a senha fornecida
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

def verificar_estrutura_atual():
    """Verifica a estrutura atual da tabela questao"""
    conn = conectar_mysql()
    if not conn:
        return False
    
    try:
        with conn.cursor() as cursor:
            cursor.execute("DESCRIBE questao")
            colunas = cursor.fetchall()
            
            print("📋 Estrutura atual da tabela 'questao':")
            for coluna in colunas:
                nome = coluna['Field']
                tipo = coluna['Type']
                nulo = coluna['Null']
                chave = coluna['Key']
                default = coluna['Default']
                print(f"  - {nome}: {tipo} (NULL: {nulo}, KEY: {chave}, DEFAULT: {default})")
            
            # Verificar se já possui as novas colunas
            colunas_nomes = [col['Field'] for col in colunas]
            
            possui_escola_id = 'escola_id' in colunas_nomes
            possui_ano = 'ano' in colunas_nomes
            possui_turma_id = 'turma_id' in colunas_nomes
            
            print(f"\n📊 Status das colunas:")
            print(f"  - turma_id: {'✅ Existe' if possui_turma_id else '❌ Não existe'}")
            print(f"  - escola_id: {'✅ Existe' if possui_escola_id else '❌ Não existe'}")
            print(f"  - ano: {'✅ Existe' if possui_ano else '❌ Não existe'}")
            
            return {
                'turma_id': possui_turma_id,
                'escola_id': possui_escola_id,
                'ano': possui_ano,
                'colunas': colunas_nomes
            }
            
    except Exception as e:
        print(f"❌ Erro ao verificar estrutura: {e}")
        return False
    finally:
        conn.close()

def contar_questoes_existentes():
    """Conta questões existentes para migração"""
    conn = conectar_mysql()
    if not conn:
        return 0
    
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT COUNT(*) as total FROM questao")
            result = cursor.fetchone()
            return result['total']
    except Exception as e:
        print(f"❌ Erro ao contar questões: {e}")
        return 0
    finally:
        conn.close()

def obter_dados_questoes_turmas():
    """Obtém dados das questões e suas turmas para migração"""
    conn = conectar_mysql()
    if not conn:
        return []
    
    try:
        with conn.cursor() as cursor:
            # Buscar questões com dados das turmas
            query = """
            SELECT 
                q.id as questao_id,
                q.turma_id,
                t.escola_id,
                t.ano,
                t.nome as turma_nome,
                e.nome as escola_nome
            FROM questao q
            LEFT JOIN turma t ON q.turma_id = t.id
            LEFT JOIN escola e ON t.escola_id = e.id
            ORDER BY q.id
            """
            cursor.execute(query)
            return cursor.fetchall()
    except Exception as e:
        print(f"❌ Erro ao obter dados questões/turmas: {e}")
        return []
    finally:
        conn.close()

def backup_questoes():
    """Faz backup das questões antes da migração"""
    conn = conectar_mysql()
    if not conn:
        return False
    
    try:
        with conn.cursor() as cursor:
            # Criar tabela de backup
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_table = f"questao_backup_{timestamp}"
            
            cursor.execute(f"""
            CREATE TABLE {backup_table} AS 
            SELECT * FROM questao
            """)
            
            # Contar registros no backup
            cursor.execute(f"SELECT COUNT(*) as total FROM {backup_table}")
            total = cursor.fetchone()['total']
            
            print(f"✅ Backup criado: {backup_table} ({total} registros)")
            return backup_table
            
    except Exception as e:
        print(f"❌ Erro ao criar backup: {e}")
        return False
    finally:
        conn.close()

def executar_migracao():
    """Executa a migração completa"""
    print("🔄 INICIANDO MIGRAÇÃO: QUESTÕES TURMA → ESCOLA+ANO")
    print("=" * 60)
    
    # 1. Verificar estrutura atual
    print("\n1️⃣ Verificando estrutura atual...")
    estrutura = verificar_estrutura_atual()
    if not estrutura:
        print("❌ Erro ao verificar estrutura")
        return False
    
    # Verificar se migração já foi feita
    if estrutura['escola_id'] and estrutura['ano'] and not estrutura['turma_id']:
        print("ℹ️ Migração já foi executada anteriormente!")
        return True
    
    # 2. Contar questões
    print("\n2️⃣ Contando questões existentes...")
    total_questoes = contar_questoes_existentes()
    print(f"📊 Total de questões: {total_questoes}")
    
    if total_questoes == 0:
        print("ℹ️ Nenhuma questão encontrada. Prosseguindo apenas com alteração da estrutura.")
    
    # 3. Obter dados para migração
    print("\n3️⃣ Obtendo dados questões/turmas...")
    dados_questoes = obter_dados_questoes_turmas()
    
    if total_questoes > 0:
        print(f"📋 Dados obtidos para {len(dados_questoes)} questões:")
        for i, questao in enumerate(dados_questoes[:5]):  # Mostrar apenas 5 primeiras
            escola = questao['escola_nome'] or 'SEM ESCOLA'
            turma = questao['turma_nome'] or 'SEM TURMA'
            ano = questao['ano'] or 'SEM ANO'
            print(f"  - Questão #{questao['questao_id']}: {escola} - {turma} (Ano {ano})")
        
        if len(dados_questoes) > 5:
            print(f"  ... e mais {len(dados_questoes) - 5} questões")
    
    # 4. Fazer backup
    print("\n4️⃣ Fazendo backup...")
    backup_table = backup_questoes()
    if not backup_table:
        print("❌ Erro ao criar backup. Abortando migração.")
        return False
    
    # 5. Executar alterações na estrutura
    print("\n5️⃣ Executando alterações na estrutura...")
    conn = conectar_mysql()
    if not conn:
        return False
    
    try:
        with conn.cursor() as cursor:
            # Desabilitar verificação de chaves estrangeiras
            cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
            
            # Adicionar novas colunas se não existirem
            if not estrutura['escola_id']:
                print("  📝 Adicionando coluna escola_id...")
                cursor.execute("""
                ALTER TABLE questao 
                ADD COLUMN escola_id INT NULL
                """)
            
            if not estrutura['ano']:
                print("  📝 Adicionando coluna ano...")
                cursor.execute("""
                ALTER TABLE questao 
                ADD COLUMN ano INT NULL
                """)
            
            # Migrar dados se existirem questões
            if total_questoes > 0:
                print("  📝 Migrando dados das questões...")
                questoes_migradas = 0
                questoes_problema = 0
                
                for questao in dados_questoes:
                    questao_id = questao['questao_id']
                    escola_id = questao['escola_id']
                    ano = questao['ano']
                    
                    if escola_id and ano:
                        cursor.execute("""
                        UPDATE questao 
                        SET escola_id = %s, ano = %s 
                        WHERE id = %s
                        """, (escola_id, ano, questao_id))
                        questoes_migradas += 1
                    else:
                        print(f"    ⚠️ Questão #{questao_id} sem escola/ano válidos")
                        questoes_problema += 1
                
                print(f"  ✅ Questões migradas: {questoes_migradas}")
                if questoes_problema > 0:
                    print(f"  ⚠️ Questões com problemas: {questoes_problema}")
            
            # Adicionar constraints de chave estrangeira
            print("  📝 Adicionando constraints...")
            try:
                cursor.execute("""
                ALTER TABLE questao 
                ADD CONSTRAINT fk_questao_escola 
                FOREIGN KEY (escola_id) REFERENCES escola(id)
                """)
            except Exception as e:
                if "Duplicate key name" not in str(e):
                    print(f"    ⚠️ Aviso ao adicionar FK escola: {e}")
            
            # Remover coluna turma_id se ainda existir
            if estrutura['turma_id']:
                print("  📝 Removendo coluna turma_id...")
                try:
                    # Primeiro remover constraint se existir
                    cursor.execute("SHOW CREATE TABLE questao")
                    create_table = cursor.fetchone()
                    if 'fk_questao_turma' in str(create_table).lower():
                        cursor.execute("ALTER TABLE questao DROP FOREIGN KEY fk_questao_turma")
                    
                    # Remover a coluna
                    cursor.execute("ALTER TABLE questao DROP COLUMN turma_id")
                except Exception as e:
                    print(f"    ⚠️ Erro ao remover turma_id: {e}")
            
            # Reabilitar verificação de chaves estrangeiras
            cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
            
            # Commit das alterações
            conn.commit()
            
            print("✅ Estrutura alterada com sucesso!")
            
    except Exception as e:
        print(f"❌ Erro durante migração: {e}")
        conn.rollback()
        return False
    finally:
        conn.close()
    
    # 6. Verificar resultado
    print("\n6️⃣ Verificando resultado...")
    nova_estrutura = verificar_estrutura_atual()
    
    if nova_estrutura and nova_estrutura['escola_id'] and nova_estrutura['ano']:
        print("✅ Migração concluída com sucesso!")
        
        # Contar questões migradas
        conn = conectar_mysql()
        if conn:
            try:
                with conn.cursor() as cursor:
                    cursor.execute("SELECT COUNT(*) as total FROM questao WHERE escola_id IS NOT NULL AND ano IS NOT NULL")
                    migradas = cursor.fetchone()['total']
                    print(f"📊 Questões com escola e ano: {migradas}")
            except Exception as e:
                print(f"⚠️ Erro ao contar questões migradas: {e}")
            finally:
                conn.close()
        
        return True
    else:
        print("❌ Migração não foi concluída corretamente")
        return False

def main():
    print("🔄 MIGRAÇÃO DE QUESTÕES: TURMA → ESCOLA+ANO")
    print("=" * 50)
    print("Esta migração irá alterar a estrutura das questões para serem")
    print("vinculadas à escola+ano ao invés de turmas específicas.")
    print()
    
    # Testar conexão
    print("🔌 Testando conexão MySQL...")
    conn = conectar_mysql()
    if not conn:
        print("❌ Não foi possível conectar ao MySQL")
        print(f"Configuração: {MYSQL_CONFIG['user']}@{MYSQL_CONFIG['host']}/{MYSQL_CONFIG['database']}")
        return
    
    print("✅ Conexão MySQL estabelecida!")
    conn.close()
    
    # Confirmar migração
    print("\n⚠️ ATENÇÃO:")
    print("- Um backup será criado automaticamente")
    print("- A estrutura da tabela 'questao' será alterada")
    print("- Questões serão migradas de turma_id para escola_id+ano")
    print()
    
    resposta = input("Deseja continuar com a migração? (s/N): ").strip().lower()
    if resposta not in ['s', 'sim', 'y', 'yes']:
        print("❌ Migração cancelada pelo usuário")
        return
    
    # Executar migração
    sucesso = executar_migracao()
    
    if sucesso:
        print("\n" + "=" * 60)
        print("🎉 MIGRAÇÃO CONCLUÍDA COM SUCESSO!")
        print("=" * 60)
        print("📝 Alterações realizadas:")
        print("  ✅ Adicionada coluna: questao.escola_id")
        print("  ✅ Adicionada coluna: questao.ano")
        print("  ✅ Removida coluna: questao.turma_id")
        print("  ✅ Dados migrados de turmas para escola+ano")
        print()
        print("🔄 Próximos passos:")
        print("  1. Atualizar model em database.py")
        print("  2. Atualizar endpoints de questões")
        print("  3. Atualizar frontend para usar escola+ano")
        print("  4. Testar funcionalidades de questões")
    else:
        print("\n❌ MIGRAÇÃO FALHOU!")
        print("Verifique os logs acima para detalhes do erro.")

if __name__ == "__main__":
    main() 