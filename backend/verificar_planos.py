#!/usr/bin/env python
# -*- coding: utf-8 -*-

from database import db, PlanoAula
from app import app

def verificar_planos():
    with app.app_context():
        planos = PlanoAula.query.all()
        print(f"Total de planos no banco: {len(planos)}")
        
        if len(planos) > 0:
            print("\nPrimeiros 5 planos:")
            for p in planos[:5]:
                print(f"ID: {p.id} | Título: {p.titulo} | User ID: {p.user_id} | Data: {p.criado_em}")
        else:
            print("Nenhum plano encontrado no banco de dados.")

if __name__ == "__main__":
    verificar_planos() 