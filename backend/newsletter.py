#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from flask import Blueprint, request, jsonify
from database import db
from datetime import datetime
import re
from email_notifications import email_notifier

newsletter_bp = Blueprint('newsletter', __name__)

class Newsletter(db.Model):
    """Modelo para armazenar inscrições da newsletter"""
    __tablename__ = 'newsletter'
    
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False, unique=True)
    whatsapp = db.Column(db.String(20), nullable=False)
    ativo = db.Column(db.Boolean, default=True)
    criado_em = db.Column(db.DateTime, server_default=db.func.now())
    atualizado_em = db.Column(db.DateTime, server_default=db.func.now(), onupdate=db.func.now())
    
    def to_dict(self):
        """Converte para dicionário"""
        return {
            'id': self.id,
            'nome': self.nome,
            'email': self.email,
            'whatsapp': self.whatsapp,
            'ativo': self.ativo,
            'criado_em': self.criado_em.isoformat() if self.criado_em else None,
            'atualizado_em': self.atualizado_em.isoformat() if self.atualizado_em else None
        }

def validar_email(email):
    """Valida formato de email"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validar_whatsapp(whatsapp):
    """Valida formato de WhatsApp brasileiro"""
    # Remove todos os caracteres não numéricos
    numeros = re.sub(r'\D', '', whatsapp)
    
    # Verifica se tem 10 ou 11 dígitos (com ou sem DDD)
    if len(numeros) not in [10, 11]:
        return False
    
    # Verifica se começa com DDD válido (11-99)
    ddd = int(numeros[:2])
    if ddd < 11 or ddd > 99:
        return False
    
    return True

def formatar_whatsapp(whatsapp):
    """Formata WhatsApp para padrão brasileiro"""
    numeros = re.sub(r'\D', '', whatsapp)
    
    if len(numeros) == 11:
        return f"({numeros[:2]}) {numeros[2:7]}-{numeros[7:]}"
    elif len(numeros) == 10:
        return f"({numeros[:2]}) {numeros[2:6]}-{numeros[6:]}"
    else:
        return whatsapp

@newsletter_bp.route('/api/newsletter/inscrever', methods=['POST'])
def inscrever_newsletter():
    """Endpoint para inscrição na newsletter"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                'success': False,
                'message': 'Dados não fornecidos'
            }), 400
        
        # Extrair dados
        nome = data.get('nome', '').strip()
        email = data.get('email', '').strip().lower()
        whatsapp = data.get('whatsapp', '').strip()
        
        # Validações
        if not nome:
            return jsonify({
                'success': False,
                'message': 'Nome é obrigatório'
            }), 400
        
        if not email:
            return jsonify({
                'success': False,
                'message': 'E-mail é obrigatório'
            }), 400
        
        if not validar_email(email):
            return jsonify({
                'success': False,
                'message': 'E-mail inválido'
            }), 400
        
        if not whatsapp:
            return jsonify({
                'success': False,
                'message': 'WhatsApp é obrigatório'
            }), 400
        
        if not validar_whatsapp(whatsapp):
            return jsonify({
                'success': False,
                'message': 'WhatsApp inválido'
            }), 400
        
        # Formatar WhatsApp
        whatsapp_formatado = formatar_whatsapp(whatsapp)
        
        # Verificar se email já existe
        inscrito_existente = Newsletter.query.filter_by(email=email).first()
        
        if inscrito_existente:
            # Atualizar dados existentes
            inscrito_existente.nome = nome
            inscrito_existente.whatsapp = whatsapp_formatado
            inscrito_existente.ativo = True
            inscrito_existente.atualizado_em = datetime.now()
            
            db.session.commit()
            
            # Enviar email de boas-vindas (mesmo para atualizações)
            try:
                email_enviado = email_notifier.send_newsletter_welcome_email(
                    nome=nome,
                    email=email,
                    whatsapp=whatsapp_formatado
                )
                
                if email_enviado:
                    print(f"📧 Email de boas-vindas enviado para {nome} ({email}) - Atualização")
                else:
                    print(f"⚠️ Falha ao enviar email para {nome} ({email}) - Atualização")
                    
            except Exception as e:
                print(f"❌ Erro ao enviar email de boas-vindas: {str(e)}")
                # Não falha a atualização se o email der erro
            
            return jsonify({
                'success': True,
                'message': 'Inscrição atualizada com sucesso!',
                'data': inscrito_existente.to_dict()
            }), 200
        
        # Criar nova inscrição
        nova_inscricao = Newsletter(
            nome=nome,
            email=email,
            whatsapp=whatsapp_formatado,
            ativo=True
        )
        
        db.session.add(nova_inscricao)
        db.session.commit()
        
        print(f"✅ Nova inscrição newsletter: {nome} ({email})")
        
        # Enviar email de boas-vindas
        try:
            email_enviado = email_notifier.send_newsletter_welcome_email(
                nome=nome,
                email=email,
                whatsapp=whatsapp_formatado
            )
            
            if email_enviado:
                print(f"📧 Email de boas-vindas enviado para {nome} ({email})")
            else:
                print(f"⚠️ Falha ao enviar email para {nome} ({email})")
                
        except Exception as e:
            print(f"❌ Erro ao enviar email de boas-vindas: {str(e)}")
            # Não falha a inscrição se o email der erro
        
        return jsonify({
            'success': True,
            'message': 'Inscrição realizada com sucesso! Em breve você receberá nossas novidades.',
            'data': nova_inscricao.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        print(f"❌ Erro ao inscrever newsletter: {str(e)}")
        
        return jsonify({
            'success': False,
            'message': 'Erro interno do servidor'
        }), 500

@newsletter_bp.route('/api/newsletter/inscritos', methods=['GET'])
def listar_inscritos():
    """Endpoint para listar inscritos (apenas admin)"""
    try:
        # Aqui você pode adicionar autenticação de admin
        # Por enquanto, retorna todos os inscritos ativos
        
        inscritos = Newsletter.query.filter_by(ativo=True).order_by(Newsletter.criado_em.desc()).all()
        
        return jsonify({
            'success': True,
            'total': len(inscritos),
            'inscritos': [inscrito.to_dict() for inscrito in inscritos]
        }), 200
        
    except Exception as e:
        print(f"❌ Erro ao listar inscritos: {str(e)}")
        
        return jsonify({
            'success': False,
            'message': 'Erro interno do servidor'
        }), 500

@newsletter_bp.route('/api/newsletter/desinscrever/<email>', methods=['POST'])
def desinscrever_newsletter(email):
    """Endpoint para desinscrição da newsletter"""
    try:
        inscrito = Newsletter.query.filter_by(email=email.lower()).first()
        
        if not inscrito:
            return jsonify({
                'success': False,
                'message': 'E-mail não encontrado'
            }), 404
        
        inscrito.ativo = False
        inscrito.atualizado_em = datetime.now()
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Desinscrição realizada com sucesso'
        }), 200
        
    except Exception as e:
        db.session.rollback()
        print(f"❌ Erro ao desinscrever: {str(e)}")
        
        return jsonify({
            'success': False,
            'message': 'Erro interno do servidor'
        }), 500

