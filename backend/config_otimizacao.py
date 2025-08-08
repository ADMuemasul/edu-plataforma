#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
⚙️ CONFIGURAÇÕES DE OTIMIZAÇÃO - EDU PLATAFORMA
Configurações para otimizar o servidor Flask e evitar travamentos
com múltiplos usuários simultâneos.

Principais otimizações:
- Configurações de threading
- Timeouts otimizados
- Pool de conexões
- Cache de sessões
- Logs de performance
"""

import os
from datetime import timedelta

# ==================== CONFIGURAÇÕES DO SERVIDOR ====================

# Configurações básicas do Flask
FLASK_CONFIG = {
    'DEBUG': False,                    # Desabilitar debug em produção
    'TESTING': False,                  # Modo de teste
    'SECRET_KEY': os.getenv('SECRET_KEY', 'chave_secreta_desenvolvimento'),
    'PERMANENT_SESSION_LIFETIME': timedelta(hours=24),  # Sessão de 24h
    'SESSION_COOKIE_SECURE': False,    # True apenas com HTTPS
    'SESSION_COOKIE_HTTPONLY': True,   # Proteção XSS
    'SESSION_COOKIE_SAMESITE': 'Lax',  # Proteção CSRF
    'MAX_CONTENT_LENGTH': 16 * 1024 * 1024,  # 16MB max upload
}

# Configurações de threading e processos
SERVER_CONFIG = {
    'host': '0.0.0.0',                # Aceitar conexões externas
    'port': 5000,                     # Porta padrão
    'debug': False,                   # Debug desabilitado
    'threaded': True,                 # Habilitar threading
    'processes': 1,                   # Apenas 1 processo para evitar conflitos
    'use_reloader': False,            # Desabilitar auto-reload
}

# ==================== CONFIGURAÇÕES DE BANCO DE DADOS ====================

# Configurações de pool de conexões MySQL
DATABASE_CONFIG = {
    'pool_size': 10,                  # Máximo 10 conexões no pool
    'pool_recycle': 3600,             # Reciclar conexões a cada 1h
    'pool_pre_ping': True,            # Verificar conexão antes de usar
    'max_overflow': 20,               # Máximo 20 conexões extras
    'echo': False,                    # Não mostrar SQL no log
}

# ==================== CONFIGURAÇÕES DE CACHE ====================

# Configurações de cache para sessões e dados
CACHE_CONFIG = {
    'CACHE_TYPE': 'simple',           # Cache em memória
    'CACHE_DEFAULT_TIMEOUT': 300,     # 5 minutos
    'CACHE_KEY_PREFIX': 'edu_',       # Prefixo para chaves
    'CACHE_THRESHOLD': 1000,          # Máximo 1000 itens no cache
}

# ==================== CONFIGURAÇÕES DE LOGS ====================

# Configurações de logging
LOG_CONFIG = {
    'level': 'INFO',                  # Nível de log
    'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    'file': 'app.log',                # Arquivo de log
    'max_bytes': 10 * 1024 * 1024,    # 10MB por arquivo
    'backup_count': 5,                # Manter 5 backups
}

# ==================== CONFIGURAÇÕES DE PERFORMANCE ====================

# Timeouts para requests
TIMEOUT_CONFIG = {
    'request_timeout': 30,            # 30s timeout para requests
    'database_timeout': 10,           # 10s timeout para banco
    'file_upload_timeout': 60,        # 60s timeout para uploads
}

# Configurações de rate limiting
RATE_LIMIT_CONFIG = {
    'enabled': True,                  # Habilitar rate limiting
    'requests_per_minute': 100,       # 100 requests por minuto por IP
    'burst_limit': 20,                # 20 requests em burst
}

# ==================== CONFIGURAÇÕES DE SEGURANÇA ====================

# Configurações de segurança
SECURITY_CONFIG = {
    'csrf_protection': True,          # Proteção CSRF
    'xss_protection': True,           # Proteção XSS
    'content_security_policy': True,  # CSP headers
    'strict_transport_security': False,  # HSTS (True apenas com HTTPS)
}

# ==================== CONFIGURAÇÕES DE MONITORAMENTO ====================

# Configurações de monitoramento
MONITOR_CONFIG = {
    'health_check_interval': 30,      # Check de saúde a cada 30s
    'performance_logging': True,      # Log de performance
    'error_tracking': True,           # Rastreamento de erros
    'memory_monitoring': True,        # Monitoramento de memória
}

# ==================== FUNÇÕES DE APLICAÇÃO ====================

def aplicar_configuracoes_flask(app):
    """Aplica as configurações otimizadas no app Flask"""
    
    # Aplicar configurações básicas
    for key, value in FLASK_CONFIG.items():
        app.config[key] = value
    
    # Configurar logging
    if not app.debug:
        import logging
        from logging.handlers import RotatingFileHandler
        
        if not os.path.exists('logs'):
            os.mkdir('logs')
        
        file_handler = RotatingFileHandler(
            f'logs/{LOG_CONFIG["file"]}', 
            maxBytes=LOG_CONFIG['max_bytes'], 
            backupCount=LOG_CONFIG['backup_count']
        )
        file_handler.setFormatter(logging.Formatter(LOG_CONFIG['format']))
        file_handler.setLevel(getattr(logging, LOG_CONFIG['level']))
        app.logger.addHandler(file_handler)
        app.logger.setLevel(getattr(logging, LOG_CONFIG['level']))
        app.logger.info('EDU PLATAFORMA iniciado com configurações otimizadas')

def configurar_database_pool(engine):
    """Configura pool de conexões do banco de dados"""
    engine.pool_size = DATABASE_CONFIG['pool_size']
    engine.pool_recycle = DATABASE_CONFIG['pool_recycle']
    engine.pool_pre_ping = DATABASE_CONFIG['pool_pre_ping']
    engine.max_overflow = DATABASE_CONFIG['max_overflow']
    engine.echo = DATABASE_CONFIG['echo']

def configurar_rate_limiting(app):
    """Configura rate limiting se habilitado"""
    if RATE_LIMIT_CONFIG['enabled']:
        try:
            from flask_limiter import Limiter
            from flask_limiter.util import get_remote_address
            
            limiter = Limiter(
                app,
                key_func=get_remote_address,
                default_limits=[f"{RATE_LIMIT_CONFIG['requests_per_minute']}/minute"],
                storage_uri="memory://"
            )
            
            app.limiter = limiter
            print("✅ Rate limiting configurado")
            
        except ImportError:
            print("⚠️  Flask-Limiter não instalado - rate limiting desabilitado")

def configurar_seguranca(app):
    """Configura headers de segurança"""
    
    @app.after_request
    def add_security_headers(response):
        if SECURITY_CONFIG['xss_protection']:
            response.headers['X-XSS-Protection'] = '1; mode=block'
        
        if SECURITY_CONFIG['content_security_policy']:
            response.headers['Content-Security-Policy'] = "default-src 'self'"
        
        if SECURITY_CONFIG['strict_transport_security']:
            response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
        
        return response

def configurar_monitoramento(app):
    """Configura monitoramento de performance"""
    
    if MONITOR_CONFIG['performance_logging']:
        import time
        
        @app.before_request
        def before_request():
            g.start = time.time()
        
        @app.after_request
        def after_request(response):
            if hasattr(g, 'start'):
                diff = time.time() - g.start
                if diff > 1.0:  # Log requests lentos (> 1s)
                    app.logger.warning(f'Request lento: {request.endpoint} - {diff:.2f}s')
            return response

def obter_configuracao_servidor():
    """Retorna configuração otimizada do servidor"""
    return SERVER_CONFIG

def obter_configuracao_database():
    """Retorna configuração otimizada do banco"""
    return DATABASE_CONFIG

# ==================== VALIDAÇÃO DE CONFIGURAÇÕES ====================

def validar_configuracoes():
    """Valida se todas as configurações estão corretas"""
    erros = []
    
    # Validar configurações do servidor
    if SERVER_CONFIG['processes'] > 1:
        erros.append("⚠️  Usar apenas 1 processo para evitar conflitos")
    
    if SERVER_CONFIG['debug']:
        erros.append("⚠️  Debug habilitado - desabilitar em produção")
    
    # Validar configurações de banco
    if DATABASE_CONFIG['pool_size'] < 5:
        erros.append("⚠️  Pool size muito baixo para múltiplos usuários")
    
    # Validar timeouts
    if TIMEOUT_CONFIG['request_timeout'] < 10:
        erros.append("⚠️  Timeout de request muito baixo")
    
    return erros

def imprimir_configuracoes():
    """Imprime resumo das configurações"""
    print("⚙️  CONFIGURAÇÕES DE OTIMIZAÇÃO - EDU PLATAFORMA")
    print("="*60)
    print(f"🖥️  Servidor: {SERVER_CONFIG['host']}:{SERVER_CONFIG['port']}")
    print(f"🧵 Threading: {SERVER_CONFIG['threaded']}")
    print(f"🔄 Processos: {SERVER_CONFIG['processes']}")
    print(f"🐛 Debug: {SERVER_CONFIG['debug']}")
    print(f"💾 Pool DB: {DATABASE_CONFIG['pool_size']} conexões")
    print(f"⏰ Timeout: {TIMEOUT_CONFIG['request_timeout']}s")
    print(f"🛡️  Rate Limit: {RATE_LIMIT_CONFIG['enabled']}")
    print(f"📊 Monitoramento: {MONITOR_CONFIG['performance_logging']}")
    print("="*60)
    
    # Validar configurações
    erros = validar_configuracoes()
    if erros:
        print("⚠️  AVISOS:")
        for erro in erros:
            print(f"   {erro}")
    else:
        print("✅ Configurações validadas com sucesso!")

if __name__ == "__main__":
    imprimir_configuracoes() 