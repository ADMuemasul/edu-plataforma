from flask import Flask, request, jsonify, session, redirect, url_for
from flask_cors import CORS
from auth_simple import auth_bp
from database_simple import (
    create_plano_aula, get_planos_aula, get_plano_aula_by_id, 
    update_plano_aula, delete_plano_aula, init_db
)
from plano_aula_simple import gerar_plano_com_ia
from datetime import datetime
import os
from dotenv import load_dotenv
from functools import wraps

# Carregar variáveis de ambiente
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'sua-chave-secreta-aqui')

# Configurar CORS
CORS(app, supports_credentials=True)

# Registrar blueprints
app.register_blueprint(auth_bp, url_prefix='/auth')

def super_admin_required(f):
    """Decorator para verificar se o usuário é um dos super admins autorizados"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return jsonify({'error': 'Usuário não autenticado'}), 401
        
        # Emails dos super admins autorizados
        SUPER_ADMINS = ['mateus@admin', 'admin@escola.com']
        
        user_email = session.get('user_email')
        if user_email not in SUPER_ADMINS:
            return jsonify({'error': 'Acesso negado. Apenas super administradores podem acessar esta funcionalidade.'}), 403
        
        return f(*args, **kwargs)
    return decorated_function

@app.route('/gerar-plano', methods=['POST'])
def gerar_plano():
    try:
        data = request.get_json()
        componente = data.get('componente')
        ano = data.get('ano')
        tema = data.get('tema')
        objetivos = data.get('objetivos')
        habilidades = data.get('habilidades', [])
        
        if not all([componente, ano, tema, objetivos]):
            return jsonify({'error': 'Campos obrigatórios: componente, ano, tema, objetivos'}), 400
        
        # Gerar plano usando IA
        plano_gerado = gerar_plano_com_ia(componente, ano, tema, objetivos, habilidades)
        
        return jsonify({
            'titulo': f'{tema} - {ano}',
            'conteudo': plano_gerado,
            'componente': componente,
            'ano': ano
        }), 200
    
    except Exception as e:
        print(f"Erro ao gerar plano: {e}")
        # Fallback para plano modelo
        plano_modelo = f"""
        # PLANO DE AULA - {data.get('tema', 'Tema')}
        
        **Componente:** {data.get('componente', 'N/A')}
        **Ano:** {data.get('ano', 'N/A')}
        
        ## Objetivos
        {data.get('objetivos', 'N/A')}
        
        ## Desenvolvimento
        Este é um plano modelo. Configure sua chave OpenAI para gerar planos personalizados.
        
        ## Recursos Necessários
        - Material didático
        - Quadro
        - Materiais de apoio
        
        ## Avaliação
        Avaliação formativa durante a aula.
        """
        
        return jsonify({
            'titulo': f"{data.get('tema', 'Tema')} - {data.get('ano', 'N/A')}",
            'conteudo': plano_modelo,
            'componente': data.get('componente', 'N/A'),
            'ano': data.get('ano', 'N/A')
        }), 200

@app.route('/salvar-plano', methods=['POST'])
def salvar_plano():
    if 'user_id' not in session:
        return jsonify({'error': 'Usuário não autenticado'}), 401
    
    try:
        data = request.get_json()
        titulo = data.get('titulo')
        conteudo = data.get('conteudo')
        componente = data.get('componente')
        ano = data.get('ano')
        
        if not all([titulo, conteudo]):
            return jsonify({'error': 'Título e conteúdo são obrigatórios'}), 400
        
        plano_id = create_plano_aula(
            titulo=titulo,
            conteudo=conteudo,
            componente=componente,
            ano=ano,
            data_criacao=datetime.now(),
            usuario_id=session['user_id']
        )
        
        return jsonify({
            'message': 'Plano salvo com sucesso',
            'plano_id': plano_id
        }), 201
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/planos', methods=['GET'])
def listar_planos():
    if 'user_id' not in session:
        return jsonify({'error': 'Usuário não autenticado'}), 401
    
    try:
        planos = get_planos_aula(session['user_id'])
        return jsonify({'planos': planos}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/planos/<int:plano_id>', methods=['GET'])
def buscar_plano(plano_id):
    if 'user_id' not in session:
        return jsonify({'error': 'Usuário não autenticado'}), 401
    
    try:
        plano = get_plano_aula_by_id(plano_id, session['user_id'])
        if not plano:
            return jsonify({'error': 'Plano não encontrado'}), 404
        
        return jsonify({'plano': plano}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/planos/<int:plano_id>', methods=['PUT'])
def atualizar_plano(plano_id):
    if 'user_id' not in session:
        return jsonify({'error': 'Usuário não autenticado'}), 401
    
    try:
        data = request.get_json()
        titulo = data.get('titulo')
        conteudo = data.get('conteudo')
        componente = data.get('componente')
        ano = data.get('ano')
        
        if not all([titulo, conteudo]):
            return jsonify({'error': 'Título e conteúdo são obrigatórios'}), 400
        
        sucesso = update_plano_aula(
            plano_id=plano_id,
            titulo=titulo,
            conteudo=conteudo,
            componente=componente,
            ano=ano,
            usuario_id=session['user_id']
        )
        
        if not sucesso:
            return jsonify({'error': 'Plano não encontrado ou não autorizado'}), 404
        
        return jsonify({'message': 'Plano atualizado com sucesso'}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/planos/<int:plano_id>', methods=['DELETE'])
def excluir_plano(plano_id):
    if 'user_id' not in session:
        return jsonify({'error': 'Usuário não autenticado'}), 401
    
    try:
        sucesso = delete_plano_aula(plano_id, session['user_id'])
        
        if not sucesso:
            return jsonify({'error': 'Plano não encontrado ou não autorizado'}), 404
        
        return jsonify({'message': 'Plano excluído com sucesso'}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/test', methods=['GET'])
def test():
    return jsonify({'message': 'Servidor funcionando!'}), 200

@app.route('/usuarios')
def usuarios_page():
    """Página de gestão de usuários - apenas para super admins"""
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    
    # Verificar se é um dos super admins
    SUPER_ADMINS = ['mateus@admin', 'admin@escola.com']
    user_email = session.get('user_email')
    
    if user_email not in SUPER_ADMINS:
        return redirect(url_for('dashboard'))
    
    # Renderizar página de usuários (adaptar para usar template engine se necessário)
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Gestão de Usuários</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 20px; }
            .container { max-width: 1200px; margin: 0 auto; }
            .access-denied { color: red; text-align: center; padding: 20px; }
            .user-list { margin-top: 20px; }
            table { width: 100%; border-collapse: collapse; }
            th, td { padding: 10px; border: 1px solid #ddd; }
            th { background: #f5f5f5; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🔐 Gestão de Usuários - Acesso Restrito</h1>
            <p>Apenas usuários autorizados podem acessar esta seção.</p>
            
            <div class="user-list">
                <h2>Usuários Autorizados:</h2>
                <table>
                    <thead>
                        <tr>
                            <th>Nome</th>
                            <th>Email</th>
                            <th>Status</th>
                            <th>Nível</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr>
                            <td>Mateus Oliveira da Conceição</td>
                            <td>mateus@admin</td>
                            <td>ATIVO</td>
                            <td>Super Administrador</td>
                        </tr>
                        <tr>
                            <td>Administrador</td>
                            <td>admin@escola.com</td>
                            <td>ATIVO</td>
                            <td>Super Administrador</td>
                        </tr>
                    </tbody>
                </table>
            </div>
            
            <div style="margin-top: 20px;">
                <a href="/dashboard" style="background: #007bff; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px;">Voltar ao Dashboard</a>
            </div>
        </div>
    </body>
    </html>
    """

