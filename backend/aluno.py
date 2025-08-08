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
        return jsonify({'error': 'Usuário não autenticado'}), 401

    user_id = session['user_id']
    
    try:
        # Extrair dados do request
        data = request.json
        if not data:
            return jsonify({'error': 'Dados não fornecidos'}), 400
        
        print(f'[LOG] Dados recebidos: {data}')
        
        nome = data.get('nome')
        escola_id = data.get('escola_id')  # Backend espera escola_id
        turma_id = data.get('turma_id')    # Backend espera turma_id
        
        # Log detalhado dos campos recebidos
        print(f'[LOG] Nome: {nome}')
        print(f'[LOG] Escola ID: {escola_id}')  
        print(f'[LOG] Turma ID: {turma_id}')
        
        if not nome:
            return jsonify({'error': 'Nome é obrigatório'}), 400
        if not escola_id:
            return jsonify({'error': 'Escola é obrigatória'}), 400
        if not turma_id:
            return jsonify({'error': 'Turma é obrigatória'}), 400

        # Verificar se a escola pertence ao usuário
        escola = Escola.query.filter_by(id=escola_id, user_id=user_id).first()
        if not escola:
            return jsonify({'error': 'Escola não encontrada ou sem permissão'}), 404

        # Verificar se a turma pertence ao usuário e à escola
        turma = Turma.query.filter_by(id=turma_id, user_id=user_id, escola_id=escola_id).first()
        if not turma:
            return jsonify({'error': 'Turma não encontrada ou sem permissão'}), 404

        # Criar novo aluno
        aluno = Aluno(
            nome=nome,
            escola_id=escola_id,
            turma_id=turma_id,
            user_id=user_id
        )

        db.session.add(aluno)
        db.session.commit()
        
        # Converter para dicionário com informações da escola e turma
        aluno_dict = {
            'id': aluno.id,
            'nome': aluno.nome,
            'escola_id': aluno.escola_id,
            'turma_id': aluno.turma_id,
            'escola_nome': escola.nome,
            'turma_nome': turma.nome,
            'user_id': aluno.user_id
        }
        
        print(f'[LOG] Aluno criado com sucesso: {aluno_dict}')
        return jsonify({
            'success': True,
            'aluno': aluno_dict
        })

    except Exception as e:
        print(f'[LOG] Erro ao criar aluno: {str(e)}')
        db.session.rollback()
        return jsonify({'error': f'Erro interno: {str(e)}'}), 500

@alunos_bp.route('/api/alunos', methods=['POST'])
def criar_aluno_api():
    """Endpoint API para criar aluno via JSON (flexível para escola/turma opcionais)"""
    print('[LOG] Endpoint criar_aluno_api chamado')
    
    if 'user_id' not in session:
        return jsonify({'error': 'Não autenticado'}), 401
    
    user_id = session['user_id']
    
    data = request.get_json()
    if not data:
        return jsonify({'error': 'Dados JSON necessários'}), 400
    
    nome = data.get('nome', '').strip()
    sexo = data.get('sexo')
    escola_id = data.get('escola_id')
    turma_id = data.get('turma_id')
    
    print(f'[LOG] API - Dados recebidos: nome={nome}, sexo={sexo}, escola_id={escola_id}, turma_id={turma_id}')
    
    # Validação básica
    if not nome or not sexo:
        return jsonify({'error': 'Nome e sexo são obrigatórios'}), 400
    
    try:
        # Verificar escola se fornecida
        if escola_id:
            escola = Escola.query.filter_by(id=escola_id, user_id=user_id).first()
            if not escola:
                print(f'[LOG] Escola {escola_id} não encontrada para usuário {user_id}')
                return jsonify({'error': 'Escola não encontrada'}), 404
        
        # Verificar turma se fornecida
        if turma_id:
            turma = Turma.query.filter_by(id=turma_id, user_id=user_id).first()
            if not turma:
                print(f'[LOG] Turma {turma_id} não encontrada para usuário {user_id}')
                return jsonify({'error': 'Turma não encontrada'}), 404
        
        # Criar aluno (escola_id e turma_id são opcionais)
        novo_aluno = Aluno(
            nome=nome, 
            sexo=sexo, 
            escola_id=escola_id, 
            turma_id=turma_id, 
            user_id=user_id
        )
        
        db.session.add(novo_aluno)
        db.session.commit()
        
        print(f'[LOG] Aluno criado via API: ID={novo_aluno.id}, Nome={novo_aluno.nome}')
        
        return jsonify({
            'success': True, 
            'message': 'Aluno cadastrado com sucesso', 
            'aluno': {
                'id': novo_aluno.id, 
                'nome': novo_aluno.nome, 
                'sexo': novo_aluno.sexo, 
                'escola_id': novo_aluno.escola_id, 
                'turma_id': novo_aluno.turma_id
            }
        }), 201
        
    except Exception as e:
        print(f'[LOG] Erro ao criar aluno via API: {str(e)}')
        db.session.rollback()
        return jsonify({'error': f'Erro ao cadastrar aluno: {str(e)}'}), 500

