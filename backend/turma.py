from flask import Blueprint, request, jsonify, render_template, session, redirect, url_for
from database import db, Turma, Escola
from math import ceil

turmas_bp = Blueprint('turmas_bp', __name__)

@turmas_bp.route('/')
def view_turmas():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))

    user_id = session['user_id']
    escolas = Escola.query.filter_by(user_id=user_id).all()
    turmas = Turma.query.filter_by(user_id=user_id).all()
    return render_template('turma.html', escolas=escolas, turmas=turmas)

@turmas_bp.route('/turma', methods=['POST'])
def criar_turma():
    print('[LOG] Endpoint criar_turma chamado')
    if 'user_id' not in session:
        print('[LOG] Usuário não autenticado')
        return jsonify({'error': 'Não autenticado'}), 401
    data = request.get_json()
    print('[LOG] Dados recebidos:', data)
    nome = data.get('nome', '').strip()
    ano = data.get('ano')
    escola_id = data.get('escola_id')
    turno = data.get('turno')
    user_id = session['user_id']
    if not all([nome, ano, escola_id, turno]):
        print('[LOG] Campos obrigatórios faltando')
        return jsonify({'error': 'Todos os campos são obrigatórios'}), 400
    if Turma.query.filter_by(nome=nome, escola_id=escola_id, user_id=user_id).first():
        print('[LOG] Turma já cadastrada nesta escola')
        return jsonify({'error': 'Turma já cadastrada nesta escola'}), 400
    nova_turma = Turma(nome=nome, ano=ano, escola_id=escola_id, turno=turno, user_id=user_id)
    db.session.add(nova_turma)
    db.session.commit()
    print('[LOG] Turma salva no banco:', nova_turma.id)
    return jsonify({'success': True, 'message': 'Turma cadastrada com sucesso!', 'turma': {'id': nova_turma.id, 'nome': nova_turma.nome, 'ano': nova_turma.ano, 'turno': nova_turma.turno, 'escola_id': nova_turma.escola_id}})

@turmas_bp.route('/turma/<int:id>', methods=['DELETE'])
def excluir_turma(id):
    if 'user_id' not in session:
        return jsonify({"error": "Não autenticado"}), 401

    user_id = session['user_id']
    turma = Turma.query.filter_by(id=id, user_id=user_id).first()
    
    if not turma:
        return jsonify({"error": "Turma não encontrada"}), 404
    
    # Verificar TODAS as dependências da turma
    from database import Aluno, Questao, ResultadoAluno
    
    # 1. Verificar alunos vinculados
    alunos_count = Aluno.query.filter_by(turma_id=id).count()
    if alunos_count > 0:
        return jsonify({"error": f"Não é possível excluir turma com {alunos_count} aluno(s) vinculado(s)"}), 400
    
    # 2. Questões agora estão vinculadas à escola+ano, não à turma
    # Verificação removida pois questões não dependem mais de turmas específicas

    try:
        db.session.delete(turma)
        db.session.commit()
        return jsonify({"success": True, "message": "Turma excluída com sucesso."})
    except Exception as e:
        db.session.rollback()
        
        # Analisar o tipo de erro
        error_msg = str(e)
        if 'foreign key constraint fails' in error_msg.lower():
            if 'questao' in error_msg:
                return jsonify({"error": "Não é possível excluir turma com questões vinculadas"}), 400
            elif 'aluno' in error_msg:
                return jsonify({"error": "Não é possível excluir turma com alunos vinculados"}), 400
            else:
                return jsonify({"error": "Não é possível excluir turma - existem dados vinculados"}), 400
        else:
            return jsonify({"error": f"Erro ao excluir turma: {str(e)}"}), 500

# Endpoint para AJAX do cadastro de aluno (dropdown dinâmico de turmas por escola)
@turmas_bp.route('/lista.json')
def listar_turmas_json():
    if 'user_id' not in session:
        return jsonify([])

    user_id = session['user_id']
    escola_id = request.args.get("escola_id")
    turmas = Turma.query.filter_by(escola_id=escola_id, user_id=user_id).all() if escola_id else []
    return jsonify([{"id": t.id, "nome": t.nome} for t in turmas])

@turmas_bp.route('/api/turmas', methods=['GET'])
def listar_turmas():
    if 'user_id' not in session:
        return jsonify({'turmas': [], 'total': 0, 'pages': 1, 'page': 1})
    user_id = session['user_id']
    escola_id = request.args.get('escola_id')
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 10))
    query = Turma.query.filter_by(user_id=user_id)
    if escola_id:
        query = query.filter_by(escola_id=escola_id)
    total = query.count()
    turmas = query.order_by(Turma.id.desc()).paginate(page=page, per_page=per_page, error_out=False).items
    return jsonify({
        'turmas': [
            {'id': t.id, 'nome': t.nome, 'ano': t.ano, 'turno': t.turno, 'escola_id': t.escola_id}
            for t in turmas
        ],
        'total': total,
        'pages': ceil(total / per_page) if total else 1,
        'page': page
    })

