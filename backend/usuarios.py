from flask import Blueprint, request, jsonify, session, render_template, redirect, url_for
from database import db, User, create_user
from functools import wraps

usuarios_bp = Blueprint('usuarios_bp', __name__)

def admin_required(f):
    """Decorator para verificar se o usuário é administrador"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return jsonify({'error': 'Usuário não autenticado'}), 401
        
        user = User.query.get(session['user_id'])
        if not user or not user.is_admin():
            return jsonify({'error': 'Acesso negado. Apenas administradores podem acessar esta funcionalidade.'}), 403
        
        return f(*args, **kwargs)
    return decorated_function

@usuarios_bp.route('/usuarios')
def usuarios_page():
    """Página de gestão de usuários - apenas para admins"""
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    
    user = User.query.get(session['user_id'])
    if not user or not user.is_admin():
        return redirect(url_for('dashboard'))
    
    return render_template('usuarios.html', user=session)

@usuarios_bp.route('/api/usuarios', methods=['GET'])
@admin_required
def listar_usuarios():
    """Listar todos os usuários - apenas para admins"""
    try:
        usuarios = User.query.order_by(User.criado_em.desc()).all()
        
        usuarios_data = []
        for usuario in usuarios:
            usuarios_data.append({
                'id': usuario.id,
                'name': usuario.name,
                'email': usuario.email,
                'school': usuario.school,
                'whatsapp': usuario.whatsapp,
                'tipo_usuario': usuario.tipo_usuario,
                'ativo': usuario.ativo,
                'criado_em': usuario.criado_em.strftime('%d/%m/%Y %H:%M') if usuario.criado_em else '',
                'is_current_user': usuario.id == session['user_id']
            })
        
        return jsonify({
            'success': True,
            'usuarios': usuarios_data,
            'total': len(usuarios_data)
        })
    
    except Exception as e:
        return jsonify({'error': f'Erro ao listar usuários: {str(e)}'}), 500

@usuarios_bp.route('/api/usuarios', methods=['POST'])
@admin_required
def criar_usuario():
    """Criar novo usuário - apenas para admins"""
    try:
        data = request.json
        
        # Validar dados obrigatórios
        campos_obrigatorios = ['name', 'email', 'password', 'tipo_usuario']
        for campo in campos_obrigatorios:
            if not data.get(campo):
                return jsonify({'error': f'Campo {campo} é obrigatório'}), 400
        
        # Verificar se email já existe
        if User.query.filter_by(email=data['email']).first():
            return jsonify({'error': 'Este email já está cadastrado'}), 400
        
        # Criar novo usuário
        novo_usuario = User(
            name=data['name'],
            email=data['email'],
            school=data.get('school', ''),
            whatsapp=data.get('whatsapp', ''),
            tipo_usuario=data['tipo_usuario'],
            ativo=data.get('ativo', True)
        )
        novo_usuario.set_password(data['password'])
        
        db.session.add(novo_usuario)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Usuário criado com sucesso!',
            'usuario_id': novo_usuario.id
        }), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Erro ao criar usuário: {str(e)}'}), 500

@usuarios_bp.route('/api/usuarios/<int:usuario_id>', methods=['PUT'])
@admin_required
def editar_usuario(usuario_id):
    """Editar usuário existente - apenas para admins"""
    try:
        usuario = User.query.get_or_404(usuario_id)
        data = request.json
        
        # Não permitir que o admin altere seu próprio tipo de usuário para 'normal'
        if usuario.id == session['user_id'] and data.get('tipo_usuario') == 'normal':
            return jsonify({'error': 'Você não pode alterar seu próprio tipo de usuário para normal'}), 400
        
        # Atualizar dados
        if 'name' in data:
            usuario.name = data['name']
        if 'email' in data:
            # Verificar se o email não está sendo usado por outro usuário
            existing_user = User.query.filter_by(email=data['email']).first()
            if existing_user and existing_user.id != usuario_id:
                return jsonify({'error': 'Este email já está sendo usado por outro usuário'}), 400
            usuario.email = data['email']
        if 'school' in data:
            usuario.school = data['school']
        if 'whatsapp' in data:
            usuario.whatsapp = data['whatsapp']
        if 'tipo_usuario' in data:
            usuario.tipo_usuario = data['tipo_usuario']
        if 'ativo' in data:
            usuario.ativo = data['ativo']
        if 'password' in data and data['password']:
            usuario.set_password(data['password'])
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Usuário atualizado com sucesso!'
        })
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Erro ao editar usuário: {str(e)}'}), 500

@usuarios_bp.route('/api/usuarios/<int:usuario_id>', methods=['DELETE'])
@admin_required
def excluir_usuario(usuario_id):
    """Excluir usuário - apenas para admins"""
    try:
        usuario = User.query.get_or_404(usuario_id)
        
        # Não permitir que o admin exclua a si mesmo
        if usuario.id == session['user_id']:
            return jsonify({'error': 'Você não pode excluir sua própria conta'}), 400
        
        # Verificar se é o último admin
        if usuario.tipo_usuario == 'admin':
            admins_count = User.query.filter_by(tipo_usuario='admin', ativo=True).count()
            if admins_count <= 1:
                return jsonify({'error': 'Não é possível excluir o último administrador do sistema'}), 400
        
        db.session.delete(usuario)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Usuário excluído com sucesso!'
        })
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Erro ao excluir usuário: {str(e)}'}), 500

@usuarios_bp.route('/api/usuarios/<int:usuario_id>/toggle-status', methods=['PATCH'])
@admin_required
def toggle_usuario_status(usuario_id):
    """Ativar/Desativar usuário - apenas para admins"""
    try:
        usuario = User.query.get_or_404(usuario_id)
        
        # Não permitir desativar o próprio usuário
        if usuario.id == session['user_id']:
            return jsonify({'error': 'Você não pode desativar sua própria conta'}), 400
        
        # Se estiver desativando um admin, verificar se não é o último
        if usuario.tipo_usuario == 'admin' and usuario.ativo:
            admins_ativos = User.query.filter_by(tipo_usuario='admin', ativo=True).count()
            if admins_ativos <= 1:
                return jsonify({'error': 'Não é possível desativar o último administrador ativo'}), 400
        
        usuario.ativo = not usuario.ativo
        db.session.commit()
        
        status = 'ativado' if usuario.ativo else 'desativado'
        return jsonify({
            'success': True,
            'message': f'Usuário {status} com sucesso!',
            'novo_status': usuario.ativo
        })
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Erro ao alterar status do usuário: {str(e)}'}), 500

@usuarios_bp.route('/api/usuario-atual', methods=['GET'])
def usuario_atual():
    """Obter dados do usuário logado"""
    if 'user_id' not in session:
        return jsonify({'error': 'Usuário não autenticado'}), 401
    
    try:
        user = User.query.get(session['user_id'])
        if not user:
            return jsonify({'error': 'Usuário não encontrado'}), 404
        
        return jsonify({
            'id': user.id,
            'name': user.name,
            'email': user.email,
            'school': user.school,
            'tipo_usuario': user.tipo_usuario,
            'ativo': user.ativo
        })
    
    except Exception as e:
        return jsonify({'error': f'Erro ao obter dados do usuário: {str(e)}'}), 500

@usuarios_bp.route('/api/usuarios/estatisticas', methods=['GET'])
@admin_required
def estatisticas_usuarios():
    """Obter estatísticas dos usuários - apenas para admins"""
    try:
        total_usuarios = User.query.count()
        usuarios_ativos = User.query.filter_by(ativo=True).count()
        usuarios_inativos = User.query.filter_by(ativo=False).count()
        admins = User.query.filter_by(tipo_usuario='admin').count()
        usuarios_normais = User.query.filter_by(tipo_usuario='normal').count()
        
        return jsonify({
            'success': True,
            'estatisticas': {
                'total': total_usuarios,
                'ativos': usuarios_ativos,
                'inativos': usuarios_inativos,
                'admins': admins,
                'normais': usuarios_normais
            }
        })
    
    except Exception as e:
        return jsonify({'error': f'Erro ao obter estatísticas: {str(e)}'}), 500 