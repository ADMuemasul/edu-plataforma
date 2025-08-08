from flask import Blueprint, request, jsonify, render_template, session, redirect, url_for
from database import db, Escola, Habilidade
from math import ceil

escolas_bp = Blueprint('escolas_bp', __name__)

@escolas_bp.route('/')
def view_escolas():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    escolas = Escola.query.filter_by(user_id=session['user_id']).all()
    return render_template('escola.html', escolas=escolas)

@escolas_bp.route('/escola', methods=['POST'])
def criar_escola():
    print('[LOG] Endpoint criar_escola chamado')
    if 'user_id' not in session:
        print('[LOG] Usuário não autenticado')
        return jsonify({'error': 'Não autenticado'}), 401
    data = request.get_json()
    print('[LOG] Dados recebidos:', data)
    nome = data.get('nome', '').strip()
    rede = data.get('rede', '').strip()
    zona = data.get('zona', '').strip()
    user_id = session['user_id']
    if not all([nome, rede, zona]):
        print('[LOG] Campos obrigatórios faltando')
        return jsonify({'error': 'Todos os campos são obrigatórios!'}), 400

    # Validação de duplicidade para o mesmo usuário
    if Escola.query.filter_by(user_id=user_id, nome=nome).first():
        return jsonify({"error": "Escola já cadastrada"}), 400

    nova_escola = Escola(nome=nome, rede=rede, zona=zona, user_id=user_id)
    db.session.add(nova_escola)
    db.session.commit()
    print('[LOG] Escola salva no banco:', nova_escola.id)
    return jsonify({
        "success": True,
        "message": "Escola cadastrada com sucesso",
        "escola": {
            "id": nova_escola.id,
            "nome": nova_escola.nome,
            "rede": nova_escola.rede,
            "zona": nova_escola.zona
        }
    })

@escolas_bp.route('/lista.json')
def lista_escolas_json():
    user_id = session.get('user_id')
    escolas = Escola.query.filter_by(user_id=user_id).all()
    return jsonify([{"id": e.id, "nome": e.nome} for e in escolas])

@escolas_bp.route('/api/escolas', methods=['GET', 'POST'])
def escolas_api():
    if request.method == 'GET':
        if 'user_id' not in session:
            return jsonify({'escolas': [], 'total': 0, 'pages': 1, 'page': 1})
        user_id = session['user_id']
        page = int(request.args.get('page', 1))
        per_page = int(request.args.get('per_page', 10))
        query = Escola.query.filter_by(user_id=user_id)
        total = query.count()
        escolas = query.order_by(Escola.id.desc()).paginate(page=page, per_page=per_page, error_out=False).items
        return jsonify({
            'escolas': [
                {'id': e.id, 'nome': e.nome, 'rede': e.rede, 'zona': e.zona}
                for e in escolas
            ],
            'total': total,
            'pages': ceil(total / per_page) if total else 1,
            'page': page
        })
    elif request.method == 'POST':
        print('[LOG] Endpoint criar_escola chamado')
        if 'user_id' not in session:
            print('[LOG] Usuário não autenticado')
            return jsonify({'error': 'Não autenticado'}), 401
        data = request.get_json()
        print('[LOG] Dados recebidos:', data)
        nome = data.get('nome', '').strip()
        rede = data.get('rede', '').strip()
        zona = data.get('zona', '').strip()
        user_id = session['user_id']
        if not all([nome, rede, zona]):
            print('[LOG] Campos obrigatórios faltando')
            return jsonify({'error': 'Todos os campos são obrigatórios!'}), 400
        nova_escola = Escola(nome=nome, rede=rede, zona=zona, user_id=user_id)
        db.session.add(nova_escola)
        db.session.commit()
        print('[LOG] Escola salva no banco:', nova_escola.id)
        return jsonify({'success': True, 'message': 'Escola cadastrada com sucesso!', 'escola': {'id': nova_escola.id, 'nome': nova_escola.nome, 'rede': nova_escola.rede, 'zona': nova_escola.zona}})

