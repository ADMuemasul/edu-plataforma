#!/usr/bin/env python3
"""
Script de migração para atualizar usuários existentes com os novos campos
"""
import sys
import os

# Adicionar o diretório backend ao path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database import db, User, init_db
from app import app

def migrar_usuarios():
    """Migra usuários existentes para o novo formato"""
    print("🔄 Iniciando migração de usuários...")
    
    with app.app_context():
        try:
            # Buscar todos os usuários
            usuarios = User.query.all()
            
            if not usuarios:
                print("ℹ️  Nenhum usuário encontrado para migrar")
                return
            
            usuarios_atualizados = 0
            
            for usuario in usuarios:
                mudancas = False
                
                # Adicionar tipo_usuario se não existir
                if not hasattr(usuario, 'tipo_usuario') or usuario.tipo_usuario is None:
                    # Primeiro usuário vira admin, outros ficam normal
                    if usuario.id == 1 or usuario.email == 'admin@escola.com':
                        usuario.tipo_usuario = 'admin'
                    else:
                        usuario.tipo_usuario = 'normal'
                    mudancas = True
                
                # Adicionar ativo se não existir
                if not hasattr(usuario, 'ativo') or usuario.ativo is None:
                    usuario.ativo = True
                    mudancas = True
                
                if mudancas:
                    usuarios_atualizados += 1
                    print(f"✅ Usuário '{usuario.name}' ({usuario.email}) atualizado para tipo '{usuario.tipo_usuario}'")
            
            if usuarios_atualizados > 0:
                db.session.commit()
                print(f"🎉 {usuarios_atualizados} usuários migrados com sucesso!")
            else:
                print("ℹ️  Todos os usuários já estavam atualizados")
                
        except Exception as e:
            print(f"❌ Erro durante a migração: {str(e)}")
            db.session.rollback()
            return False
    
    return True

if __name__ == '__main__':
    print("=" * 50)
    print("    MIGRAÇÃO DE USUÁRIOS - EDU PLATAFORMA")
    print("=" * 50)
    
    if migrar_usuarios():
        print("\n✅ Migração concluída com sucesso!")
        print("\n📋 Próximos passos:")
        print("1. Inicie o servidor: python app.py")
        print("2. Acesse /dashboard")
        print("3. Clique em 'Gerenciar Usuários' (apenas para admins)")
        print("\n🔑 Login admin padrão:")
        print("Email: admin@escola.com")
        print("Senha: senha123")
    else:
        print("\n❌ Migração falhou!")
        sys.exit(1) 