#!/usr/bin/env python3
"""
Migração MySQL: IDs de 3 dígitos para Cadernos
Converte IDs de cadernos para formato de 3 dígitos (100-999)
"""

import pymysql
from datetime import datetime

# Configurações do banco MySQL
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '20220015779Ma@',
    'database': 'eduplataforma',
    'charset': 'utf8mb4'
}

def conectar_mysql():
    """Conecta ao banco MySQL"""
    try:
        return pymysql.connect(**DB_CONFIG, cursorclass=pymysql.cursors.DictCursor)
    except Exception as e:
        print(f"❌ Erro ao conectar ao MySQL: {e}")
        return None

def criar_backup_cadernos(cursor, conexao):
    """Criar backup completo dos cadernos antes da migração"""
    try:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_table = f"caderno_backup_{timestamp}"
        
        print(f"💾 Criando backup: {backup_table}")
        
        # Criar tabela de backup
        cursor.execute(f"CREATE TABLE {backup_table} AS SELECT * FROM caderno")
        
        # Backup das tabelas relacionadas
        cursor.execute(f"CREATE TABLE bloco_caderno_backup_{timestamp} AS SELECT * FROM bloco_caderno")
        cursor.execute(f"CREATE TABLE bloco_questao_backup_{timestamp} AS SELECT * FROM bloco_questao")
        cursor.execute(f"CREATE TABLE resultado_aluno_backup_{timestamp} AS SELECT * FROM resultado_aluno WHERE caderno_id IS NOT NULL")
        cursor.execute(f"CREATE TABLE resposta_aluno_backup_{timestamp} AS SELECT * FROM resposta_aluno WHERE resultado_id IN (SELECT id FROM resultado_aluno WHERE caderno_id IS NOT NULL)")
        
        conexao.commit()
        
        # Verificar backup
        cursor.execute(f"SELECT COUNT(*) as total FROM {backup_table}")
        total_backup = cursor.fetchone()['total']
        
        print(f"✅ Backup criado: {total_backup} cadernos salvos")
        return backup_table
        
    except Exception as e:
        print(f"❌ Erro ao criar backup: {e}")
        return None

def verificar_cadernos_existentes(cursor):
    """Verifica quantos cadernos existem e seus IDs atuais"""
    try:
        cursor.execute("SELECT COUNT(*) as total FROM caderno")
        total = cursor.fetchone()['total']
        
        cursor.execute("SELECT MIN(id) as min_id, MAX(id) as max_id FROM caderno")
        resultado = cursor.fetchone()
        
        if resultado['min_id'] is not None:
            print(f"📊 Total de cadernos: {total}")
            print(f"📊 ID mínimo atual: {resultado['min_id']}")
            print(f"📊 ID máximo atual: {resultado['max_id']}")
            return total, resultado['min_id'], resultado['max_id']
        else:
            print("📊 Nenhum caderno encontrado no banco")
            return 0, None, None
            
    except Exception as e:
        print(f"❌ Erro ao verificar cadernos: {e}")
        return 0, None, None

def migrar_ids_para_3_digitos(cursor, conexao):
    """Migra os IDs existentes para o formato de 3 dígitos"""
    try:
        print("\n🔄 Iniciando migração dos IDs de cadernos...")
        
        # 1. Buscar todos os cadernos ordenados por ID
        cursor.execute("SELECT id, titulo FROM caderno ORDER BY id")
        cadernos = cursor.fetchall()
        
        if not cadernos:
            print("📝 Nenhum caderno para migrar")
            return True
        
        # 2. Criar tabela temporária com estrutura similar
        cursor.execute("""
            CREATE TEMPORARY TABLE caderno_temp AS 
            SELECT * FROM caderno WHERE 1=0
        """)
        
        # 3. Inserir cadernos com novos IDs começando em 100
        novo_id = 100
        mapeamento_ids = {}
        
        print(f"📝 Migrando {len(cadernos)} cadernos...")
        
        for caderno in cadernos:
            id_antigo = caderno['id']
            mapeamento_ids[id_antigo] = novo_id
            
            # Copiar caderno para tabela temporária com novo ID
            cursor.execute("""
                INSERT INTO caderno_temp 
                SELECT %s, titulo, serie, qtd_blocos, qtd_questoes_por_bloco, user_id 
                FROM caderno WHERE id = %s
            """, (novo_id, id_antigo))
            
            print(f"   📋 {caderno['titulo']}: ID {id_antigo} → {novo_id}")
            novo_id += 1
        
        # 4. Desabilitar verificação de chaves estrangeiras temporariamente
        cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
        
        # 5. Migrar relacionamentos dependentes
        print("\n🔗 Atualizando relacionamentos dependentes...")
        
        # Atualizar bloco_caderno
        for id_antigo, id_novo in mapeamento_ids.items():
            cursor.execute("""
                UPDATE bloco_caderno 
                SET caderno_id = %s 
                WHERE caderno_id = %s
            """, (id_novo, id_antigo))
        print("   ✅ bloco_caderno atualizada")
        
        # Atualizar resultado_aluno
        cursor.execute("SHOW TABLES LIKE 'resultado_aluno'")
        if cursor.fetchone():
            for id_antigo, id_novo in mapeamento_ids.items():
                cursor.execute("""
                    UPDATE resultado_aluno 
                    SET caderno_id = %s 
                    WHERE caderno_id = %s
                """, (id_novo, id_antigo))
            print("   ✅ resultado_aluno atualizada")
        
        # 6. Truncar tabela original e copiar dados da temporária
        cursor.execute("TRUNCATE TABLE caderno")
        cursor.execute("INSERT INTO caderno SELECT * FROM caderno_temp")
        
        # 7. Reativar verificação de chaves estrangeiras
        cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
        
        # 8. Configurar AUTO_INCREMENT para próximo ID disponível
        proximo_id = max(mapeamento_ids.values()) + 1
        cursor.execute(f"ALTER TABLE caderno AUTO_INCREMENT = {proximo_id}")
        
        conexao.commit()
        
        print(f"\n✅ Migração concluída!")
        print(f"📈 Próximo ID será: {proximo_id}")
        print(f"📊 Mapeamento de IDs criado: {len(mapeamento_ids)} registros")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro na migração: {e}")
        conexao.rollback()
        return False

