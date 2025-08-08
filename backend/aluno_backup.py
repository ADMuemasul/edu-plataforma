from flask import Blueprint, request, jsonify, render_template, session, redirect, url_for
from database import db, Aluno, Escola, Turma
from math import ceil

alunos_bp = Blueprint('alunos_bp', __name__)

@alunos_bp.route('/')
def view_alunos():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))

    user_id = session['user_id']
    alunos = Aluno.query.filter_by(user_id=user_id).all()
    escolas = Escola.query.filter_by(user_id=user_id).all()
    turmas = Turma.query.filter_by(user_id=user_id).all()
    return render_template('aluno.html', alunos=alunos, escolas=escolas, turmas=turmas)

@alunos_bp.route('/aluno', methods=['POST'])
def criar_aluno():
    print('[LOG] Endpoint criar_aluno chamado')
    if 'user_id' not in session:
        print('[LOG] Usuário não autenticado')
        return jsonify({'error': 'Não autenticado'}), 401
    data = request.get_json()
    print('[LOG] Dados recebidos:', data)
    nome = data.get('nome', '').strip()
    sexo = data.get('sexo')
    escola_id = data.get('escola_id')
    turma_id = data.get('turma_id')
    user_id = session['user_id']
    if not all([nome, sexo, escola_id, turma_id]):
        print('[LOG] Campos obrigatórios faltando')
        return jsonify({'error': 'Todos os campos obrigatórios!'}), 400
    novo_aluno = Aluno(nome=nome, sexo=sexo, escola_id=escola_id, turma_id=turma_id, user_id=user_id)
    db.session.add(novo_aluno)
    db.session.commit()
    print('[LOG] Aluno salvo no banco:', novo_aluno.id)
    return jsonify({'success': True, 'message': 'Aluno cadastrado com sucesso', 'aluno': {'id': novo_aluno.id, 'nome': novo_aluno.nome, 'sexo': novo_aluno.sexo, 'escola_id': novo_aluno.escola_id, 'turma_id': novo_aluno.turma_id}})

@alunos_bp.route('/aluno/<int:id>', methods=['DELETE'])
def excluir_aluno(id):
    if 'user_id' not in session:
        return jsonify({"error": "Não autenticado"}), 401

    user_id = session['user_id']
    aluno = Aluno.query.filter_by(id=id, user_id=user_id).first_or_404()
    db.session.delete(aluno)
    db.session.commit()
    return jsonify({"success": True, "message": "Aluno excluído."})

@alunos_bp.route('/api/alunos', methods=['GET'])
def listar_alunos():
    if 'user_id' not in session:
        return jsonify({'alunos': [], 'total': 0, 'pages': 1, 'page': 1})
    user_id = session['user_id']
    turma_id = request.args.get('turma_id')
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 10))
    query = Aluno.query.filter_by(user_id=user_id)
    if turma_id:
        query = query.filter_by(turma_id=turma_id)
    total = query.count()
    alunos = query.order_by(Aluno.id.desc()).paginate(page=page, per_page=per_page, error_out=False).items
    return jsonify({
        'alunos': [
            {'id': a.id, 'nome': a.nome, 'sexo': a.sexo, 'escola_id': a.escola_id, 'turma_id': a.turma_id}
            for a in alunos
        ],
        'total': total,
        'pages': ceil(total / per_page) if total else 1,
        'page': page
    })

@alunos_bp.route('/api/alunos', methods=['POST'])
def criar_aluno_api():
    if 'user_id' not in session:
        return jsonify({'error': 'Não autenticado'}), 401
    data = request.get_json()
    nome = data.get('nome', '').strip()
    sexo = data.get('sexo')
    escola_id = data.get('escola_id')
    turma_id = data.get('turma_id')
    user_id = session['user_id']
    if not all([nome, sexo, escola_id, turma_id]):
        return jsonify({'error': 'Todos os campos obrigatórios!'}), 400
    novo_aluno = Aluno(nome=nome, sexo=sexo, escola_id=escola_id, turma_id=turma_id, user_id=user_id)
    db.session.add(novo_aluno)
    db.session.commit()
    return jsonify({'success': True, 'message': 'Aluno cadastrado com sucesso', 'aluno': {'id': novo_aluno.id, 'nome': novo_aluno.nome, 'sexo': novo_aluno.sexo, 'escola_id': novo_aluno.escola_id, 'turma_id': novo_aluno.turma_id}})

