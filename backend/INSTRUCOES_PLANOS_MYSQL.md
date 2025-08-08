# 🔧 INSTRUÇÕES: Corrigir Planos não Visíveis na Tela

## 📋 Problema Identificado

Os planos estão sendo salvos corretamente no MySQL, mas não aparecem na tela `plano-aula.html` porque:

1. **Servidor Incorreto**: O frontend está fazendo requisições para `http://localhost:5000/api/planos-aula`
2. **Servidor Principal**: O servidor principal Flask pode não ter os endpoints corretos configurados
3. **Banco de Dados**: O servidor pode estar usando SQLite em vez do MySQL

## ✅ SOLUÇÃO 1: Usar Servidor MySQL Simples (RECOMENDADO)

### Passo 1: Verificar se os planos estão no MySQL
```bash
# Execute no diretório backend:
python verificar_conexao_avancada.py
```

### Passo 2: Iniciar o servidor MySQL
```bash
# Execute no diretório backend:
python servidor_mysql_simples.py
```

**OU use o arquivo batch:**
```bash
# Clique duas vezes no arquivo:
iniciar_servidor_mysql.bat
```

### Passo 3: Testar no navegador
1. Acesse: `http://localhost:5000/debug/mysql`
2. Verifique se mostra os planos salvos
3. Acesse: `http://localhost:5000/api/planos-aula`
4. Deve retornar JSON com os planos

### Passo 4: Testar a tela de planos
1. Acesse: `http://localhost:5000/plano-aula.html` (se estático)
2. **OU** configure o servidor principal para usar MySQL

---

## ✅ SOLUÇÃO 2: Configurar Servidor Principal para MySQL

### Passo 1: Modificar configuração do servidor principal
No arquivo `backend/app.py` ou `backend/servidor.py`, adicione:

```python
import os
import urllib.parse

# Configurar MySQL
os.environ['MYSQL_HOST'] = 'localhost'
os.environ['MYSQL_USER'] = 'root'
os.environ['MYSQL_PASSWORD'] = '20220015779Ma@'
os.environ['MYSQL_DB'] = 'eduplataforma'

# Configurar Flask para usar MySQL
host = os.environ.get('MYSQL_HOST', 'localhost')
user = os.environ.get('MYSQL_USER', 'root')
password = os.environ.get('MYSQL_PASSWORD', '')
database = os.environ.get('MYSQL_DB', 'eduplataforma')

password_encoded = urllib.parse.quote_plus(password)
app.config['SQLALCHEMY_DATABASE_URI'] = f'mysql+pymysql://{user}:{password_encoded}@{host}/{database}?charset=utf8mb4'
```

### Passo 2: Verificar se o modelo PlanoAula existe
Certifique-se de que existe a classe `PlanoAula` no arquivo `database.py`:

```python
class PlanoAula(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    conteudo = db.Column(db.Text, nullable=False)
    componente = db.Column(db.String(50), nullable=True)
    ano = db.Column(db.Integer, nullable=True)
    criado_em = db.Column(db.DateTime, server_default=db.func.now())
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
```

---

## 🔍 DIAGNÓSTICO: Verificar o Problema

### Teste 1: Verificar conexão MySQL
```bash
python verificar_conexao_avancada.py
```

**Resultado esperado:**
```
✅ CONEXÃO MYSQL OK! Total de planos: X
📋 Últimos X planos salvos:
ID: 1 | Título: Plano de Aula - EF05MA01...
```

### Teste 2: Verificar servidor atual
```bash
# Verificar qual servidor está rodando
netstat -an | findstr ":5000"
```

### Teste 3: Testar endpoint diretamente
No navegador ou Postman:
```
GET http://localhost:5000/api/planos-aula
```

**Resultado esperado:**
```json
{
  "success": true,
  "planos": [
    {
      "id": 1,
      "titulo": "Plano de Aula - EF05MA01",
      "conteudo": "...",
      "componente": "Matemática",
      "ano": 5,
      "criado_em": "2024-01-01T10:00:00"
    }
  ]
}
```

---

## 🚨 PROBLEMAS COMUNS

### Problema 1: Erro de conexão MySQL
**Sintoma:** `pymysql.err.OperationalError: (1045, "Access denied")`

**Solução:**
1. Verificar se MySQL está rodando
2. Verificar senha: `20220015779Ma@`
3. Testar conexão manual

### Problema 2: Tabela não encontrada
**Sintoma:** `Table 'eduplataforma.plano_aula' doesn't exist`

**Solução:**
1. Verificar nome da tabela no MySQL
2. Pode ser que a tabela tenha nome diferente
3. Executar: `SHOW TABLES LIKE '%plano%'`

### Problema 3: Servidor não inicia
**Sintoma:** Erro ao executar `python servidor_mysql_simples.py`

**Solução:**
1. Instalar dependências: `pip install flask flask-cors pymysql`
2. Verificar se Python está no PATH
3. Executar no diretório correto (`backend/`)

---

## 📝 CHECKLIST FINAL

- [ ] MySQL está rodando
- [ ] Senha `20220015779Ma@` está correta
- [ ] Planos existem no banco (verificado com script)
- [ ] Servidor está rodando na porta 5000
- [ ] Endpoint `/api/planos-aula` retorna JSON válido
- [ ] Frontend está acessando o servidor correto
- [ ] Não há erro de CORS

---

## 🆘 SE NADA FUNCIONAR

1. **Pare todos os servidores** que estão rodando
2. **Execute o servidor MySQL simples:**
   ```bash
   cd backend
   python servidor_mysql_simples.py
   ```
3. **Teste o endpoint de debug:**
   ```
   http://localhost:5000/debug/mysql
   ```
4. **Se mostrar os planos**, o problema está no servidor principal
5. **Se não mostrar os planos**, o problema está no MySQL

---

## 📞 PRÓXIMOS PASSOS

1. Execute o **servidor MySQL simples** primeiro
2. Teste se os planos aparecem
3. Se funcionar, configure o servidor principal
4. Se não funcionar, verifique a conexão MySQL

**Arquivo para executar:** `backend/iniciar_servidor_mysql.bat` 