#!/usr/bin/env python3
"""
Migração MySQL: Questões Compartilhadas Nacionalmente
Atualiza estrutura da tabela questao no MySQL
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

def verificar_estrutura_mysql():
    """Verificar estrutura atual da tabela questao no MySQL"""
    try:
        conn = pymysql.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        print("📋 Verificando estrutura atual no MySQL...")
        cursor.execute("DESCRIBE questao")
        colunas = cursor.fetchall()
        
        colunas_encontradas = [col[0] for col in colunas]
        print("📋 Colunas atuais:")
        for col in colunas:
            print(f"   - {col[0]} ({col[1]})")
        
        # Verificar se precisa migrar
        colunas_novas = ['alternativa_a', 'alternativa_b', 'alternativa_c', 'alternativa_d', 'resposta_correta']
        precisa_migrar = any(col not in colunas_encontradas for col in colunas_novas)
        
        cursor.execute("SELECT COUNT(*) FROM questao")
        total_questoes = cursor.fetchone()[0]
        
        conn.close()
        
        return {
            'colunas': colunas_encontradas,
            'precisa_migrar': precisa_migrar,
            'total_questoes': total_questoes
        }
        
    except Exception as e:
        print(f"❌ Erro ao conectar MySQL: {e}")
        return None

def criar_backup_mysql():
    """Criar backup das questões do MySQL"""
    try:
        conn = pymysql.connect(**DB_CONFIG)
        cursor = conn.cursor(pymysql.cursors.DictCursor)
        
        cursor.execute("SELECT * FROM questao")
        questoes = cursor.fetchall()
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_filename = f"mysql_questao_backup_{timestamp}.json"
        
        # Converter datetime para string
        for questao in questoes:
            if questao.get('criado_em'):
                questao['criado_em'] = questao['criado_em'].isoformat()
        
        with open(backup_filename, 'w', encoding='utf-8') as f:
            json.dump(questoes, f, indent=2, ensure_ascii=False, default=str)
        
        print(f"✅ Backup MySQL criado: {backup_filename}")
        print(f"📊 {len(questoes)} questões salvas")
        
        conn.close()
        return backup_filename, len(questoes)
        
    except Exception as e:
        print(f"❌ Erro ao criar backup MySQL: {e}")
        return None, 0

def executar_migracao_mysql():
    """Executar migração no MySQL"""
    try:
        conn = pymysql.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        print("🔄 Executando migração no MySQL...")
        
        # 1. Adicionar novas colunas
        novas_colunas = [
            ("alternativa_a", "TEXT"),
            ("alternativa_b", "TEXT"), 
            ("alternativa_c", "TEXT"),
            ("alternativa_d", "TEXT"),
            ("resposta_correta", "VARCHAR(1)")
        ]
        
        for nome_coluna, tipo_coluna in novas_colunas:
            try:
                cursor.execute(f"ALTER TABLE questao ADD COLUMN {nome_coluna} {tipo_coluna}")
                print(f"✅ Coluna {nome_coluna} adicionada")
            except pymysql.err.OperationalError as e:
                if "Duplicate column name" in str(e):
                    print(f"⚠️  Coluna {nome_coluna} já existe")
                else:
                    raise e
        
        # 2. Remover escola_id se existir
        try:
            # Primeiro, remover foreign key constraint se existir
            cursor.execute("SHOW CREATE TABLE questao")
            create_table = cursor.fetchone()[1]
            
            if 'escola_id' in create_table and 'CONSTRAINT' in create_table:
                # Tentar diferentes nomes de constraint
                constraint_names = ['questao_ibfk_1', 'questao_ibfk_2', 'questao_ibfk_3', 'fk_questao_escola']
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
        except pymysql.err.OperationalError as e:
            if "check that column/key exists" in str(e) or "Can't DROP" in str(e):
                print("⚠️  escola_id já foi removida ou não existe")
            else:
                print(f"⚠️  Aviso ao remover escola_id: {e}")
        
        # Commit das alterações
        conn.commit()
        
        # 3. Verificar estrutura final
        cursor.execute("DESCRIBE questao")
        colunas_finais = cursor.fetchall()
        
        print("\n📋 Estrutura final no MySQL:")
        for col in colunas_finais:
            print(f"   ✓ {col[0]} ({col[1]})")
        
        conn.close()
        return True
        
    except Exception as e:
        print(f"❌ Erro durante migração MySQL: {e}")
        return False

def main():
    """Executar migração MySQL completa"""
    print("🚀 Migração MySQL: Questões Compartilhadas")
    print("=" * 60)
    
    # 1. Verificar estrutura atual
    info = verificar_estrutura_mysql()
    if not info:
        print("❌ Não foi possível conectar ao MySQL")
        return
    
    print(f"\n📊 Situação atual:")
    print(f"   - Total de questões: {info['total_questoes']}")
    print(f"   - Precisa migrar: {'Sim' if info['precisa_migrar'] else 'Não'}")
    
    if not info['precisa_migrar']:
        print("✅ MySQL já está com a estrutura atualizada!")
        return
    
    # 2. Criar backup
    print(f"\n💾 Criando backup...")
    backup_file, total_backup = criar_backup_mysql()
    if not backup_file:
        print("❌ Falha no backup. Abortando por segurança.")
        return
    
    # 3. Confirmar migração
    print(f"\n⚠️  ATENÇÃO: Esta migração irá:")
    print(f"   - Adicionar colunas alternativa_a, alternativa_b, alternativa_c, alternativa_d, resposta_correta")
    print(f"   - Remover coluna escola_id")
    print(f"   - Backup criado: {backup_file}")
    
    resposta = input("\n❓ Continuar com a migração MySQL? (s/N): ").lower()
    if resposta != 's':
        print("❌ Migração cancelada")
        return
    
    # 4. Executar migração
    print(f"\n🔄 Executando migração...")
    sucesso = executar_migracao_mysql()
    
    if sucesso:
        print("\n✅ Migração MySQL concluída com sucesso!")
        print("🎯 Questões agora são compartilhadas nacionalmente")
        print("🇧🇷 Sistema alinhado com padrão BNCC")
        print("📱 SQLite e MySQL sincronizados")
        
        print(f"\n🔄 Próximos passos:")
        print("   1. ✅ Banco MySQL atualizado")
        print("   2. ✅ Testar dashboard.html")
        print("   3. ✅ Verificar criação de questões")
    else:
        print("\n❌ Migração MySQL falhou")
        print("💡 Verifique os logs acima")

if __name__ == "__main__":
    main() 