@newsletter_bp.route('/api/newsletter/estatisticas', methods=['GET'])
def estatisticas_newsletter():
    """Endpoint para estatísticas da newsletter"""
    try:
        total_inscritos = Newsletter.query.filter_by(ativo=True).count()
        total_desinscritos = Newsletter.query.filter_by(ativo=False).count()
        
        # Inscrições por mês (últimos 6 meses)
        from sqlalchemy import func
        from datetime import datetime, timedelta
        
        seis_meses_atras = datetime.now() - timedelta(days=180)
        
        inscricoes_por_mes = db.session.query(
            func.date_format(Newsletter.criado_em, '%Y-%m').label('mes'),
            func.count(Newsletter.id).label('total')
        ).filter(
            Newsletter.criado_em >= seis_meses_atras,
            Newsletter.ativo == True
        ).group_by(
            func.date_format(Newsletter.criado_em, '%Y-%m')
        ).order_by('mes').all()
        
        return jsonify({
            'success': True,
            'estatisticas': {
                'total_inscritos': total_inscritos,
                'total_desinscritos': total_desinscritos,
                'inscricoes_por_mes': [
                    {'mes': item.mes, 'total': item.total} 
                    for item in inscricoes_por_mes
                ]
            }
        }), 200
        
    except Exception as e:
        print(f"❌ Erro ao obter estatísticas: {str(e)}")
        
        return jsonify({
            'success': False,
            'message': 'Erro interno do servidor'
        }), 500 