@alunos_bp.route('/api/alunos/<int:aluno_id>', methods=['PUT'])
def editar_aluno(aluno_id):
    print(f'[LOG] Endpoint editar_aluno chamado para ID: {aluno_id}')
    if 'user_id' not in session:
        print('[LOG] Usuário não autenticado')
        return jsonify({'error': 'Não autenticado'}), 401
    
    data = request.get_json()
    print(f'[LOG] Dados recebidos: {data}')
    
    aluno = Aluno.query.get_or_404(aluno_id)
    print(f'[LOG] Aluno encontrado: {aluno.nome}')
    
    nome = data.get('nome', '').strip()
    sexo = data.get('sexo')
    escola_id = data.get('escola_id')
    turma_id = data.get('turma_id')
    user_id = session['user_id']
    
    print(f'[LOG] Dados processados: nome={nome}, sexo={sexo}, escola_id={escola_id}, turma_id={turma_id}')
    
    if not all([nome, sexo, escola_id, turma_id]):
        print('[LOG] Campos obrigatórios faltando')
        print(f'[LOG] Validação: nome={bool(nome)}, sexo={bool(sexo)}, escola_id={bool(escola_id)}, turma_id={bool(turma_id)}')
        return jsonify({'error': 'Todos os campos obrigatórios!'}), 400
    
    aluno.nome = nome
    aluno.sexo = sexo
    aluno.escola_id = escola_id
    aluno.turma_id = turma_id
    
    try:
        db.session.commit()
        print(f'[LOG] Aluno {aluno_id} atualizado com sucesso')
        return jsonify({'success': True, 'message': 'Aluno atualizado com sucesso!'})
    except Exception as e:
        print(f'[LOG] Erro ao salvar no banco: {e}')
        db.session.rollback()
        return jsonify({'error': 'Erro interno do servidor'}), 500

@alunos_bp.route('/api/alunos/<int:aluno_id>/dependencias', methods=['GET'])
def verificar_dependencias_aluno(aluno_id):
    """Endpoint para verificar quais dados estão vinculados ao aluno"""
    if 'user_id' not in session:
        return jsonify({'error': 'Não autenticado'}), 401
    
    user_id = session['user_id']
    aluno = Aluno.query.filter_by(id=aluno_id, user_id=user_id).first()
    
    if not aluno:
        return jsonify({'error': 'Aluno não encontrado'}), 404
    
    try:
        from database import ResultadoAluno, RespostaAluno
        
        dependencias = {
            'pode_excluir': True,
            'total_dependencias': 0,
            'detalhes': []
        }
        
        # 1. Verificar resultados de avaliações vinculados
        resultados = ResultadoAluno.query.filter_by(aluno_id=aluno_id).all()
        if resultados:
            resultados_info = []
            for resultado in resultados[:3]:  # Mostrar apenas os 3 primeiros como exemplo
                caderno_nome = getattr(resultado.caderno_ref, 'titulo', f'Caderno ID: {resultado.caderno_id}') if hasattr(resultado, 'caderno_ref') else f'Caderno ID: {resultado.caderno_id}'
                status = 'Concluído' if resultado.fez_prova else 'Pendente'
                resultados_info.append(f"{caderno_nome} - {status}")
            
            dependencias['pode_excluir'] = False
            dependencias['total_dependencias'] += len(resultados)
            dependencias['detalhes'].append({
                'tipo': 'resultados',
                'count': len(resultados),
                'exemplos': resultados_info,
                'mensagem': f"{len(resultados)} resultado(s) de avaliação vinculado(s)"
            })
        
        # 2. Verificar respostas individuais (se existir relação direta)
        respostas_count = 0
        if resultados:
            resultado_ids = [r.id for r in resultados]
            respostas_count = RespostaAluno.query.filter(RespostaAluno.resultado_id.in_(resultado_ids)).count()
            
            if respostas_count > 0:
                dependencias['total_dependencias'] += respostas_count
                dependencias['detalhes'].append({
                    'tipo': 'respostas',
                    'count': respostas_count,
                    'exemplos': [f"{respostas_count} resposta(s) individual(is)"],
                    'mensagem': f"{respostas_count} resposta(s) individual(is) em avaliações"
                })
        
        return jsonify(dependencias)
        
    except Exception as e:
        print(f'[LOG] Erro ao verificar dependências: {e}')
        return jsonify({'error': f'Erro ao verificar dependências: {str(e)}'}), 500

