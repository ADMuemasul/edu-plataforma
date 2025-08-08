from flask import Blueprint, request, jsonify, session
from database_simple import get_user_by_email, create_user
import hashlib

auth_bp = Blueprint('auth', __name__)

def hash_password(password):
    """Hash da senha usando SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

@auth_bp.route('/register', methods=['POST'])
def register():
    try:
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')
        nome = data.get('nome', 'Usuário')
        tipo = data.get('tipo', 'professor')
        
        if not email or not password:
            return jsonify({'error': 'Email e senha são obrigatórios'}), 400
        
        # Verificar se usuário já existe
        existing_user = get_user_by_email(email)
        if existing_user:
            return jsonify({'error': 'Email já cadastrado'}), 400
        
        # Criar novo usuário
        hashed_password = hash_password(password)
        user_id = create_user(email, hashed_password, nome, tipo)
        
        return jsonify({
            'message': 'Usuário criado com sucesso',
            'user_id': user_id
        }), 201
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')
        
        if not email or not password:
            return jsonify({'error': 'Email e senha são obrigatórios'}), 400
        
        # Buscar usuário
        user = get_user_by_email(email)
        if not user:
            return jsonify({'error': 'Usuário não encontrado'}), 404
        
        # Verificar senha
        hashed_password = hash_password(password)
        if user['senha'] != hashed_password:
            return jsonify({'error': 'Senha incorreta'}), 401
        
        # Criar sessão
        session['user_id'] = user['id']
        session['user_email'] = user['email']
        session['user_nome'] = user['nome']
        session['user_tipo'] = user['tipo']
        
        return jsonify({
            'message': 'Login realizado com sucesso',
            'user': {
                'id': user['id'],
                'email': user['email'],
                'nome': user['nome'],
                'tipo': user['tipo']
            }
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/logout', methods=['POST'])
def logout():
    session.clear()
    return jsonify({'message': 'Logout realizado com sucesso'}), 200

@auth_bp.route('/current-user', methods=['GET'])
def current_user():
    if 'user_id' not in session:
        return jsonify({'error': 'Usuário não autenticado'}), 401
    
    return jsonify({
        'user': {
            'id': session['user_id'],
            'email': session['user_email'],
            'nome': session['user_nome'],
            'tipo': session['user_tipo']
        }
    }), 200

@auth_bp.route('/test-session', methods=['GET'])
def test_session():
    """Endpoint para testar se a sessão está funcionando"""
    print(f"[DEBUG] test_session - Session keys: {list(session.keys())}")
    print(f"[DEBUG] test_session - Session data: {dict(session)}")
    
    return jsonify({
        'session_active': 'user_id' in session,
        'user_id': session.get('user_id'),
        'user_email': session.get('user_email'),
        'user_nome': session.get('user_nome'),
        'session_keys': list(session.keys()),
        'message': 'Teste de sessão realizado'
    }), 200 