@app.route('/api/usuarios', methods=['GET'])
@super_admin_required
def listar_usuarios():
    """Listar usuários - apenas super admins"""
    try:
        usuarios = [
            {
                'id': 1,
                'name': 'Mateus Oliveira da Conceição',
                'email': 'mateus@admin',
                'tipo_usuario': 'admin',
                'ativo': True,
                'is_current_user': session.get('user_email') == 'mateus@admin'
            },
            {
                'id': 2,
                'name': 'Administrador',
                'email': 'admin@escola.com',
                'tipo_usuario': 'admin',
                'ativo': True,
                'is_current_user': session.get('user_email') == 'admin@escola.com'
            }
        ]
        
        return jsonify({
            'success': True,
            'usuarios': usuarios,
            'total': len(usuarios)
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/usuarios/estatisticas', methods=['GET'])
@super_admin_required
def estatisticas_usuarios():
    """Estatísticas dos usuários - apenas super admins"""
    try:
        return jsonify({
            'success': True,
            'estatisticas': {
                'total': 2,
                'ativos': 2,
                'inativos': 0,
                'admins': 2,
                'normais': 0
            }
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/verificar-acesso-usuarios', methods=['GET'])
def verificar_acesso_usuarios():
    """Verificar se o usuário tem acesso à gestão de usuários"""
    if 'user_id' not in session:
        return jsonify({'acesso': False, 'motivo': 'Usuário não autenticado'}), 401
    
    SUPER_ADMINS = ['mateus@admin', 'admin@escola.com']
    user_email = session.get('user_email')
    
    if user_email in SUPER_ADMINS:
        return jsonify({'acesso': True, 'nivel': 'super_admin'})
    else:
        return jsonify({'acesso': False, 'motivo': 'Acesso restrito aos super administradores'})

if __name__ == '__main__':
    # Inicializar banco de dados
    init_db()
    
    print("🚀 Iniciando servidor Flask (versão simples)...")
    app.run(debug=True, host='0.0.0.0', port=5000) 