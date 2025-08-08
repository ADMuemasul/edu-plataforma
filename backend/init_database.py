#!/usr/bin/env python3
"""
Script para inicializar o banco de dados na primeira execução
"""

import os
import sys
from app import app, db
from database import User, Escola, Turma, Aluno, PlanoAula, Habilidade, Questao, Alternativa, Caderno, BlocoCaderno, BlocoQuestao, ResultadoAluno, RespostaAluno
from werkzeug.security import generate_password_hash

def init_database():
    """Inicializa o banco de dados com as tabelas necessárias"""
    with app.app_context():
        print("🚀 Inicializando banco de dados...")
        
        # Criar todas as tabelas
        db.create_all()
        print("✅ Tabelas criadas com sucesso!")
        
        # Verificar se já existe usuário admin
        admin_user = User.query.filter_by(email='admin@edu.com').first()
        if not admin_user:
            # Criar usuário admin padrão
            admin_user = User(
                nome='Administrador',
                email='admin@edu.com',
                senha=generate_password_hash('admin123'),
                papel='admin'
            )
            db.session.add(admin_user)
            db.session.commit()
            print("✅ Usuário administrador criado!")
            print("📧 Email: admin@edu.com")
            print("🔑 Senha: admin123")
        else:
            print("ℹ️  Usuário administrador já existe")
        
        # Verificar se existem habilidades
        habilidades_count = Habilidade.query.count()
        if habilidades_count == 0:
            print("⚠️  Nenhuma habilidade BNCC encontrada.")
            print("💡 Execute o script de importação de habilidades para popular o banco.")
        else:
            print(f"✅ {habilidades_count} habilidades BNCC encontradas no banco")

if __name__ == "__main__":
    init_database() 