@escolas_bp.route('/api/escolas/<int:escola_id>', methods=['PUT'])
def editar_escola(escola_id):
    if 'user_id' not in session:
        return jsonify({'error': 'Não autenticado'}), 401
    data = request.get_json()
    escola = Escola.query.get_or_404(escola_id)
    nome = data.get('nome', '').strip()
    rede = data.get('rede', '').strip()
    zona = data.get('zona', '').strip()
    user_id = session['user_id']
    if not all([nome, rede, zona]):
        return jsonify({'error': 'Todos os campos são obrigatórios!'}), 400
    # Validação de duplicidade para o mesmo usuário (exceto para o próprio registro)
    if Escola.query.filter(Escola.nome == nome, Escola.user_id == user_id, Escola.id != escola_id).first():
        return jsonify({'error': 'Já existe uma escola com este nome.'}), 400
    escola.nome = nome
    escola.rede = rede
    escola.zona = zona
    db.session.commit()
    return jsonify({'success': True, 'message': 'Escola atualizada com sucesso!'})

# Novo endpoint para verificar dependências da escola antes da exclusão
@escolas_bp.route('/api/escolas/<int:escola_id>/dependencias', methods=['GET'])
def verificar_dependencias_escola(escola_id):
    print(f'[LOG] Verificando dependências da escola ID: {escola_id}')
    
    if 'user_id' not in session:
        return jsonify({'error': 'Não autenticado'}), 401
    
    user_id = session['user_id']
    
    # Buscar escola pelo ID e user_id para garantir que pertence ao usuário
    escola = Escola.query.filter_by(id=escola_id, user_id=user_id).first()
    
    if not escola:
        print(f'[LOG] Escola {escola_id} não encontrada para usuário {user_id}')
        return jsonify({'error': 'Escola não encontrada'}), 404
    
    try:
        from database import Turma, Aluno, Questao, ResultadoAluno
        
        dependencias = {
            'pode_excluir': True,
            'total_dependencias': 0,
            'detalhes': []
        }
        
        # 1. Verificar turmas vinculadas
        turmas = Turma.query.filter_by(escola_id=escola_id).all()
        if turmas:
            turmas_info = []
            for turma in turmas[:3]:  # Mostrar apenas as 3 primeiras como exemplo
                turmas_info.append(f"{turma.nome} ({turma.ano}º ano - {turma.turno})")
            
            dependencias['pode_excluir'] = False
            dependencias['total_dependencias'] += len(turmas)
            dependencias['detalhes'].append({
                'tipo': 'turmas',
                'count': len(turmas),
                'exemplos': turmas_info,
                'mensagem': f"{len(turmas)} turma(s) vinculada(s)"
            })
        
        # 2. Verificar alunos vinculados diretamente à escola
        alunos = Aluno.query.filter_by(escola_id=escola_id).all()
        if alunos:
            alunos_info = []
            for aluno in alunos[:3]:  # Mostrar apenas os 3 primeiros como exemplo
                alunos_info.append(f"{aluno.nome} - {aluno.sexo}")
            
            dependencias['pode_excluir'] = False
            dependencias['total_dependencias'] += len(alunos)
            dependencias['detalhes'].append({
                'tipo': 'alunos',
                'count': len(alunos),
                'exemplos': alunos_info,
                'mensagem': f"{len(alunos)} aluno(s) vinculado(s)"
            })
        
        # 3. Verificar questões vinculadas diretamente à escola
        questoes = Questao.query.filter_by(escola_id=escola_id).all()
            
        if questoes:
            questoes_info = []
            for questao in questoes[:3]:  # Mostrar apenas as 3 primeiras como exemplo
                questoes_info.append(f"Questão #{questao.id} - {questao.componente} ({questao.ano}º ano)")
            
            dependencias['pode_excluir'] = False
            dependencias['total_dependencias'] += len(questoes)
            dependencias['detalhes'].append({
                'tipo': 'questoes',
                'count': len(questoes),
                'exemplos': questoes_info,
                'mensagem': f"{len(questoes)} questão(ões) vinculada(s) diretamente à escola"
            })
        
        # 4. Verificar resultados de alunos vinculados
        resultado_count = 0
        if alunos:
            aluno_ids = [aluno.id for aluno in alunos]
            resultado_count = ResultadoAluno.query.filter(ResultadoAluno.aluno_id.in_(aluno_ids)).count()
            
        if resultado_count > 0:
            dependencias['pode_excluir'] = False
            dependencias['total_dependencias'] += resultado_count
            dependencias['detalhes'].append({
                'tipo': 'resultados',
                'count': resultado_count,
                'exemplos': ['Resultados de avaliações dos alunos'],
                'mensagem': f"{resultado_count} resultado(s) de avaliações vinculado(s)"
            })
        
        print(f'[LOG] Dependências da escola {escola_id}: {dependencias}')
        
        return jsonify({
            'success': True,
            'escola': {
                'id': escola.id,
                'nome': escola.nome
            },
            'dependencias': dependencias
        })
        
    except Exception as e:
        print(f'[LOG] Erro ao verificar dependências da escola: {e}')
        return jsonify({'error': f'Erro interno: {str(e)}'}), 500