@turmas_bp.route('/api/turmas', methods=['POST'])
def criar_turma_api():
    print('[LOG] Endpoint criar_turma_api chamado')
    if 'user_id' not in session:
        print('[LOG] Usuário não autenticado')
        return jsonify({'error': 'Não autenticado'}), 401
    
    data = request.get_json()
    print(f'[LOG] Dados recebidos: {data}')
    
    nome = data.get('nome', '').strip()
    ano = data.get('ano')
    escola_id = data.get('escola_id')
    turno = data.get('turno')
    user_id = session['user_id']
    
    print(f'[LOG] Dados processados: nome={nome}, ano={ano}, escola_id={escola_id}, turno={turno}')
    
    if not all([nome, ano, escola_id, turno]):
        print('[LOG] Campos obrigatórios faltando')
        print(f'[LOG] Validação: nome={bool(nome)}, ano={bool(ano)}, escola_id={bool(escola_id)}, turno={bool(turno)}')
        return jsonify({'error': 'Todos os campos são obrigatórios'}), 400
    
    if Turma.query.filter_by(nome=nome, escola_id=escola_id, user_id=user_id).first():
        print('[LOG] Turma já cadastrada nesta escola')
        return jsonify({'error': 'Turma já cadastrada nesta escola'}), 400
    
    nova_turma = Turma(nome=nome, ano=ano, escola_id=escola_id, turno=turno, user_id=user_id)
    
    try:
        db.session.add(nova_turma)
        db.session.commit()
        print(f'[LOG] Turma criada com sucesso: ID {nova_turma.id}')
        return jsonify({'success': True, 'message': 'Turma cadastrada com sucesso!', 'turma': {'id': nova_turma.id, 'nome': nova_turma.nome, 'ano': nova_turma.ano, 'turno': nova_turma.turno, 'escola_id': nova_turma.escola_id}})
    except Exception as e:
        print(f'[LOG] Erro ao salvar no banco: {e}')
        db.session.rollback()
        return jsonify({'error': 'Erro interno do servidor'}), 500

@turmas_bp.route('/api/turmas/<int:turma_id>', methods=['PUT'])
def editar_turma(turma_id):
    print(f'[LOG] Endpoint editar_turma chamado para ID: {turma_id}')
    if 'user_id' not in session:
        print('[LOG] Usuário não autenticado')
        return jsonify({'error': 'Não autenticado'}), 401
    
    data = request.get_json()
    print(f'[LOG] Dados recebidos: {data}')
    
    user_id = session['user_id']
    turma = Turma.query.filter_by(id=turma_id, user_id=user_id).first()
    
    if not turma:
        print(f'[LOG] Turma {turma_id} não encontrada para usuário {user_id}')
        return jsonify({'error': 'Turma não encontrada'}), 404
    
    print(f'[LOG] Turma encontrada: {turma.nome}')
    
    nome = data.get('nome', '').strip()
    ano = data.get('ano')
    escola_id = data.get('escola_id')
    turno = data.get('turno')
    
    print(f'[LOG] Dados processados: nome={nome}, ano={ano}, escola_id={escola_id}, turno={turno}')
    
    if not all([nome, ano, escola_id, turno]):
        print('[LOG] Campos obrigatórios faltando')
        print(f'[LOG] Validação: nome={bool(nome)}, ano={bool(ano)}, escola_id={bool(escola_id)}, turno={bool(turno)}')
        return jsonify({'error': 'Todos os campos são obrigatórios'}), 400
    
    if Turma.query.filter(Turma.nome == nome, Turma.escola_id == escola_id, Turma.user_id == user_id, Turma.id != turma_id).first():
        print('[LOG] Turma já existe com este nome nesta escola')
        return jsonify({'error': 'Já existe uma turma com este nome nesta escola'}), 400
    
    turma.nome = nome
    turma.ano = ano
    turma.escola_id = escola_id
    turma.turno = turno
    
    try:
        db.session.commit()
        print(f'[LOG] Turma {turma_id} atualizada com sucesso')
        return jsonify({'success': True, 'message': 'Turma atualizada com sucesso!'})
    except Exception as e:
        print(f'[LOG] Erro ao salvar no banco: {e}')
        db.session.rollback()
        return jsonify({'error': 'Erro interno do servidor'}), 500

