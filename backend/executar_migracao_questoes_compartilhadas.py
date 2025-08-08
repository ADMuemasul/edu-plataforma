#!/usr/bin/env python3
"""
Migração: Questões Compartilhadas Nacionalmente
Remove escola_id da tabela questao usando Flask app
"""

from app import app, db
import json
from datetime import datetime

def main():
    """Executar migração usando Flask app"""
    with app.app_context():
        print("🚀 Migração: Questões Compartilhadas Nacionalmente")
        print("=" * 60)
        
        # 1. Verificar estrutura atual
        print("\n📋 1. Verificando estrutura atual...")
        try:
            # Verificar se escola_id existe usando SQL direto
            result = db.engine.execute("DESCRIBE questao")
            colunas = [row[0] for row in result]
            
            print("📋 Colunas atuais da tabela questao:")
            for coluna in colunas:
                print(f"   - {coluna}")
            
            if 'escola_id' not in colunas:
                print("✅ Coluna escola_id já não existe. Migração não necessária.")
                return
                
        except Exception as e:
            print(f"❌ Erro ao verificar estrutura: {e}")
            return
        
        # 2. Criar backup
        print("\n💾 2. Criando backup...")
        try:
            # Buscar todas as questões usando SQL direto
            result = db.engine.execute("SELECT * FROM questao")
            questoes = []
            for row in result:
                questao_dict = dict(row)
                # Converter datetime para string
                if questao_dict.get('criado_em'):
                    questao_dict['criado_em'] = questao_dict['criado_em'].isoformat()
                questoes.append(questao_dict)
            
            # Salvar backup
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_filename = f"questao_backup_compartilhadas_{timestamp}.json"
            
            with open(backup_filename, 'w', encoding='utf-8') as f:
                json.dump(questoes, f, indent=2, ensure_ascii=False)
            
            print(f"✅ Backup criado: {backup_filename}")
            print(f"📊 {len(questoes)} questões salvas no backup")
            
        except Exception as e:
            print(f"❌ Erro ao criar backup: {e}")
            return
        
        # 3. Analisar distribuição
        print("\n📊 3. Analisando questões por escola...")
        try:
            result = db.engine.execute("""
                SELECT escola_id, COUNT(*) as total 
                FROM questao 
                WHERE escola_id IS NOT NULL 
                GROUP BY escola_id
            """)
            
            distribuicao = list(result)
            if distribuicao:
                print("📊 Distribuição atual:")
                for escola_id, total in distribuicao:
                    print(f"   - Escola {escola_id}: {total} questões")
            else:
                print("📊 Nenhuma questão vinculada a escolas")
                
        except Exception as e:
            print(f"⚠️  Erro ao analisar distribuição: {e}")
        
        # 4. Confirmar migração
        print(f"\n⚠️  ATENÇÃO: Esta migração irá:")
        print(f"   - Remover coluna escola_id de {len(questoes)} questões")
        print(f"   - Tornar todas as questões compartilhadas nacionalmente")
        print(f"   - Backup foi criado: {backup_filename}")
        
        resposta = input("\n❓ Continuar com a migração? (s/N): ").lower()
        
        if resposta != 's':
            print("❌ Migração cancelada pelo usuário")
            return
        
        # 5. Executar migração
        print("\n🔄 4. Executando migração...")
        try:
            # Remover foreign key constraints se existirem
            try:
                print("🗑️  Tentando remover constraints...")
                # Tentar remover constraint comum
                db.engine.execute("ALTER TABLE questao DROP FOREIGN KEY questao_ibfk_3")
                print("✅ Constraint questao_ibfk_3 removida")
            except:
                print("⚠️  Constraint não encontrada (normal)")
            
            # Remover coluna escola_id
            print("🗑️  Removendo coluna escola_id...")
            db.engine.execute("ALTER TABLE questao DROP COLUMN escola_id")
            print("✅ Coluna escola_id removida com sucesso!")
            
            # Verificar resultado
            result = db.engine.execute("DESCRIBE questao")
            colunas_finais = [row[0] for row in result]
            
            print("\n📋 Estrutura final da tabela questao:")
            for coluna in colunas_finais:
                print(f"   ✓ {coluna}")
            
        except Exception as e:
            print(f"❌ Erro durante migração: {e}")
            return
        
        print("\n✅ Migração concluída com sucesso!")
        print("🎯 Questões agora são compartilhadas nacionalmente")
        print("📚 Todas as escolas podem acessar todas as questões")
        print("🇧🇷 Sistema alinhado com padrão BNCC nacional")
        
        print("\n🔄 Próximos passos:")
        print("   1. ✓ Migração do banco concluída")
        print("   2. Atualizar modelo Questao em database.py")
        print("   3. Atualizar frontend questoes.html")
        print("   4. Testar criação de questões")

if __name__ == "__main__":
    main() 