def configurar_auto_increment_3_digitos(cursor, conexao):
    """Configura o AUTO_INCREMENT para começar em 100 se não há cadernos"""
    try:
        cursor.execute("SELECT COUNT(*) as total FROM caderno")
        total = cursor.fetchone()['total']
        
        if total == 0:
            print("📝 Configurando AUTO_INCREMENT para 100 (primeiro ID de 3 dígitos)")
            cursor.execute("ALTER TABLE caderno AUTO_INCREMENT = 100")
            conexao.commit()
            print("✅ AUTO_INCREMENT configurado!")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro ao configurar AUTO_INCREMENT: {e}")
        return False

def validar_migracao(cursor):
    """Valida se a migração foi bem-sucedida"""
    try:
        print("\n🔍 Validando migração...")
        
        # Verificar se todos os IDs têm 3 dígitos
        cursor.execute("SELECT id FROM caderno WHERE id < 100 OR id > 999")
        ids_invalidos = cursor.fetchall()
        
        if ids_invalidos:
            print(f"❌ Encontrados {len(ids_invalidos)} IDs inválidos (não têm 3 dígitos)")
            for registro in ids_invalidos:
                print(f"   ID inválido: {registro['id']}")
            return False
        
        # Contar total de cadernos
        cursor.execute("SELECT COUNT(*) as total FROM caderno")
        total = cursor.fetchone()['total']
        
        # Verificar AUTO_INCREMENT
        cursor.execute("SHOW TABLE STATUS LIKE 'caderno'")
        status = cursor.fetchone()
        auto_increment = status['Auto_increment']
        
        # Verificar se relacionamentos estão íntegros
        cursor.execute("""
            SELECT COUNT(*) as total 
            FROM bloco_caderno bc 
            LEFT JOIN caderno c ON bc.caderno_id = c.id 
            WHERE c.id IS NULL
        """)
        blocos_orfaos = cursor.fetchone()['total']
        
        print("✅ Validação concluída:")
        print(f"   📊 Total de cadernos: {total}")
        print(f"   📈 Próximo AUTO_INCREMENT: {auto_increment}")
        print(f"   ✅ Todos os IDs têm 3 dígitos")
        print(f"   🔗 Blocos órfãos: {blocos_orfaos}")
        
        return blocos_orfaos == 0
        
    except Exception as e:
        print(f"❌ Erro na validação: {e}")
        return False

def executar_migracao_completa():
    """Executa a migração completa dos cadernos"""
    print("🚀 MIGRAÇÃO MYSQL: IDs de 3 dígitos para Cadernos")
    print("=" * 60)
    print("Converte IDs de cadernos para formato 100-999")
    print("=" * 60)
    
    # Conectar ao banco
    conexao = conectar_mysql()
    if not conexao:
        return False
    
    try:
        cursor = conexao.cursor()
        
        # 1. Verificar situação atual
        print("\n📋 1. Verificando situação atual...")
        total, min_id, max_id = verificar_cadernos_existentes(cursor)
        
        if total == 0:
            print("📝 Nenhum caderno encontrado. Configurando para novos cadernos...")
            resultado = configurar_auto_increment_3_digitos(cursor, conexao)
            return resultado
        
        # Verificar se já estão no formato correto
        if min_id is not None and min_id >= 100 and max_id <= 999:
            print("✅ Cadernos já estão no formato de 3 dígitos!")
            return True
        
        # 2. Criar backup
        print("\n💾 2. Criando backup...")
        backup_table = criar_backup_cadernos(cursor, conexao)
        if not backup_table:
            return False
        
        # 3. Executar migração
        print("\n🔄 3. Executando migração...")
        if not migrar_ids_para_3_digitos(cursor, conexao):
            return False
        
        # 4. Validar resultado
        print("\n🔍 4. Validando resultado...")
        if not validar_migracao(cursor):
            return False
        
        print("\n🎉 MIGRAÇÃO CONCLUÍDA COM SUCESSO!")
        print("📝 Os cadernos agora usam IDs de 3 dígitos (100-999)")
        print(f"💾 Backup salvo em: {backup_table}")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro durante a migração: {e}")
        return False
    
    finally:
        conexao.close()

if __name__ == "__main__":
    executar_migracao_completa() 