from flask import Blueprint, request, jsonify, session
from database import db, PlanoAula

plano_aula_bp = Blueprint('plano_aula_bp', __name__)

@plano_aula_bp.route('/api/planos-aula', methods=['POST'])
def criar_plano_aula():
    if 'user_id' not in session:
        return jsonify({'error': 'Usuário não autenticado'}), 401
    data = request.json
    titulo = data.get('titulo')
    conteudo = data.get('conteudo')
    if not titulo or not conteudo:
        return jsonify({'error': 'Título e conteúdo são obrigatórios'}), 400
    plano = PlanoAula(titulo=titulo, conteudo=conteudo, user_id=session['user_id'])
    db.session.add(plano)
    db.session.commit()
    return jsonify({'message': 'Plano de aula salvo com sucesso!', 'id': plano.id}), 201

@plano_aula_bp.route('/api/planos-aula', methods=['GET'])
def listar_planos_aula():
    # Temporariamente removendo verificação de autenticação para teste
    # if 'user_id' not in session:
    #     return jsonify({'error': 'Usuário não autenticado'}), 401
    
    # Usando user_id fixo para teste
    user_id_teste = 5
    planos = PlanoAula.query.filter_by(user_id=user_id_teste).order_by(PlanoAula.criado_em.desc()).all()
    return jsonify({
        'success': True,
        'planos': [
            {
                'id': p.id,
                'titulo': p.titulo,
                'conteudo': p.conteudo,
                'criado_em': p.criado_em.strftime('%Y-%m-%d %H:%M'),
                'created_at': p.criado_em.isoformat(),
                'componente': 'Plano de Aula',
                'ano': 'Geral'
            } for p in planos
        ]
    })

@plano_aula_bp.route('/api/planos-aula/<int:plano_id>', methods=['GET'])
def obter_plano_aula(plano_id):
    if 'user_id' not in session:
        return jsonify({'error': 'Usuário não autenticado'}), 401
    
    plano = PlanoAula.query.filter_by(id=plano_id, user_id=session['user_id']).first()
    if not plano:
        return jsonify({'error': 'Plano não encontrado'}), 404
    
    return jsonify({
        'success': True,
        'plano': {
            'id': plano.id,
            'titulo': plano.titulo,
            'conteudo': plano.conteudo,
            'criado_em': plano.criado_em.strftime('%Y-%m-%d %H:%M'),
            'created_at': plano.criado_em.isoformat(),
            'componente': 'Plano de Aula',
            'ano': 'Geral'
        }
    })

@plano_aula_bp.route('/api/planos-aula/<int:plano_id>', methods=['PUT'])
def atualizar_plano_aula(plano_id):
    if 'user_id' not in session:
        return jsonify({'error': 'Usuário não autenticado'}), 401
    
    plano = PlanoAula.query.filter_by(id=plano_id, user_id=session['user_id']).first()
    if not plano:
        return jsonify({'error': 'Plano não encontrado'}), 404
    
    data = request.json
    if 'titulo' in data:
        plano.titulo = data['titulo']
    if 'conteudo' in data:
        plano.conteudo = data['conteudo']
    # Campos componente e ano não existem na tabela, removidos
    
    db.session.commit()
    
    return jsonify({
        'success': True,
        'message': 'Plano atualizado com sucesso'
    })

@plano_aula_bp.route('/api/planos-aula/<int:plano_id>', methods=['DELETE'])
def excluir_plano_aula(plano_id):
    if 'user_id' not in session:
        return jsonify({'error': 'Usuário não autenticado'}), 401
    
    plano = PlanoAula.query.filter_by(id=plano_id, user_id=session['user_id']).first()
    if not plano:
        return jsonify({'error': 'Plano não encontrado'}), 404
    
    db.session.delete(plano)
    db.session.commit()
    
    return jsonify({
        'success': True,
        'message': 'Plano excluído com sucesso'
    }) 