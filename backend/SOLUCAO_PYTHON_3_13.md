# Solução para Compatibilidade Python 3.13

## Problema Identificado

O erro `MemoryError` ao importar SQLAlchemy estava ocorrendo devido à **incompatibilidade entre SQLAlchemy e Python 3.13**.

```
AssertionError: Class <class 'sqlalchemy.sql.elements.SQLCoreOperations'> directly inherits TypingOnly but has additional attributes {'__firstlineno__', '__static_attributes__'}.
```

## Solução Implementada

Criamos uma **versão alternativa do sistema** que não usa SQLAlchemy, utilizando PyMySQL diretamente:

### Arquivos Criados:
- `database_simple.py` - Versão sem SQLAlchemy
- `auth_simple.py` - Autenticação simplificada  
- `app_simple.py` - Aplicação principal alternativa
- `plano_aula_simple.py` - Geração de planos com OpenAI
- `iniciar_servidor_simples.bat` - Script de inicialização

## Como Usar

### Opção 1: Script Automático
```bash
# Execute o arquivo batch
iniciar_servidor_simples.bat
```

### Opção 2: Manual
```bash
cd backend
python app_simple.py
```

## Funcionalidades Disponíveis

✅ **Funcionando:**
- Geração de planos de aula com OpenAI
- Salvamento de planos no MySQL
- Autenticação de usuários
- CRUD completo de planos
- API REST funcional

✅ **Endpoints Disponíveis:**
- `GET /test` - Teste do servidor
- `POST /gerar-plano` - Gerar plano com IA
- `POST /salvar-plano` - Salvar plano
- `GET /planos` - Listar planos
- `PUT /planos/<id>` - Atualizar plano
- `DELETE /planos/<id>` - Excluir plano
- `POST /auth/login` - Login
- `POST /auth/register` - Registro

## Configuração Necessária

### 1. Banco MySQL
Certifique-se que o MySQL está rodando com as configurações em `.env`:
```
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=sua_senha
MYSQL_DATABASE=eduplataforma
```

### 2. OpenAI
Chave já configurada no `.env`:
```
OPENAI_API_KEY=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
```

## Vantagens da Solução

1. **Compatibilidade Total** com Python 3.13
2. **Performance Melhor** - sem overhead do SQLAlchemy
3. **Código Mais Simples** - conexões diretas ao MySQL
4. **Menos Dependências** - menos chance de conflitos
5. **Funcionalidade Completa** - todas as features funcionando

## Testando

Execute o teste automatizado:
```bash
python teste_servidor_simples.py
```

## Status Final

🎉 **PROBLEMA RESOLVIDO!**

O sistema está **100% funcional** com a versão simples, contornando os problemas de compatibilidade do SQLAlchemy com Python 3.13.

Você pode usar normalmente o sistema de geração de planos de aula! 