@alunos_bp.route('/aluno/<int:aluno_id>', methods=['PUT'])
def editar_aluno(aluno_id):
    print(f'[LOG] Endpoint editar_aluno chamado para ID: {aluno_id}')
    if 'user_id' not in session:
        return jsonify({'error': 'Usuário não autenticado'}), 401

    user_id = session['user_id']
    
    try:
        # Extrair dados do request
        data = request.json
        if not data:
            return jsonify({'error': 'Dados não fornecidos'}), 400
        
        print(f'[LOG] Dados recebidos para edição: {data}')
        
        # Buscar o aluno
        aluno = Aluno.query.filter_by(id=aluno_id, user_id=user_id).first()
        if not aluno:
            return jsonify({'error': 'Aluno não encontrado'}), 404

        # Atualizar campos se fornecidos
        nome = data.get('nome')
        escola_id = data.get('escola_id')  # Backend espera escola_id
        turma_id = data.get('turma_id')    # Backend espera turma_id
        
        print(f'[LOG] Atualizando - Nome: {nome}, Escola ID: {escola_id}, Turma ID: {turma_id}')
        
        if nome:
            aluno.nome = nome
        if escola_id:
            # Verificar se a escola pertence ao usuário
            escola = Escola.query.filter_by(id=escola_id, user_id=user_id).first()
            if not escola:
                return jsonify({'error': 'Escola não encontrada ou sem permissão'}), 404
            aluno.escola_id = escola_id
        if turma_id:
            # Verificar se a turma pertence ao usuário
            turma = Turma.query.filter_by(id=turma_id, user_id=user_id).first()
            if not turma:
                return jsonify({'error': 'Turma não encontrada ou sem permissão'}), 404
            aluno.turma_id = turma_id

        db.session.commit()
        
        # Buscar informações atualizadas das relações
        escola_atual = Escola.query.get(aluno.escola_id)
        turma_atual = Turma.query.get(aluno.turma_id)
        
        aluno_dict = {
            'id': aluno.id,
            'nome': aluno.nome,
            'escola_id': aluno.escola_id,
            'turma_id': aluno.turma_id,
            'escola_nome': escola_atual.nome if escola_atual else '',
            'turma_nome': turma_atual.nome if turma_atual else '',
            'user_id': aluno.user_id
        }
        
        print(f'[LOG] Aluno atualizado com sucesso: {aluno_dict}')
        return jsonify({
            'success': True,
            'aluno': aluno_dict
        })

    except Exception as e:
        print(f'[LOG] Erro ao editar aluno: {str(e)}')
        db.session.rollback()
        return jsonify({'error': f'Erro interno: {str(e)}'}), 500