@alunos_bp.route('/api/alunos/<int:aluno_id>', methods=['DELETE'])
def excluir_aluno_api(aluno_id):
    print(f'[LOG] Tentando excluir aluno ID: {aluno_id}')
    
    if 'user_id' not in session:
        print('[LOG] Usuário não autenticado')
        return jsonify({'error': 'Não autenticado'}), 401
    
    user_id = session['user_id']
    
    # Buscar aluno pelo ID e user_id para garantir que pertence ao usuário
    aluno = Aluno.query.filter_by(id=aluno_id, user_id=user_id).first()
    
    if not aluno:
        print(f'[LOG] Aluno {aluno_id} não encontrado para usuário {user_id}')
        return jsonify({'error': 'Aluno não encontrado'}), 404
    
    try:
        # Verificar TODAS as dependências do aluno
        from database import ResultadoAluno, RespostaAluno
        
        # 1. Verificar resultados de avaliações vinculados
        resultados_count = ResultadoAluno.query.filter_by(aluno_id=aluno_id).count()
        if resultados_count > 0:
            print(f'[LOG] Aluno {aluno_id} possui {resultados_count} resultados de avaliações vinculados')
            return jsonify({'error': f'Não é possível excluir aluno com {resultados_count} resultado(s) de avaliação vinculado(s)'}), 400
        
        # 2. Verificar respostas individuais (verificação adicional)
        resultados = ResultadoAluno.query.filter_by(aluno_id=aluno_id).all()
        respostas_count = 0
        if resultados:
            resultado_ids = [r.id for r in resultados]
            respostas_count = RespostaAluno.query.filter(RespostaAluno.resultado_id.in_(resultado_ids)).count()
            
        if respostas_count > 0:
            print(f'[LOG] Aluno {aluno_id} possui {respostas_count} respostas individuais vinculadas')
            return jsonify({'error': f'Não é possível excluir aluno com {respostas_count} resposta(s) individual(is) vinculada(s)'}), 400
        
        print(f'[LOG] Verificações concluídas. Excluindo aluno: {aluno.nome}')
        db.session.delete(aluno)
        db.session.commit()
        
        print(f'[LOG] Aluno {aluno_id} excluído com sucesso')
        return jsonify({'success': True, 'message': 'Aluno excluído com sucesso!'})
        
    except Exception as e:
        print(f'[LOG] Erro ao excluir aluno: {e}')
        db.session.rollback()
        
        # Analisar o tipo de erro para dar mensagem mais específica
        error_msg = str(e)
        if 'foreign key constraint fails' in error_msg.lower():
            if 'resultado' in error_msg:
                return jsonify({'error': 'Não é possível excluir aluno com resultados de avaliações vinculados'}), 400
            elif 'resposta' in error_msg:
                return jsonify({'error': 'Não é possível excluir aluno com respostas de avaliações vinculadas'}), 400
            else:
                return jsonify({'error': 'Não é possível excluir aluno - existem dados vinculados'}), 400
        else:
            return jsonify({'error': f'Erro interno: {str(e)}'}), 500

# ==================== NOVOS ENDPOINTS - MATRÍCULA DE 5 DÍGITOS ====================

@alunos_bp.route('/api/alunos/buscar-por-matricula/<matricula>', methods=['GET'])
def buscar_aluno_por_matricula(matricula):
    """Busca um aluno pelo código de matrícula"""
    if 'user_id' not in session:
        return jsonify({'error': 'Usuário não autenticado'}), 401
    
    try:
        # Validar formato da matrícula (5 dígitos)
        if not matricula.isdigit() or len(matricula) != 5:
            return jsonify({'error': 'Matrícula deve conter exatamente 5 dígitos'}), 400
        
        # Buscar aluno
        aluno = Aluno.buscar_por_matricula_com_dados(matricula)
        
        if not aluno:
            return jsonify({'error': 'Aluno não encontrado com esta matrícula'}), 404
        
        # Verificar se o aluno pertence ao usuário logado
        if aluno.user_id != session['user_id']:
            return jsonify({'error': 'Acesso negado'}), 403
        
        # Incluir dados da turma e escola
        resultado = aluno.to_dict()
        resultado['turma_nome'] = aluno.turma.nome if aluno.turma else None
        resultado['escola_nome'] = aluno.escola.nome if aluno.escola else None
        resultado['ano'] = aluno.turma.ano if aluno.turma else None
        
        return jsonify({
            'success': True,
            'aluno': resultado
        })
        
    except Exception as e:
        print(f'[LOG] Erro ao buscar aluno por matrícula: {e}')
        return jsonify({'error': f'Erro interno: {str(e)}'}), 500

