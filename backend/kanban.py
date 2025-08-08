from flask import Blueprint, render_template, request, jsonify, session, redirect, url_for
from database import db
from datetime import datetime
from functools import wraps
from email_notifications_avancado import email_notifier_avancado

kanban_bp = Blueprint('kanban_bp', __name__)

def admin_required(f):
    """Decorator para verificar se o usuário é administrador"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return jsonify({'error': 'Usuário não autenticado'}), 401
        
        from database import User
        user = User.query.get(session['user_id'])
        if not user or not user.is_admin():
            return jsonify({'error': 'Acesso negado. Apenas administradores podem acessar esta funcionalidade.'}), 403
        
        return f(*args, **kwargs)
    return decorated_function

# Modelo da Tarefa Kanban
class KanbanTask(db.Model):
    __tablename__ = 'kanban_tasks'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    status = db.Column(db.String(20), default='todo')  # todo, doing, review, done
    priority = db.Column(db.String(10), default='medium')  # lowest, low, medium, high
    assignee_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    created_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    deadline = db.Column(db.DateTime, nullable=True)  # Data máxima de entrega
    
    # Relacionamentos
    assignee = db.relationship('User', foreign_keys=[assignee_id], backref='assigned_tasks')
    creator = db.relationship('User', foreign_keys=[created_by], backref='created_tasks')

# Rota de teste
@kanban_bp.route('/api/kanban/test')
def test_kanban():
    """Rota de teste para verificar se o blueprint está funcionando"""
    return jsonify({'message': 'Kanban blueprint funcionando!', 'status': 'ok'})

# Rota para a página do kanban
@kanban_bp.route('/kanban')
def kanban_page():
    """Página do kanban - apenas para admins"""
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    
    from database import User
    user = User.query.get(session['user_id'])
    if not user or not user.is_admin():
        return redirect(url_for('dashboard'))
    
    return render_template('kanban.html')

# API para listar todas as tarefas
@kanban_bp.route('/api/kanban/tasks', methods=['GET'])
@admin_required
def listar_tarefas():
    """Listar todas as tarefas do kanban"""
    try:
        tasks = KanbanTask.query.order_by(KanbanTask.created_at.desc()).all()
        
        tasks_data = []
        for task in tasks:
            task_data = {
                'id': task.id,
                'title': task.title,
                'description': task.description,
                'status': task.status,
                'priority': task.priority,
                'assignee_id': task.assignee_id,
                'assignee_name': task.assignee.name if task.assignee else None,
                'created_by': task.created_by,
                'creator_name': task.creator.name,
                'created_at': task.created_at.isoformat(),
                'updated_at': task.updated_at.isoformat(),
                'deadline': task.deadline.isoformat() if task.deadline else None
            }
            tasks_data.append(task_data)
        
        return jsonify(tasks_data)
    
    except Exception as e:
        return jsonify({'error': f'Erro ao carregar tarefas: {str(e)}'}), 500

# API para criar nova tarefa
@kanban_bp.route('/api/kanban/tasks', methods=['POST'])
def criar_tarefa():
    """Criar nova tarefa no kanban"""
    try:
        print("🔍 DEBUG: Função criar_tarefa chamada")
        print(f"📋 Dados recebidos: {request.json}")
        print(f"👤 User ID na sessão: {session.get('user_id')}")
        
        data = request.json
        
        # Validar dados obrigatórios
        if not data.get('title'):
            return jsonify({'error': 'Título é obrigatório'}), 400
        
        if data.get('priority') not in ['lowest', 'low', 'medium', 'high']:
            return jsonify({'error': 'Prioridade deve ser: lowest, low, medium ou high'}), 400
        
        if data.get('status') not in ['todo', 'doing', 'review', 'done']:
            data['status'] = 'todo'  # Default para todo
        
        # Verificar se o assignee existe (se fornecido)
        assignee_id = data.get('assignee_id')
        if assignee_id:
            from database import User
            assignee = User.query.get(assignee_id)
            if not assignee:
                return jsonify({'error': 'Usuário responsável não encontrado'}), 404
        
        # Processar deadline se fornecido
        deadline = None
        if data.get('deadline'):
            try:
                deadline = datetime.fromisoformat(data['deadline'].replace('Z', '+00:00'))
            except ValueError:
                return jsonify({'error': 'Formato de data inválido para deadline'}), 400
        
        # Determinar quem está criando a tarefa
        created_by = session.get('user_id')
        if not created_by:
            # Se não há sessão, usar o primeiro usuário admin
            from database import User
            admin_user = User.query.filter_by(tipo_usuario='admin').first()
            if admin_user:
                created_by = admin_user.id
                print(f"⚠️ Nenhuma sessão ativa, usando admin padrão: {admin_user.name}")
            else:
                return jsonify({'error': 'Nenhum usuário admin encontrado'}), 500
        
        # Criar nova tarefa
        nova_tarefa = KanbanTask(
            title=data['title'],
            description=data.get('description', ''),
            status=data.get('status', 'todo'),
            priority=data.get('priority', 'medium'),
            assignee_id=assignee_id,
            created_by=created_by,
            deadline=deadline
        )
        
        db.session.add(nova_tarefa)
        db.session.commit()
        
        # Enviar notificação por email se houver um responsável atribuído
        if assignee_id:
            print(f"📧 Tentando enviar email para usuário ID: {assignee_id}")
            try:
                from database import User
                assignee = User.query.get(assignee_id)
                if assignee:
                    print(f"👤 Usuário encontrado: {assignee.name} ({assignee.email})")
                    result = email_notifier_avancado.send_task_assignment_email_avancado(nova_tarefa.id, assignee_id, User, KanbanTask)
                    if result:
                        print(f"✅ Email enviado com sucesso para: {assignee.email}")
                    else:
                        print(f"❌ Falha ao enviar email para: {assignee.email}")
                else:
                    print(f"❌ Usuário ID {assignee_id} não encontrado")
            except Exception as e:
                print(f"⚠️ Erro ao enviar email de notificação: {str(e)}")
        else:
            print("📧 Nenhum responsável atribuído - email não enviado")
        
        # Enviar notificação WhatsApp se houver um responsável atribuído
        if assignee_id:
            print(f"📱 Tentando enviar WhatsApp para usuário ID: {assignee_id}")
            try:
                from whatsapp_notifications import send_whatsapp_task_notification
                result = send_whatsapp_task_notification(nova_tarefa.id, assignee_id)
                if result:
                    print(f"✅ WhatsApp enviado com sucesso para usuário ID: {assignee_id}")
                else:
                    print(f"❌ Falha ao enviar WhatsApp para usuário ID: {assignee_id}")
            except Exception as e:
                print(f"⚠️ Erro ao enviar WhatsApp de notificação: {str(e)}")
        else:
            print("📱 Nenhum responsável atribuído - WhatsApp não enviado")
        
        return jsonify({
            'success': True,
            'message': 'Tarefa criada com sucesso!',
            'task_id': nova_tarefa.id
        }), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Erro ao criar tarefa: {str(e)}'}), 500

# API para atualizar tarefa
@kanban_bp.route('/api/kanban/tasks/<int:task_id>', methods=['PUT'])
@admin_required
def atualizar_tarefa(task_id):
    """Atualizar tarefa existente"""
    try:
        task = KanbanTask.query.get_or_404(task_id)
        data = request.json
        
        # Atualizar campos
        if 'title' in data:
            task.title = data['title']
        if 'description' in data:
            task.description = data['description']
        if 'status' in data:
            if data['status'] not in ['todo', 'doing', 'review', 'done']:
                return jsonify({'error': 'Status inválido'}), 400
            task.status = data['status']
        if 'priority' in data:
            if data['priority'] not in ['lowest', 'low', 'medium', 'high']:
                return jsonify({'error': 'Prioridade inválida'}), 400
            task.priority = data['priority']
        if 'assignee_id' in data:
            task.assignee_id = data['assignee_id']
        if 'deadline' in data:
            if data['deadline']:
                try:
                    task.deadline = datetime.fromisoformat(data['deadline'].replace('Z', '+00:00'))
                except ValueError:
                    return jsonify({'error': 'Formato de data inválido para deadline'}), 400
            else:
                task.deadline = None
        
        task.updated_at = datetime.utcnow()
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Tarefa atualizada com sucesso!'
        })
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Erro ao atualizar tarefa: {str(e)}'}), 500

# API para excluir tarefa
@kanban_bp.route('/api/kanban/tasks/<int:task_id>', methods=['DELETE'])
@admin_required
def excluir_tarefa(task_id):
    """Excluir tarefa"""
    try:
        task = KanbanTask.query.get_or_404(task_id)
        db.session.delete(task)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Tarefa excluída com sucesso!'
        })
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Erro ao excluir tarefa: {str(e)}'}), 500

# API para estatísticas do kanban
@kanban_bp.route('/api/kanban/stats', methods=['GET'])
@admin_required
def estatisticas_kanban():
    """Obter estatísticas do kanban"""
    try:
        total_tasks = KanbanTask.query.count()
        todo_tasks = KanbanTask.query.filter_by(status='todo').count()
        doing_tasks = KanbanTask.query.filter_by(status='doing').count()
        review_tasks = KanbanTask.query.filter_by(status='review').count()
        done_tasks = KanbanTask.query.filter_by(status='done').count()
        
        # Tarefas com deadline próximo (próximos 3 dias)
        from datetime import timedelta
        deadline_proximo = datetime.utcnow() + timedelta(days=3)
        tasks_deadline_proximo = KanbanTask.query.filter(
            KanbanTask.deadline <= deadline_proximo,
            KanbanTask.deadline >= datetime.utcnow(),
            KanbanTask.status != 'done'
        ).count()
        
        # Tarefas atrasadas
        tasks_atrasadas = KanbanTask.query.filter(
            KanbanTask.deadline < datetime.utcnow(),
            KanbanTask.status != 'done'
        ).count()
        
        stats = {
            'total': total_tasks,
            'todo': todo_tasks,
            'doing': doing_tasks,
            'review': review_tasks,
            'done': done_tasks,
            'deadline_proximo': tasks_deadline_proximo,
            'atrasadas': tasks_atrasadas
        }
        
        return jsonify(stats)
    
    except Exception as e:
        return jsonify({'error': f'Erro ao carregar estatísticas: {str(e)}'}), 500

# API para listar tarefas do usuário logado
@kanban_bp.route('/api/kanban/my-tasks', methods=['GET'])
def minhas_tarefas():
    """Listar tarefas atribuídas ao usuário logado"""
    if 'user_id' not in session:
        return jsonify({'error': 'Usuário não autenticado'}), 401
    
    try:
        tasks = KanbanTask.query.filter_by(assignee_id=session['user_id']).order_by(KanbanTask.created_at.desc()).all()
        
        tasks_data = []
        for task in tasks:
            task_data = {
                'id': task.id,
                'title': task.title,
                'description': task.description,
                'status': task.status,
                'priority': task.priority,
                'created_by': task.created_by,
                'creator_name': task.creator.name,
                'created_at': task.created_at.isoformat(),
                'updated_at': task.updated_at.isoformat(),
                'deadline': task.deadline.isoformat() if task.deadline else None
            }
            tasks_data.append(task_data)
        
        return jsonify(tasks_data)
    
    except Exception as e:
        return jsonify({'error': f'Erro ao carregar suas tarefas: {str(e)}'}), 500

# API para usuário comum atualizar status de sua tarefa
@kanban_bp.route('/api/kanban/my-tasks/<int:task_id>/status', methods=['PUT'])
def atualizar_status_minha_tarefa(task_id):
    """Permitir que usuário comum atualize o status de suas tarefas atribuídas"""
    if 'user_id' not in session:
        return jsonify({'error': 'Usuário não autenticado'}), 401
    
    try:
        task = KanbanTask.query.get_or_404(task_id)
        
        # Verificar se a tarefa está atribuída ao usuário atual
        if task.assignee_id != session['user_id']:
            return jsonify({'error': 'Você só pode atualizar tarefas atribuídas a você'}), 403
        
        data = request.json
        new_status = data.get('status')
        
        if new_status not in ['todo', 'doing', 'review', 'done']:
            return jsonify({'error': 'Status inválido'}), 400
        
        old_status = task.status
        task.status = new_status
        task.updated_at = datetime.utcnow()
        db.session.commit()
        
        # Enviar notificação por email sobre mudança de status
        try:
            from database import User
            # Por enquanto, manter o sistema antigo para atualizações
            from email_notifications import email_notifier
            email_notifier.send_task_update_email(task.id, task.assignee_id, old_status, new_status, User, KanbanTask)
        except Exception as e:
            print(f"⚠️ Erro ao enviar email de atualização: {str(e)}")
        
        # Enviar notificação WhatsApp sobre mudança de status
        try:
            from whatsapp_notifications import send_whatsapp_status_notification
            result = send_whatsapp_status_notification(task.id, task.assignee_id, new_status)
            if result:
                print(f"✅ WhatsApp de atualização enviado com sucesso para tarefa {task.id}")
            else:
                print(f"❌ Falha ao enviar WhatsApp de atualização para tarefa {task.id}")
        except Exception as e:
            print(f"⚠️ Erro ao enviar WhatsApp de atualização: {str(e)}")
        
        return jsonify({
            'success': True,
            'message': 'Status da tarefa atualizado com sucesso!'
        })
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Erro ao atualizar status da tarefa: {str(e)}'}), 500

# API para atribuir tarefa para um usuário
@kanban_bp.route('/api/kanban/tasks/<int:task_id>/atribuir', methods=['PUT'])
def atribuir_tarefa(task_id):
    """Atribuir tarefa para um usuário (permitido para admins ou auto-atribuição)"""
    if 'user_id' not in session:
        return jsonify({'error': 'Usuário não autenticado'}), 401
    
    try:
        task = KanbanTask.query.get_or_404(task_id)
        data = request.json
        
        from database import User
        current_user = User.query.get(session['user_id'])
        if not current_user:
            return jsonify({'error': 'Usuário não encontrado'}), 404
        
        user_id_to_assign = data.get('user_id')
        
        # Verificar permissões
        if current_user.is_admin():
            # Admin pode atribuir para qualquer usuário
            if user_id_to_assign:
                assignee = User.query.get(user_id_to_assign)
                if not assignee:
                    return jsonify({'error': 'Usuário para atribuição não encontrado'}), 404
            else:
                return jsonify({'error': 'ID do usuário é obrigatório'}), 400
        else:
            # Usuário comum só pode se auto-atribuir
            user_id_to_assign = session['user_id']
        
        # Verificar se a tarefa já está atribuída
        if task.assignee_id:
            return jsonify({'error': 'Esta tarefa já está atribuída a outro usuário'}), 400
        
        # Atribuir a tarefa
        task.assignee_id = user_id_to_assign
        task.updated_at = datetime.utcnow()
        db.session.commit()
        
        # Enviar notificação por email
        try:
            email_notifier_avancado.send_task_assignment_email_avancado(task.id, user_id_to_assign, User, KanbanTask)
        except Exception as e:
            print(f"⚠️ Erro ao enviar email de atribuição: {str(e)}")
        
        # Enviar notificação WhatsApp
        try:
            from whatsapp_notifications import send_whatsapp_task_notification
            result = send_whatsapp_task_notification(task.id, user_id_to_assign)
            if result:
                print(f"✅ WhatsApp de atribuição enviado com sucesso para usuário {user_id_to_assign}")
            else:
                print(f"❌ Falha ao enviar WhatsApp de atribuição para usuário {user_id_to_assign}")
        except Exception as e:
            print(f"⚠️ Erro ao enviar WhatsApp de atribuição: {str(e)}")
        except Exception as e:
            print(f"⚠️ Erro ao enviar email de notificação: {str(e)}")
        
        assignee_name = User.query.get(user_id_to_assign).name
        return jsonify({
            'success': True,
            'message': f'Tarefa atribuída para {assignee_name} com sucesso!'
        })
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'Erro ao atribuir tarefa: {str(e)}'}), 500 