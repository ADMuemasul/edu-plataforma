import pymysql
import os
from config import Config

def get_db_connection():
    """Cria uma conexão com o banco MySQL"""
    return pymysql.connect(
        host=Config.MYSQL_HOST,
        user=Config.MYSQL_USER,
        password=Config.MYSQL_PASSWORD,
        database=Config.MYSQL_DATABASE,
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )

def get_user_by_email(email):
    """Busca usuário por email"""
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM usuario WHERE email = %s", (email,))
            return cursor.fetchone()
    finally:
        connection.close()

def create_user(email, password, nome, tipo):
    """Cria um novo usuário"""
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "INSERT INTO usuario (email, senha, nome, tipo) VALUES (%s, %s, %s, %s)",
                (email, password, nome, tipo)
            )
            connection.commit()
            return cursor.lastrowid
    finally:
        connection.close()

def get_user_by_id(user_id):
    """Busca usuário por ID"""
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM usuario WHERE id = %s", (user_id,))
            return cursor.fetchone()
    finally:
        connection.close()

def create_plano_aula(titulo, conteudo, componente, ano, data_criacao, usuario_id):
    """Salva um novo plano de aula"""
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """INSERT INTO plano_aula (titulo, conteudo, componente, ano, data_criacao, usuario_id) 
                   VALUES (%s, %s, %s, %s, %s, %s)""",
                (titulo, conteudo, componente, ano, data_criacao, usuario_id)
            )
            connection.commit()
            return cursor.lastrowid
    finally:
        connection.close()

def get_planos_aula(usuario_id):
    """Busca todos os planos de aula do usuário"""
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM plano_aula WHERE usuario_id = %s ORDER BY data_criacao DESC",
                (usuario_id,)
            )
            return cursor.fetchall()
    finally:
        connection.close()

def get_plano_aula_by_id(plano_id, usuario_id):
    """Busca plano de aula específico"""
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM plano_aula WHERE id = %s AND usuario_id = %s",
                (plano_id, usuario_id)
            )
            return cursor.fetchone()
    finally:
        connection.close()

def update_plano_aula(plano_id, titulo, conteudo, componente, ano, usuario_id):
    """Atualiza um plano de aula existente"""
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """UPDATE plano_aula 
                   SET titulo = %s, conteudo = %s, componente = %s, ano = %s 
                   WHERE id = %s AND usuario_id = %s""",
                (titulo, conteudo, componente, ano, plano_id, usuario_id)
            )
            connection.commit()
            return cursor.rowcount > 0
    finally:
        connection.close()

def delete_plano_aula(plano_id, usuario_id):
    """Exclui um plano de aula"""
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "DELETE FROM plano_aula WHERE id = %s AND usuario_id = %s",
                (plano_id, usuario_id)
            )
            connection.commit()
            return cursor.rowcount > 0
    finally:
        connection.close()

def init_db():
    """Inicializa o banco de dados criando as tabelas necessárias"""
    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            # Criar tabela de usuários
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS usuario (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    email VARCHAR(255) UNIQUE NOT NULL,
                    senha VARCHAR(255) NOT NULL,
                    nome VARCHAR(255) NOT NULL,
                    tipo VARCHAR(50) DEFAULT 'professor',
                    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Criar tabela de planos de aula
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS plano_aula (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    titulo VARCHAR(255) NOT NULL,
                    conteudo LONGTEXT NOT NULL,
                    componente VARCHAR(100),
                    ano VARCHAR(50),
                    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    usuario_id INT,
                    FOREIGN KEY (usuario_id) REFERENCES usuario(id)
                )
            """)
            
            connection.commit()
            print("✅ Tabelas criadas com sucesso!")
    except Exception as e:
        print(f"❌ Erro ao criar tabelas: {e}")
    finally:
        connection.close()

if __name__ == "__main__":
    init_db() 