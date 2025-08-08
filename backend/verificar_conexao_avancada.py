#!/usr/bin/env python
# -*- coding: utf-8 -*-

import pymysql

def testar_conexoes():
    # Usar a senha fornecida pelo usuário
    senha_correta = '20220015779Ma@'
    
    configs = [
        # Config 1: localhost com senha correta
        {
            'host': 'localhost',
            'user': 'root',
            'password': senha_correta,
            'database': 'eduplataforma',
            'charset': 'utf8mb4'
        },
        # Config 2: 127.0.0.1 com senha correta
        {
            'host': '127.0.0.1',
            'user': 'root',
            'password': senha_correta,
            'database': 'eduplataforma',
            'charset': 'utf8mb4'
        },
        # Config 3: localhost com porta explícita
        {
            'host': 'localhost',
            'port': 3306,
            'user': 'root',
            'password': senha_correta,
            'database': 'eduplataforma',
            'charset': 'utf8mb4'
        },
        # Config 4: Forçar plugin de autenticação
        {
            'host': 'localhost',
            'user': 'root',
            'password': senha_correta,
            'database': 'eduplataforma',
            'charset': 'utf8mb4',
            'auth_plugin_map': {
                'caching_sha2_password': 'mysql_native_password'
            }
        }
    ]
    
    print("🔍 Testando conexão MySQL com senha fornecida...")
    print("=" * 60)
    
    for i, config in enumerate(configs, 1):
        try:
            print(f"\nConfig {i}: {config['host']}:{config.get('port', 3306)}")
            
            # Tentar conectar
            connection = pymysql.connect(**config)
            print("✅ Conexão estabelecida!")
            
            with connection.cursor() as cursor:
                # Verificar se a tabela existe
                cursor.execute("SHOW TABLES LIKE 'plano_aula'")
                tabela_existe = cursor.fetchone()
                
                if not tabela_existe:
                    print("❌ Tabela 'plano_aula' não encontrada!")
                    
                    # Verificar outras tabelas relacionadas a planos
                    cursor.execute("SHOW TABLES")
                    tabelas = cursor.fetchall()
                    
                    print("📋 Tabelas disponíveis:")
                    for tabela in tabelas:
                        print(f"  - {tabela[0]}")
                    
                    # Procurar tabelas com 'plano' no nome
                    tabelas_plano = [t[0] for t in tabelas if 'plano' in t[0].lower()]
                    
                    if tabelas_plano:
                        print(f"\n🔍 Encontradas tabelas relacionadas a planos: {tabelas_plano}")
                        
                        for nome_tabela in tabelas_plano:
                            try:
                                cursor.execute(f"SELECT COUNT(*) as total FROM {nome_tabela}")
                                result = cursor.fetchone()
                                total = result[0]
                                print(f"   {nome_tabela}: {total} registros")
                                
                                if total > 0:
                                    # Mostrar estrutura
                                    cursor.execute(f"DESCRIBE {nome_tabela}")
                                    colunas = cursor.fetchall()
                                    print(f"   Colunas de {nome_tabela}:")
                                    for col in colunas:
                                        print(f"     - {col[0]} ({col[1]})")
                                    
                                    # Mostrar dados
                                    cursor.execute(f"SELECT * FROM {nome_tabela} LIMIT 3")
                                    dados = cursor.fetchall()
                                    print(f"   Primeiros dados:")
                                    for dado in dados:
                                        print(f"     {dado}")
                                    print()
                            except Exception as e:
                                print(f"   Erro ao verificar {nome_tabela}: {e}")
                    
                    connection.close()
                    continue
                
                # Tabela plano_aula existe
                cursor.execute("SELECT COUNT(*) as total FROM plano_aula")
                result = cursor.fetchone()
                total = result[0]
                
                print(f"✅ TABELA ENCONTRADA! Total de planos: {total}")
                
                if total > 0:
                    # Buscar planos mais recentes
                    cursor.execute("SELECT id, titulo, componente, ano, user_id, criado_em FROM plano_aula ORDER BY criado_em DESC LIMIT 5")
                    planos = cursor.fetchall()
                    
                    print(f"\n📋 Últimos {len(planos)} planos salvos:")
                    for plano in planos:
                        titulo = plano[1][:60] + '...' if len(plano[1]) > 60 else plano[1]
                        print(f"  ID: {plano[0]} | Título: {titulo}")
                        print(f"      Componente: {plano[2]} | Ano: {plano[3]} | User: {plano[4]}")
                        print(f"      Data: {plano[5]}")
                        print()
                else:
                    print("📝 Tabela existe mas não há planos salvos.")
                
                connection.close()
                return config  # Retorna a config que funcionou
                
        except Exception as e:
            print(f"❌ Falha: {str(e)}")
            continue
    
    print("\nNenhuma configuração funcionou!")
    return None

if __name__ == "__main__":
    print("🔍 Verificando planos salvos no MySQL...")
    print("🔑 Usando senha fornecida: 20220015779Ma@")
    
    config_que_funciona = testar_conexoes()
    
    if config_que_funciona:
        print(f"\n🎉 CONEXÃO MYSQL FUNCIONANDO!")
        print("✅ Os planos estão salvos no banco MySQL")
        print("✅ Agora o servidor de teste deve conseguir acessá-los")
    else:
        print("\n❌ Não foi possível conectar ao MySQL")
        print("🔧 Verifique se o MySQL está rodando e a senha está correta") 