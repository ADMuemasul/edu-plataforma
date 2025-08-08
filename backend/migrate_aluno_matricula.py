#!/usr/bin/env python3
"""
Script de migração para implementar códigos de matrícula de 5 dígitos
O ID do aluno será sua própria matrícula
Autor: EDU PLATAFORMA
Data: 2024
"""

import pymysql
import sys
from datetime import datetime

# Configurações do banco
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '20220015779Ma@',
    'database': 'eduplataforma',
    'charset': 'utf8mb4'
}

def conectar_db():
    """Conecta ao banco de dados MySQL"""
    try:
        conexao = pymysql.connect(**DB_CONFIG)
        print("✅ Conectado ao MySQL com sucesso!")
        return conexao
    except Exception as e:
        print(f"❌ Erro ao conectar ao MySQL: {e}")
        return None

def verificar_alunos_existentes(cursor):
    """Verifica quantos alunos existem e seus IDs atuais"""
    try:
        cursor.execute("SELECT COUNT(*) as total FROM aluno")
        total = cursor.fetchone()['total']
        
        cursor.execute("SELECT MIN(id) as min_id, MAX(id) as max_id FROM aluno")
        resultado = cursor.fetchone()
        
        if resultado['min_id'] is not None:
            print(f"📊 Total de alunos: {total}")
            print(f"📊 ID mínimo atual: {resultado['min_id']}")
            print(f"📊 ID máximo atual: {resultado['max_id']}")
            return total, resultado['min_id'], resultado['max_id']
        else:
            print("📊 Nenhum aluno encontrado no banco")
            return 0, None, None
            
    except Exception as e:
        print(f"❌ Erro ao verificar alunos: {e}")
        return 0, None, None

def backup_tabela_aluno(cursor, conexao):
    """Cria backup da tabela aluno antes da migração"""
    try:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        nome_backup = f"aluno_backup_{timestamp}"
        
        cursor.execute(f"CREATE TABLE {nome_backup} AS SELECT * FROM aluno")
        conexao.commit()
        
        print(f"✅ Backup criado: {nome_backup}")
        return nome_backup
        
    except Exception as e:
        print(f"❌ Erro ao criar backup: {e}")
        return None

def migrar_ids_para_5_digitos(cursor, conexao):
    """Migra os IDs existentes para o formato de 5 dígitos"""
    try:
        print("\n🔄 Iniciando migração dos IDs...")
        
        # 1. Buscar todos os alunos ordenados por ID
        cursor.execute("SELECT id, nome FROM aluno ORDER BY id")
        alunos = cursor.fetchall()
        
        if not alunos:
            print("📝 Nenhum aluno para migrar")
            return True
        
        # 2. Criar tabela temporária com estrutura similar
        cursor.execute("""
            CREATE TEMPORARY TABLE aluno_temp AS 
            SELECT * FROM aluno WHERE 1=0
        """)
        
        # 3. Inserir alunos com novos IDs começando em 10000
        novo_id = 10000
        mapeamento_ids = {}
        
        print(f"📝 Migrando {len(alunos)} alunos...")
        
        for aluno in alunos:
            id_antigo = aluno['id']
            mapeamento_ids[id_antigo] = novo_id
            
            # Copiar aluno para tabela temporária com novo ID
            cursor.execute("""
                INSERT INTO aluno_temp 
                SELECT %s, nome, sexo, turma_id, escola_id, user_id 
                FROM aluno WHERE id = %s
            """, (novo_id, id_antigo))
            
            print(f"   📋 {aluno['nome']}: ID {id_antigo} → {novo_id}")
            novo_id += 1
        
        # 4. Desabilitar verificação de chaves estrangeiras temporariamente
        cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
        
        # 5. Migrar relacionamentos dependentes (resultado_aluno, resposta_aluno)
        print("\n🔗 Atualizando relacionamentos dependentes...")
        
        # Verificar se tabelas dependentes existem
        cursor.execute("SHOW TABLES LIKE 'resultado_aluno'")
        if cursor.fetchone():
            for id_antigo, id_novo in mapeamento_ids.items():
                cursor.execute("""
                    UPDATE resultado_aluno 
                    SET aluno_id = %s 
                    WHERE aluno_id = %s
                """, (id_novo, id_antigo))
            print("   ✅ resultado_aluno atualizada")
        
        cursor.execute("SHOW TABLES LIKE 'resposta_aluno'")
        if cursor.fetchone():
            for id_antigo, id_novo in mapeamento_ids.items():
                cursor.execute("""
                    UPDATE resposta_aluno 
                    SET aluno_id = %s 
                    WHERE aluno_id = %s
                """, (id_novo, id_antigo))
            print("   ✅ resposta_aluno atualizada")
        
        # 6. Truncar tabela original e copiar dados da temporária
        cursor.execute("TRUNCATE TABLE aluno")
        cursor.execute("INSERT INTO aluno SELECT * FROM aluno_temp")
        
        # 7. Reativar verificação de chaves estrangeiras
        cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
        
        # 8. Configurar AUTO_INCREMENT para próximo ID disponível
        proximo_id = max(mapeamento_ids.values()) + 1
        cursor.execute(f"ALTER TABLE aluno AUTO_INCREMENT = {proximo_id}")
        
        conexao.commit()
        
        print(f"\n✅ Migração concluída!")
        print(f"📈 Próximo ID será: {proximo_id}")
        print(f"📊 Mapeamento de IDs criado: {len(mapeamento_ids)} registros")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro na migração: {e}")
        conexao.rollback()
        return False