@alunos_bp.route('/api/alunos', methods=['GET'])
def listar_alunos():
    if 'user_id' not in session:
        return jsonify({'error': 'Usuário não autenticado'}), 401

    user_id = session['user_id']
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 100, type=int)  # Aumentado para 100
    search = request.args.get('search', '', type=str)

    try:
        # Query base
        query = Aluno.query.filter_by(user_id=user_id)
        
        # Aplicar filtro de busca se fornecido
        if search:
            query = query.filter(Aluno.nome.contains(search))
        
        # Paginação
        pagination = query.paginate(
            page=page, 
            per_page=per_page, 
            error_out=False
        )
        
        alunos = []
        for aluno in pagination.items:
            escola = Escola.query.get(aluno.escola_id)
            turma = Turma.query.get(aluno.turma_id)
            alunos.append({
                'id': aluno.id,
                'nome': aluno.nome,
                'escola_id': aluno.escola_id,
                'turma_id': aluno.turma_id,
                'escola_nome': escola.nome if escola else '',
                'turma_nome': turma.nome if turma else '',
                'user_id': aluno.user_id
            })
        
        return jsonify({
            'alunos': alunos,
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page,
            'per_page': per_page,
            'has_next': pagination.has_next,
            'has_prev': pagination.has_prev
        })

    except Exception as e:
        print(f'[LOG] Erro ao listar alunos: {e}')
        return jsonify({'error': f'Erro interno: {str(e)}'}), 500

@alunos_bp.route('/api/alunos/estatisticas', methods=['GET'])
def estatisticas_alunos():
    """Endpoint para estatísticas totais de alunos, escolas e turmas"""
    if 'user_id' not in session:
        return jsonify({'error': 'Usuário não autenticado'}), 401

    user_id = session['user_id']
    
    try:
        # Contar totais reais do banco
        total_alunos = Aluno.query.filter_by(user_id=user_id).count()
        total_escolas = Escola.query.filter_by(user_id=user_id).count()
        total_turmas = Turma.query.filter_by(user_id=user_id).count()
        
        return jsonify({
            'success': True,
            'estatisticas': {
                'total_alunos': total_alunos,
                'total_escolas': total_escolas,
                'total_turmas': total_turmas
            }
        })
        
    except Exception as e:
        print(f'[LOG] Erro ao obter estatísticas: {e}')
        return jsonify({'error': f'Erro interno: {str(e)}'}), 500

@alunos_bp.route('/api/alunos/<int:aluno_id>/dependencias', methods=['GET'])
def verificar_dependencias_aluno(aluno_id):
    """Verifica se o aluno tem dependências que impedem exclusão"""
    if 'user_id' not in session:
        return jsonify({'error': 'Usuário não autenticado'}), 401

    user_id = session['user_id']
    
    try:
        # Verificar se o aluno pertence ao usuário
        aluno = Aluno.query.filter_by(id=aluno_id, user_id=user_id).first()
        if not aluno:
            return jsonify({'error': 'Aluno não encontrado'}), 404

        from database import ResultadoAluno, RespostaAluno
        
        # Verificar dependências
        dependencias = []
        
        # Resultados de avaliações
        resultados_count = ResultadoAluno.query.filter_by(aluno_id=aluno_id).count()
        if resultados_count > 0:
            dependencias.append({
                'tipo': 'resultados',
                'descricao': f'{resultados_count} resultado(s) de avaliação',
                'count': resultados_count
            })
        
        # Respostas de aluno (através do relacionamento com resultado_aluno)
        respostas_count = RespostaAluno.query.join(ResultadoAluno).filter(ResultadoAluno.aluno_id == aluno_id).count()
        if respostas_count > 0:
            dependencias.append({
                'tipo': 'respostas',
                'descricao': f'{respostas_count} resposta(s) registrada(s)',
                'count': respostas_count
            })
        
        pode_excluir = len(dependencias) == 0
        
        return jsonify({
            'pode_excluir': pode_excluir,
            'dependencias': dependencias,
            'total_dependencias': len(dependencias)
        })

    except Exception as e:
        print(f'[LOG] Erro ao verificar dependências do aluno: {e}')
        return jsonify({'error': f'Erro interno: {str(e)}'}), 500