@alunos_bp.route('/api/alunos/matricula/<matricula>/dados-completos', methods=['GET'])
def obter_dados_completos_por_matricula(matricula):
    """Obtém todos os dados do aluno incluindo histórico por matrícula"""
    if 'user_id' not in session:
        return jsonify({'error': 'Usuário não autenticado'}), 401
    
    try:
        # Validar matrícula
        if not matricula.isdigit() or len(matricula) != 5:
            return jsonify({'error': 'Matrícula deve conter exatamente 5 dígitos'}), 400
        
        # Buscar aluno
        aluno = Aluno.buscar_por_matricula_com_dados(matricula)
        
        if not aluno:
            return jsonify({'error': 'Aluno não encontrado'}), 404
        
        # Verificar permissões
        if aluno.user_id != session['user_id']:
            return jsonify({'error': 'Acesso negado'}), 403
        
        # Buscar dados relacionados
        from database import ResultadoAluno, RespostaAluno
        
        # Resultados de avaliações
        resultados = ResultadoAluno.query.filter_by(aluno_id=aluno.id).all()
        
        # Contar respostas
        total_respostas = 0
        if resultados:
            resultado_ids = [r.id for r in resultados]
            total_respostas = RespostaAluno.query.filter(RespostaAluno.resultado_id.in_(resultado_ids)).count()
        
        # Montar resposta completa
        dados_completos = aluno.to_dict()
        dados_completos.update({
            'turma_nome': aluno.turma.nome if aluno.turma else None,
            'escola_nome': aluno.escola.nome if aluno.escola else None,
            'ano': aluno.turma.ano if aluno.turma else None,
            'total_avaliacoes': len(resultados),
            'total_respostas': total_respostas,
            'historico_avaliacoes': [
                {
                    'id': r.id,
                    'pontuacao': r.pontuacao,
                    'total_questoes': r.total_questoes,
                    'criado_em': r.criado_em.isoformat() if r.criado_em else None
                } for r in resultados
            ]
        })
        
        return jsonify({
            'success': True,
            'aluno': dados_completos
        })
        
    except Exception as e:
        print(f'[LOG] Erro ao obter dados completos por matrícula: {e}')
        return jsonify({'error': f'Erro interno: {str(e)}'}), 500

@alunos_bp.route('/api/alunos/verificar-auto-increment', methods=['GET'])
def verificar_configuracao_matricula():
    """Verifica se a configuração de matrícula de 5 dígitos está ativa"""
    if 'user_id' not in session:
        return jsonify({'error': 'Usuário não autenticado'}), 401
    
    try:
        # Verificar AUTO_INCREMENT atual
        result = db.session.execute("SHOW TABLE STATUS LIKE 'aluno'").fetchone()
        auto_increment = result[10] if result else None  # Coluna Auto_increment
        
        # Verificar último aluno criado
        ultimo_aluno = Aluno.query.order_by(Aluno.id.desc()).first()
        ultimo_id = ultimo_aluno.id if ultimo_aluno else None
        
        # Verificar se há IDs com menos de 5 dígitos
        alunos_ids_baixos = Aluno.query.filter(Aluno.id < 10000).count()
        
        return jsonify({
            'success': True,
            'configuracao': {
                'auto_increment_atual': auto_increment,
                'ultimo_id_usado': ultimo_id,
                'ultimo_matricula': f"{ultimo_id:05d}" if ultimo_id else None,
                'proxima_matricula': f"{auto_increment:05d}" if auto_increment else None,
                'ids_com_menos_5_digitos': alunos_ids_baixos,
                'configuracao_ok': auto_increment and auto_increment >= 10000 and alunos_ids_baixos == 0
            }
        })
        
    except Exception as e:
        print(f'[LOG] Erro ao verificar configuração: {e}')
        return jsonify({'error': f'Erro interno: {str(e)}'}), 500

@alunos_bp.route('/api/alunos/garantir-id-5-digitos', methods=['POST'])
def garantir_auto_increment_5_digitos():
    """Garante que o próximo aluno criado terá ID de 5 dígitos"""
    if 'user_id' not in session:
        return jsonify({'error': 'Usuário não autenticado'}), 401
    
    try:
        # Verificar se usuário é admin
        from database import User
        user = User.query.get(session['user_id'])
        if not user or user.tipo_usuario != 'admin':
            return jsonify({'error': 'Apenas administradores podem executar esta ação'}), 403
        
        # Verificar último ID
        ultimo_aluno = Aluno.query.order_by(Aluno.id.desc()).first()
        ultimo_id = ultimo_aluno.id if ultimo_aluno else 9999
        
        # Configurar próximo ID para ser pelo menos 10000
        proximo_id = max(ultimo_id + 1, 10000)
        
        # Ajustar AUTO_INCREMENT
        db.session.execute(f"ALTER TABLE aluno AUTO_INCREMENT = {proximo_id}")
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': f'AUTO_INCREMENT configurado para {proximo_id}',
            'proximo_id': proximo_id,
            'proxima_matricula': f"{proximo_id:05d}"
        })
        
    except Exception as e:
        print(f'[LOG] Erro ao configurar AUTO_INCREMENT: {e}')
        db.session.rollback()
        return jsonify({'error': f'Erro interno: {str(e)}'}), 500