@escolas_bp.route('/api/escolas/<int:escola_id>', methods=['DELETE'])
def excluir_escola(escola_id):
    print(f'[LOG] Tentando excluir escola ID: {escola_id}')
    
    if 'user_id' not in session:
        print('[LOG] Usuário não autenticado')
        return jsonify({'error': 'Não autenticado'}), 401
    
    user_id = session['user_id']
    
    # Buscar escola pelo ID e user_id para garantir que pertence ao usuário
    escola = Escola.query.filter_by(id=escola_id, user_id=user_id).first()
    
    if not escola:
        print(f'[LOG] Escola {escola_id} não encontrada para usuário {user_id}')
        return jsonify({'error': 'Escola não encontrada'}), 404
    
    try:
        # Verificar TODAS as dependências da escola
        from database import Turma, Aluno, Questao, ResultadoAluno
        
        # 1. Verificar turmas vinculadas
        turmas_count = Turma.query.filter_by(escola_id=escola_id).count()
        if turmas_count > 0:
            print(f'[LOG] Escola {escola_id} possui {turmas_count} turmas vinculadas')
            return jsonify({'error': f'Não é possível excluir escola com {turmas_count} turma(s) vinculada(s)'}), 400
        
        # 2. Verificar alunos vinculados diretamente à escola
        alunos_count = Aluno.query.filter_by(escola_id=escola_id).count()
        if alunos_count > 0:
            print(f'[LOG] Escola {escola_id} possui {alunos_count} alunos vinculados')
            return jsonify({'error': f'Não é possível excluir escola com {alunos_count} aluno(s) vinculado(s)'}), 400
        
        # 3. Verificar questões vinculadas diretamente à escola
        questoes_count = Questao.query.filter_by(escola_id=escola_id).count()
            
        if questoes_count > 0:
            print(f'[LOG] Escola {escola_id} possui {questoes_count} questões vinculadas diretamente')
            return jsonify({'error': f'Não é possível excluir escola com {questoes_count} questão(ões) vinculada(s)'}), 400
        
        # 4. Verificar resultados de alunos vinculados
        alunos = Aluno.query.filter_by(escola_id=escola_id).all()
        aluno_ids = [aluno.id for aluno in alunos]
        resultado_count = 0
        if aluno_ids:
            resultado_count = ResultadoAluno.query.filter(ResultadoAluno.aluno_id.in_(aluno_ids)).count()
            
        if resultado_count > 0:
            print(f'[LOG] Escola {escola_id} possui {resultado_count} resultados de avaliações vinculados')
            return jsonify({'error': f'Não é possível excluir escola com {resultado_count} resultado(s) de avaliações vinculado(s)'}), 400
        
        print(f'[LOG] Verificações concluídas. Excluindo escola: {escola.nome}')
        db.session.delete(escola)
        db.session.commit()
        
        print(f'[LOG] Escola {escola_id} excluída com sucesso')
        return jsonify({'success': True, 'message': 'Escola excluída com sucesso!'})
        
    except Exception as e:
        print(f'[LOG] Erro ao excluir escola: {e}')
        db.session.rollback()
        
        # Analisar o tipo de erro para dar mensagem mais específica
        error_msg = str(e)
        if 'foreign key constraint fails' in error_msg.lower():
            if 'turma' in error_msg:
                return jsonify({'error': 'Não é possível excluir escola com turmas vinculadas'}), 400
            elif 'aluno' in error_msg:
                return jsonify({'error': 'Não é possível excluir escola com alunos vinculados'}), 400
            elif 'questao' in error_msg:
                return jsonify({'error': 'Não é possível excluir escola com questões vinculadas'}), 400
            elif 'resultado' in error_msg:
                return jsonify({'error': 'Não é possível excluir escola com resultados de avaliações vinculados'}), 400
            else:
                return jsonify({'error': 'Não é possível excluir escola - existem dados vinculados'}), 400
        else:
            return jsonify({'error': f'Erro interno: {str(e)}'}), 500