@alunos_bp.route('/api/alunos/<int:aluno_id>', methods=['DELETE'])
def excluir_aluno(aluno_id):
    print(f'[LOG] Endpoint excluir_aluno chamado para ID: {aluno_id}')
    if 'user_id' not in session:
        return jsonify({'error': 'Usuário não autenticado'}), 401

    user_id = session['user_id']
    
    try:
        # Buscar o aluno
        aluno = Aluno.query.filter_by(id=aluno_id, user_id=user_id).first()
        if not aluno:
            return jsonify({'error': 'Aluno não encontrado'}), 404

        # Verificar dependências antes de tentar excluir
        from database import ResultadoAluno, RespostaAluno
        
        # Verificar se há resultados de avaliações vinculados
        resultados_count = ResultadoAluno.query.filter_by(aluno_id=aluno_id).count()
        if resultados_count > 0:
            return jsonify({'error': f'Não é possível excluir aluno com {resultados_count} resultado(s) de avaliação vinculado(s)'}), 400
        
        # Verificar se há respostas vinculadas (através do relacionamento com resultado_aluno)
        respostas_count = RespostaAluno.query.join(ResultadoAluno).filter(ResultadoAluno.aluno_id == aluno_id).count()
        if respostas_count > 0:
            return jsonify({'error': f'Não é possível excluir aluno com {respostas_count} resposta(s) registrada(s)'}), 400

        # Salvar nome para log
        nome_aluno = aluno.nome
        
        # Excluir aluno
        db.session.delete(aluno)
        db.session.commit()
        
        print(f'[LOG] Aluno "{nome_aluno}" (ID: {aluno_id}) excluído com sucesso')
        return jsonify({'success': True, 'message': f'Aluno "{nome_aluno}" excluído com sucesso'})

    except Exception as e:
        print(f'[LOG] Erro ao excluir aluno: {str(e)}')
        db.session.rollback()
        
        # Verificar tipo de erro para dar resposta mais específica
        error_msg = str(e).lower()
        if 'foreign key constraint' in error_msg or 'constraint fails' in error_msg:
            if 'resultado' in error_msg:
                return jsonify({'error': 'Não é possível excluir aluno com resultados de avaliações vinculadas'}), 400
            elif 'resposta' in error_msg:
                return jsonify({'error': 'Não é possível excluir aluno com respostas de avaliações vinculadas'}), 400
            else:
                return jsonify({'error': 'Não é possível excluir aluno - existem dados vinculados'}), 400
        else:
            return jsonify({'error': f'Erro interno: {str(e)}'}), 500

# ==================== NOVOS ENDPOINTS - MATRÍCULA DE 5 DÍGITOS ====================

