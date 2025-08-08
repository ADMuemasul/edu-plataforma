#!/usr/bin/env python3
"""
Migração: Questões Compartilhadas Nacionalmente
Remove escola_id da tabela questao para criar sistema de questões compartilhadas
seguindo padrão BNCC nacional.
"""

import pymysql
from datetime import datetime
import json

# Configurações do banco
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '20220015779Ma@',
    'database': 'eduplataforma',
    'charset': 'utf8mb4'
}

def criar_backup_questoes():
    """Criar backup das questões antes da migração"""
    try:
        conn = pymysql.connect(**DB_CONFIG)
        cursor = conn.cursor(pymysql.cursors.DictCursor)
        
        # Buscar todas as questões
        cursor.execute("SELECT * FROM questao")
        questoes = cursor.fetchall()
        
        # Criar nome do backup com timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_filename = f"questao_backup_compartilhadas_{timestamp}.json"
        
        # Converter datetime para string no backup
        for questao in questoes:
            if questao.get('criado_em'):
                questao['criado_em'] = questao['criado_em'].isoformat()
        
        # Salvar backup
        with open(backup_filename, 'w', encoding='utf-8') as f:
            json.dump(questoes, f, indent=2, ensure_ascii=False)
        
        print(f"✅ Backup criado: {backup_filename}")
        print(f"📊 {len(questoes)} questões salvas no backup")
        
        cursor.close()
        conn.close()
        return len(questoes)
        
    except Exception as e:
        print(f"❌ Erro ao criar backup: {e}")
        return 0

def verificar_estrutura_atual():
    """Verificar estrutura atual da tabela questao"""
    try:
        conn = pymysql.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        # Verificar se coluna escola_id existe
        cursor.execute("""
            SELECT COLUMN_NAME 
            FROM INFORMATION_SCHEMA.COLUMNS 
            WHERE TABLE_SCHEMA = 'eduplataforma' 
            AND TABLE_NAME = 'questao' 
            AND COLUMN_NAME = 'escola_id'
        """)
        
        escola_id_existe = cursor.fetchone() is not None
        
        # Verificar estrutura completa
        cursor.execute("DESCRIBE questao")
        colunas = cursor.fetchall()
        
        print("📋 Estrutura atual da tabela questao:")
        for coluna in colunas:
            print(f"   - {coluna[0]} ({coluna[1]})")
        
        cursor.close()
        conn.close()
        
        return escola_id_existe, len(colunas)
        
    except Exception as e:
        print(f"❌ Erro ao verificar estrutura: {e}")
        return False, 0

def analisar_questoes_por_escola():
    """Analisar distribuição atual de questões por escola"""
    try:
        conn = pymysql.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        # Contar questões por escola
        cursor.execute("""
            SELECT escola_id, COUNT(*) as total_questoes
            FROM questao 
            WHERE escola_id IS NOT NULL
            GROUP BY escola_id
            ORDER BY total_questoes DESC
        """)
        
        distribuicao = cursor.fetchall()
        
        if distribuicao:
            print("📊 Distribuição atual de questões por escola:")
            for escola_id, total in distribuicao:
                print(f"   - Escola {escola_id}: {total} questões")
        else:
            print("📊 Nenhuma questão vinculada a escolas específicas")
        
        # Contar total
        cursor.execute("SELECT COUNT(*) FROM questao")
        total_questoes = cursor.fetchone()[0]
        print(f"📈 Total de questões no sistema: {total_questoes}")
        
        cursor.close()
        conn.close()
        
        return distribuicao, total_questoes
        
    except Exception as e:
        print(f"❌ Erro ao analisar questões: {e}")
        return [], 0

