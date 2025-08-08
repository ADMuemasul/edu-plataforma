from database import User
from app import app

with app.app_context():
    user = User.query.filter_by(name='MATEUS OLIVEIRA DA CONCEICAO').first()
    if user:
        print(f"Usuário: {user.name}")
        print(f"Email: {user.email}")
        print(f"WhatsApp: {user.whatsapp if user.whatsapp else 'Não cadastrado'}")
    else:
        print("Usuário não encontrado") 