@alunos_bp.route('/api/alunos/buscar-por-matricula/<matricula>', methods=['GET'])
def buscar_aluno_por_matricula(matricula):
    """Busca aluno pela matrícula (ID formatado com 5 dígitos)"""
    if 'user_id' not in session:
        return jsonify({'error': 'Usuário não autenticado'}), 401

    user_id = session['user_id']
    
    try:
        # Converter matrícula de 5 dígitos para ID numérico
        try:
            aluno_id = int(matricula)
        except ValueError:
            return jsonify({'error': 'Matrícula inválida'}), 400
        
        # Buscar aluno pelo ID
        aluno = Aluno.query.filter_by(id=aluno_id, user_id=user_id).first()
        if not aluno:
            return jsonify({'error': 'Aluno não encontrado'}), 404

        # Buscar informações das relações
        escola = Escola.query.get(aluno.escola_id)
        turma = Turma.query.get(aluno.turma_id)
        
        resultado = {
            'id': aluno.id,
            'matricula': f"{aluno.id:05d}",  # Formatar ID como matrícula de 5 dígitos
            'nome': aluno.nome,
            'escola_id': aluno.escola_id,
            'turma_id': aluno.turma_id,
            'escola_nome': escola.nome if escola else '',
            'turma_nome': turma.nome if turma else '',
            'user_id': aluno.user_id
        }
        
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

    user_id = session['user_id']
    
    try:
        # Converter matrícula para ID
        try:
            aluno_id = int(matricula)
        except ValueError:
            return jsonify({'error': 'Matrícula inválida'}), 400
        
        # Buscar aluno
        aluno = Aluno.query.filter_by(id=aluno_id, user_id=user_id).first()
        if not aluno:
            return jsonify({'error': 'Aluno não encontrado'}), 404

        # Buscar informações das relações
        escola = Escola.query.get(aluno.escola_id)
        turma = Turma.query.get(aluno.turma_id)
        
        # Buscar histórico de resultados
        from database import ResultadoAluno, RespostaAluno
        resultados = ResultadoAluno.query.filter_by(aluno_id=aluno_id).all()
        respostas = RespostaAluno.query.join(ResultadoAluno).filter(ResultadoAluno.aluno_id == aluno_id).all()
        
        resultado_completo = {
            'id': aluno.id,
            'matricula': f"{aluno.id:05d}",
            'nome': aluno.nome,
            'escola': {
                'id': escola.id if escola else None,
                'nome': escola.nome if escola else None
            },
            'turma': {
                'id': turma.id if turma else None,
                'nome': turma.nome if turma else None
            },
            'historico': {
                'resultados_count': len(resultados),
                'respostas_count': len(respostas),
                'resultados': [
                    {
                        'id': r.id,
                        'pontuacao': r.pontuacao,
                        'data_criacao': r.data_criacao.isoformat() if r.data_criacao else None
                    } for r in resultados
                ],
                'respostas': [
                    {
                        'id': r.id,
                        'questao_id': r.questao_id,
                        'resposta': r.resposta,
                        'data_criacao': r.data_criacao.isoformat() if r.data_criacao else None
                    } for r in respostas
                ]
            }
        }
        
        return jsonify({
            'success': True,
            'aluno': resultado_completo
        })
        
    except Exception as e:
        print(f'[LOG] Erro ao obter dados completos do aluno: {e}')
        return jsonify({'error': f'Erro interno: {str(e)}'}), 500

@alunos_bp.route('/api/alunos/listar-com-matricula', methods=['GET'])
def listar_alunos_com_matricula():
    """Lista todos os alunos com matrícula formatada"""
    if 'user_id' not in session:
        return jsonify({'error': 'Usuário não autenticado'}), 401

    user_id = session['user_id']
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 100, type=int)  # Aumentado para 100
    search = request.args.get('search', '', type=str)

    try:
        # Query base
        query = Aluno.query.filter_by(user_id=user_id)
        
        # Aplicar filtro de busca se fornecido
        if search:
            # Buscar por nome ou matrícula
            if search.isdigit():
                # Se for número, buscar por ID/matrícula
                aluno_id = int(search)
                query = query.filter(Aluno.id == aluno_id)
            else:
                # Se for texto, buscar por nome
                query = query.filter(Aluno.nome.contains(search))
        
        # Paginação
        pagination = query.paginate(
            page=page, 
            per_page=per_page, 
            error_out=False
        )
        
        alunos = []
        for aluno in pagination.items:
            escola = Escola.query.get(aluno.escola_id)
            turma = Turma.query.get(aluno.turma_id)
            alunos.append({
                'id': aluno.id,
                'matricula': f"{aluno.id:05d}",  # Formatar como matrícula
                'nome': aluno.nome,
                'escola_id': aluno.escola_id,
                'turma_id': aluno.turma_id,
                'escola_nome': escola.nome if escola else '',
                'turma_nome': turma.nome if turma else '',
                'user_id': aluno.user_id
            })
        
        return jsonify({
            'alunos': alunos,
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page,
            'per_page': per_page,
            'has_next': pagination.has_next,
            'has_prev': pagination.has_prev
        })

    except Exception as e:
        print(f'[LOG] Erro ao listar alunos com matrícula: {e}')
        return jsonify({'error': f'Erro interno: {str(e)}'}), 500

# ==================== MIGRAÇÃO AUTO_INCREMENT ====================

@alunos_bp.route('/api/alunos/configurar-auto-increment', methods=['POST'])
def configurar_auto_increment():
    """Configura o AUTO_INCREMENT da tabela aluno para começar a partir de 10000"""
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