def remover_escola_id_questoes():
    """Remover coluna escola_id da tabela questao"""
    try:
        conn = pymysql.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        print("🔄 Removendo coluna escola_id da tabela questao...")
        
        # 1. Primeiro, remover constraint de foreign key se existir
        try:
            cursor.execute("SHOW CREATE TABLE questao")
            create_table = cursor.fetchone()[1]
            
            if 'CONSTRAINT' in create_table and 'escola_id' in create_table:
                print("🗑️  Removendo constraint de foreign key...")
                # Vou tentar diferentes nomes de constraint comuns
                for constraint_name in ['questao_ibfk_3', 'fk_questao_escola', 'fk_escola_id']:
                    try:
                        cursor.execute(f"ALTER TABLE questao DROP FOREIGN KEY {constraint_name}")
                        print(f"✅ Constraint {constraint_name} removida")
                        break
                    except:
                        continue
        except Exception as e:
            print(f"⚠️  Constraint pode não existir: {e}")
        
        # 2. Remover a coluna escola_id
        cursor.execute("ALTER TABLE questao DROP COLUMN escola_id")
        print("✅ Coluna escola_id removida")
        
        # 3. Verificar estrutura final
        cursor.execute("DESCRIBE questao")
        colunas_finais = cursor.fetchall()
        
        print("📋 Estrutura final da tabela questao:")
        for coluna in colunas_finais:
            print(f"   - {coluna[0]} ({coluna[1]})")
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return True
        
    except Exception as e:
        print(f"❌ Erro ao remover escola_id: {e}")
        return False

def atualizar_modelo_database():
    """Informações para atualizar o modelo no database.py"""
    print("\n📝 Para completar a migração, atualize o modelo Questao em database.py:")
    print("""
# REMOVER esta linha do modelo Questao:
escola_id = db.Column(db.Integer, db.ForeignKey('escola.id'), nullable=False)

# A estrutura final deve ser:
class Questao(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    enunciado = db.Column(db.Text, nullable=False)
    imagem = db.Column(db.LongText)
    habilidade_id = db.Column(db.Integer, db.ForeignKey('habilidade.id'), nullable=False)
    ano = db.Column(db.Integer, nullable=False)  # 1 a 9
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    criado_em = db.Column(db.DateTime, default=datetime.utcnow)
    componente = db.Column(db.String(50))
    dificuldade = db.Column(db.String(20))
    alternativa_a = db.Column(db.Text)
    alternativa_b = db.Column(db.Text)
    alternativa_c = db.Column(db.Text)
    alternativa_d = db.Column(db.Text)
    resposta_correta = db.Column(db.String(1))
    """)

def main():
    """Executar migração completa"""
    print("🚀 Migração: Questões Compartilhadas Nacionalmente")
    print("=" * 60)
    print("Objetivo: Remover escola_id das questões para criar sistema")
    print("de questões compartilhadas seguindo padrão BNCC nacional")
    print("=" * 60)
    
    # 1. Verificar estrutura atual
    print("\n📋 1. Verificando estrutura atual...")
    escola_id_existe, total_colunas = verificar_estrutura_atual()
    
    if not escola_id_existe:
        print("✅ Coluna escola_id já não existe. Migração não necessária.")
        return
    
    # 2. Analisar questões atuais
    print("\n📊 2. Analisando questões atuais...")
    distribuicao, total_questoes = analisar_questoes_por_escola()
    
    # 3. Criar backup
    print("\n💾 3. Criando backup...")
    questoes_backup = criar_backup_questoes()
    
    if questoes_backup == 0:
        print("❌ Falha no backup. Abortando migração por segurança.")
        return
    
    # 4. Confirmar migração
    print(f"\n⚠️  ATENÇÃO: Esta migração irá:")
    print(f"   - Remover coluna escola_id de {total_questoes} questões")
    print(f"   - Tornar todas as questões compartilhadas nacionalmente")
    print(f"   - Backup criado com {questoes_backup} questões")
    
    resposta = input("\n❓ Continuar com a migração? (s/N): ").lower()
    
    if resposta != 's':
        print("❌ Migração cancelada pelo usuário")
        return
    
    # 5. Executar migração
    print("\n🔄 4. Executando migração...")
    sucesso = remover_escola_id_questoes()
    
    if sucesso:
        print("\n✅ Migração concluída com sucesso!")
        print("🎯 Questões agora são compartilhadas nacionalmente")
        print("📚 Todas as escolas podem acessar todas as questões")
        print("🇧🇷 Sistema alinhado com padrão BNCC nacional")
        
        # 6. Instruções finais
        atualizar_modelo_database()
        
        print(f"\n📁 Backup salvo para rollback se necessário")
        print("🔄 Próximos passos:")
        print("   1. Atualizar modelo Questao em database.py")
        print("   2. Atualizar endpoints do backend")
        print("   3. Atualizar frontend (questoes.html)")
        print("   4. Testar criação e edição de questões")
    else:
        print("\n❌ Migração falhou. Verifique os logs acima.")

if __name__ == "__main__":
    main() 