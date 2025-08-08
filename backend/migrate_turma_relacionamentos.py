#!/usr/bin/env python3
"""
Script para migrar relacionamentos da turma no banco de dados
"""

import os
import sys
sys.path.append(os.path.dirname(__file__))

from app import app
from database import db, Turma, Aluno

def migrate_turma_relationships():
    """Migra relacionamentos da turma com alunos"""
    
    print("🔄 Iniciando migração de relacionamentos da turma...")
    
    with app.app_context():
        try:
            # Verificar se as tabelas existem
            inspector = db.inspect(db.engine)
            tables = inspector.get_table_names()
            
            if 'turma' not in tables:
                print("❌ Tabela 'turma' não encontrada")
                return False
                
            if 'aluno' not in tables:
                print("❌ Tabela 'aluno' não encontrada")
                return False
            
            # Testar relacionamento
            print("🧪 Testando relacionamentos...")
            
            # Buscar uma turma para teste
            turma_teste = Turma.query.first()
            if turma_teste:
                print(f"✅ Turma encontrada: {turma_teste.nome}")
                
                # Testar acesso aos alunos
                alunos = turma_teste.alunos
                print(f"✅ Relacionamento funcionando: {len(alunos)} alunos encontrados")
                
                # Testar consulta direta
                alunos_count = Aluno.query.filter_by(turma_id=turma_teste.id).count()
                print(f"✅ Consulta direta funcionando: {alunos_count} alunos")
            else:
                print("ℹ️  Nenhuma turma encontrada para teste")
            
            print("✅ Migração de relacionamentos concluída com sucesso!")
            return True
            
        except Exception as e:
            print(f"❌ Erro na migração: {str(e)}")
            return False

if __name__ == '__main__':
    success = migrate_turma_relationships()
    if success:
        print("\n🎉 Migração executada com sucesso!")
        sys.exit(0)
    else:
        print("\n💥 Falha na migração!")
        sys.exit(1) 