@turmas_bp.route('/api/turmas/<int:turma_id>/dependencias', methods=['GET'])
def verificar_dependencias_turma(turma_id):
    """Endpoint para verificar quais dados estão vinculados à turma"""
    if 'user_id' not in session:
        return jsonify({'error': 'Não autenticado'}), 401
    
    user_id = session['user_id']
    turma = Turma.query.filter_by(id=turma_id, user_id=user_id).first()
    
    if not turma:
        return jsonify({'error': 'Turma não encontrada'}), 404
    
    try:
        from database import Aluno, Questao, ResultadoAluno
        
        # Verificar dependências (questões não dependem mais de turmas)
        alunos_count = Aluno.query.filter_by(turma_id=turma_id).count()
        
        # Buscar alguns exemplos para mostrar ao usuário
        alunos_exemplos = [a.nome for a in Aluno.query.filter_by(turma_id=turma_id).limit(3)]
        
        dependencias = {
            'pode_excluir': alunos_count == 0,
            'alunos': {
                'count': alunos_count,
                'exemplos': alunos_exemplos
            },
            'questoes': {
                'count': 0,
                'exemplos': [],
                'observacao': 'Questões agora são vinculadas à escola+ano, não à turma específica'
            }
        }
        
        return jsonify(dependencias)
        
    except Exception as e:
        print(f'[LOG] Erro ao verificar dependências: {e}')
        return jsonify({'error': f'Erro ao verificar dependências: {str(e)}'}), 500

@turmas_bp.route('/api/turmas/<int:turma_id>', methods=['DELETE'])
def excluir_turma_api(turma_id):
    print(f'[LOG] Tentando excluir turma ID: {turma_id}')
    
    if 'user_id' not in session:
        print('[LOG] Usuário não autenticado')
        return jsonify({'error': 'Não autenticado'}), 401
    
    user_id = session['user_id']
    
    # Buscar turma pelo ID e user_id para garantir que pertence ao usuário
    turma = Turma.query.filter_by(id=turma_id, user_id=user_id).first()
    
    if not turma:
        print(f'[LOG] Turma {turma_id} não encontrada para usuário {user_id}')
        return jsonify({'error': 'Turma não encontrada'}), 404
    
    try:
        # Verificar TODAS as dependências da turma
        from database import Aluno, Questao, ResultadoAluno
        
        # 1. Verificar alunos vinculados
        alunos_count = Aluno.query.filter_by(turma_id=turma_id).count()
        if alunos_count > 0:
            print(f'[LOG] Turma {turma_id} possui {alunos_count} alunos vinculados')
            return jsonify({'error': f'Não é possível excluir turma com {alunos_count} aluno(s) vinculado(s)'}), 400
        
        # 2. Questões agora estão vinculadas à escola+ano, não à turma
        # Verificação removida pois questões não dependem mais de turmas específicas
        
        # 3. Verificar resultados de alunos (se existir relação indireta)
        # Buscar alunos que já foram da turma e têm resultados
        alunos_antigos = db.session.query(ResultadoAluno.id).join(Aluno).filter(Aluno.turma_id == turma_id).count()
        if alunos_antigos > 0:
            print(f'[LOG] Turma {turma_id} possui {alunos_antigos} resultados de alunos vinculados')
            return jsonify({'error': f'Não é possível excluir turma com resultados de avaliações vinculados'}), 400
        
        print(f'[LOG] Verificações concluídas. Excluindo turma: {turma.nome}')
        db.session.delete(turma)
        db.session.commit()
        
        print(f'[LOG] Turma {turma_id} excluída com sucesso')
        return jsonify({'success': True, 'message': 'Turma excluída com sucesso!'})
        
    except Exception as e:
        print(f'[LOG] Erro ao excluir turma: {e}')
        db.session.rollback()
        
        # Analisar o tipo de erro para dar mensagem mais específica
        error_msg = str(e)
        if 'foreign key constraint fails' in error_msg.lower():
            if 'questao' in error_msg:
                return jsonify({'error': 'Não é possível excluir turma com questões vinculadas'}), 400
            elif 'aluno' in error_msg:
                return jsonify({'error': 'Não é possível excluir turma com alunos vinculados'}), 400
            elif 'resultado' in error_msg:
                return jsonify({'error': 'Não é possível excluir turma com resultados de avaliações vinculados'}), 400
            else:
                return jsonify({'error': 'Não é possível excluir turma - existem dados vinculados'}), 400
        else:
            return jsonify({'error': f'Erro interno: {str(e)}'}), 500