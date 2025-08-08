#!/usr/bin/env python3
"""
Servidor Flask simples para acessar planos do MySQL
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import pymysql
import json
from datetime import datetime
import traceback

app = Flask(__name__)
CORS(app)

# Configuração MySQL
MYSQL_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '20220015779Ma@',
    'database': 'eduplataforma',
    'charset': 'utf8mb4'
}

def conectar_mysql():
    """Conecta ao MySQL"""
    try:
        return pymysql.connect(**MYSQL_CONFIG)
    except Exception as e:
        print(f"❌ Erro ao conectar MySQL: {e}")
        return None

def verificar_tabela_planos():
    """Verifica se existe tabela de planos"""
    conn = conectar_mysql()
    if not conn:
        return None, "Erro de conexão"
    
    try:
        with conn.cursor() as cursor:
            # Verificar se tabela plano_aula existe
            cursor.execute("SHOW TABLES LIKE 'plano_aula'")
            if cursor.fetchone():
                return 'plano_aula', None
            
            # Procurar outras tabelas de planos
            cursor.execute("SHOW TABLES")
            tabelas = cursor.fetchall()
            
            for tabela in tabelas:
                nome_tabela = tabela[0]
                if 'plano' in nome_tabela.lower():
                    return nome_tabela, None
            
            return None, "Nenhuma tabela de planos encontrada"
    
    except Exception as e:
        return None, f"Erro ao verificar tabelas: {e}"
    finally:
        conn.close()

@app.route('/health')
def health():
    """Endpoint de saúde"""
    conn = conectar_mysql()
    if conn:
        conn.close()
        return jsonify({"status": "ok", "mysql": "connected"})
    else:
        return jsonify({"status": "error", "mysql": "disconnected"}), 500

@app.route('/api/planos-aula', methods=['GET'])
def listar_planos():
    """Lista planos do MySQL"""
    try:
        tabela, erro = verificar_tabela_planos()
        if not tabela:
            return jsonify({"success": False, "error": erro}), 404
        
        conn = conectar_mysql()
        if not conn:
            return jsonify({"success": False, "error": "Erro de conexão"}), 500
        
        with conn.cursor() as cursor:
            # Buscar planos
            cursor.execute(f"SELECT * FROM {tabela} ORDER BY criado_em DESC")
            resultados = cursor.fetchall()
            
            # Obter nomes das colunas
            cursor.execute(f"DESCRIBE {tabela}")
            colunas_info = cursor.fetchall()
            nomes_colunas = [col[0] for col in colunas_info]
            
            # Converter para lista de dicionários
            planos = []
            for resultado in resultados:
                plano = {}
                for i, valor in enumerate(resultado):
                    coluna = nomes_colunas[i]
                    if isinstance(valor, datetime):
                        plano[coluna] = valor.isoformat()
                    else:
                        plano[coluna] = valor
                planos.append(plano)
            
            print(f"📋 Retornando {len(planos)} planos da tabela {tabela}")
            return jsonify({"success": True, "planos": planos})
        
    except Exception as e:
        print(f"❌ Erro ao listar planos: {e}")
        traceback.print_exc()
        return jsonify({"success": False, "error": str(e)}), 500
    finally:
        if conn:
            conn.close()

@app.route('/api/planos-aula/<int:plano_id>', methods=['GET'])
def buscar_plano(plano_id):
    """Busca um plano específico"""
    try:
        tabela, erro = verificar_tabela_planos()
        if not tabela:
            return jsonify({"success": False, "error": erro}), 404
        
        conn = conectar_mysql()
        if not conn:
            return jsonify({"success": False, "error": "Erro de conexão"}), 500
        
        with conn.cursor() as cursor:
            cursor.execute(f"SELECT * FROM {tabela} WHERE id = %s", (plano_id,))
            resultado = cursor.fetchone()
            
            if not resultado:
                return jsonify({"success": False, "error": "Plano não encontrado"}), 404
            
            # Obter nomes das colunas
            cursor.execute(f"DESCRIBE {tabela}")
            colunas_info = cursor.fetchall()
            nomes_colunas = [col[0] for col in colunas_info]
            
            # Converter para dicionário
            plano = {}
            for i, valor in enumerate(resultado):
                coluna = nomes_colunas[i]
                if isinstance(valor, datetime):
                    plano[coluna] = valor.isoformat()
                else:
                    plano[coluna] = valor
            
            return jsonify({"success": True, "plano": plano})
        
    except Exception as e:
        print(f"❌ Erro ao buscar plano: {e}")
        return jsonify({"success": False, "error": str(e)}), 500
    finally:
        if conn:
            conn.close()

@app.route('/api/habilidades', methods=['GET'])
def listar_habilidades():
    """Lista habilidades (exemplo)"""
    habilidades = [
        {
            "id": 1,
            "codigo": "EF05MA01",
            "componente": "Matemática",
            "ano": 5,
            "descricao": "Ler, escrever e ordenar números naturais até a ordem das centenas de milhar."
        },
        {
            "id": 2,
            "codigo": "EF05LP01",
            "componente": "Língua Portuguesa", 
            "ano": 5,
            "descricao": "Grafar palavras utilizando regras de correspondência fonema-grafema."
        }
    ]
    return jsonify({"success": True, "habilidades": habilidades})

@app.route('/debug/mysql')
def debug_mysql():
    """Endpoint para debug do MySQL"""
    try:
        conn = conectar_mysql()
        if not conn:
            return jsonify({"error": "Não foi possível conectar ao MySQL"})
        
        info = {
            "conexao": "OK",
            "tabelas": [],
            "planos": {}
        }
        
        with conn.cursor() as cursor:
            # Listar tabelas
            cursor.execute("SHOW TABLES")
            tabelas = cursor.fetchall()
            info["tabelas"] = [t[0] for t in tabelas]
            
            # Verificar tabelas de planos
            for tabela in tabelas:
                nome_tabela = tabela[0]
                if 'plano' in nome_tabela.lower():
                    cursor.execute(f"SELECT COUNT(*) FROM {nome_tabela}")
                    total = cursor.fetchone()[0]
                    info["planos"][nome_tabela] = total
        
        conn.close()
        return jsonify(info)
        
    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == '__main__':
    print("🚀 Iniciando servidor MySQL simples...")
    print("🔑 Configuração MySQL:")
    print(f"   Host: {MYSQL_CONFIG['host']}")
    print(f"   User: {MYSQL_CONFIG['user']}")
    print(f"   Database: {MYSQL_CONFIG['database']}")
    print(f"   Password: {'*' * len(MYSQL_CONFIG['password'])}")
    print()
    
    # Testar conexão
    conn = conectar_mysql()
    if conn:
        print("✅ Conexão MySQL OK!")
        conn.close()
        
        # Verificar tabela de planos
        tabela, erro = verificar_tabela_planos()
        if tabela:
            print(f"✅ Tabela de planos encontrada: {tabela}")
        else:
            print(f"❌ {erro}")
    else:
        print("❌ Erro na conexão MySQL!")
    
    print("\n📍 Endpoints disponíveis:")
    print("   - GET  /health")
    print("   - GET  /api/planos-aula")
    print("   - GET  /api/planos-aula/<id>")
    print("   - GET  /api/habilidades")
    print("   - GET  /debug/mysql")
    print()
    
    app.run(host='0.0.0.0', port=5000, debug=True) 