def configurar_auto_increment_5_digitos(cursor, conexao):
    """Configura o AUTO_INCREMENT para começar em 10000 se não há alunos"""
    try:
        cursor.execute("SELECT COUNT(*) as total FROM aluno")
        total = cursor.fetchone()['total']
        
        if total == 0:
            print("📝 Configurando AUTO_INCREMENT para 10000 (primeiro ID de 5 dígitos)")
            cursor.execute("ALTER TABLE aluno AUTO_INCREMENT = 10000")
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
        
        # Verificar se todos os IDs têm 5 dígitos
        cursor.execute("SELECT id FROM aluno WHERE id < 10000 OR id > 99999")
        ids_invalidos = cursor.fetchall()
        
        if ids_invalidos:
            print(f"❌ Encontrados {len(ids_invalidos)} IDs inválidos (não têm 5 dígitos)")
            for registro in ids_invalidos:
                print(f"   ID inválido: {registro['id']}")
            return False
        
        # Contar total de alunos
        cursor.execute("SELECT COUNT(*) as total FROM aluno")
        total = cursor.fetchone()['total']
        
        # Verificar AUTO_INCREMENT
        cursor.execute("SHOW TABLE STATUS LIKE 'aluno'")
        status = cursor.fetchone()
        auto_increment = status['Auto_increment']
        
        print("✅ Validação concluída:")
        print(f"   📊 Total de alunos: {total}")
        print(f"   📈 Próximo AUTO_INCREMENT: {auto_increment}")
        print(f"   ✅ Todos os IDs têm 5 dígitos")
        
        return True
        
    except Exception as e:
        print(f"❌ Erro na validação: {e}")
        return False

def main():
    """Função principal"""
    print("🚀 MIGRAÇÃO: Códigos de Matrícula de 5 Dígitos")
    print("=" * 55)
    print("📝 Esta migração ajustará os IDs dos alunos para 5 dígitos")
    print("📝 O ID do aluno será sua própria matrícula")
    print("=" * 55)
    
    # Conectar ao banco
    conexao = conectar_db()
    if not conexao:
        sys.exit(1)
    
    try:
        cursor = conexao.cursor(pymysql.cursors.DictCursor)
        
        # 1. Verificar estado atual
        print("\n1. 📊 Verificando estado atual...")
        total, min_id, max_id = verificar_alunos_existentes(cursor)
        
        # 2. Decidir estratégia baseada no estado atual
        if total == 0:
            print("\n2. 📝 Nenhum aluno encontrado - configurando para novos cadastros...")
            configurar_auto_increment_5_digitos(cursor, conexao)
            
        elif min_id and min_id >= 10000:
            print("\n2. ✅ Todos os alunos já têm IDs de 5 dígitos!")
            validar_migracao(cursor)
            
        else:
            print(f"\n2. 🔄 Necessária migração de {total} alunos...")
            
            # Confirmar migração
            resposta = input("⚠️  Deseja continuar com a migração? (s/N): ").lower()
            if resposta != 's':
                print("❌ Migração cancelada pelo usuário")
                return
            
            # 3. Backup
            print("\n3. 💾 Criando backup...")
            nome_backup = backup_tabela_aluno(cursor, conexao)
            if not nome_backup:
                print("❌ Falha no backup - abortando migração")
                return
            
            # 4. Migrar
            print("\n4. 🔄 Executando migração...")
            if migrar_ids_para_5_digitos(cursor, conexao):
                # 5. Validar
                print("\n5. ✅ Validando resultado...")
                if validar_migracao(cursor):
                    print("\n🎉 MIGRAÇÃO CONCLUÍDA COM SUCESSO!")
                    print(f"💾 Backup disponível em: {nome_backup}")
                else:
                    print("\n❌ Falha na validação")
            else:
                print("\n❌ Falha na migração")
        
    except Exception as e:
        print(f"\n❌ Erro geral: {e}")
        
    finally:
        conexao.close()
        print("\n🔌 Conexão com banco fechada")

if __name__ == "__main__":
    main() 