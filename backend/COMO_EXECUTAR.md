# Como Executar o Servidor EDU-PLATAFORMA

## 🚀 Opções para Iniciar o Servidor

### Opção 1: Script Python (Recomendado)
```bash
cd backend
python servidor.py
```

### Opção 2: Arquivo Batch (Windows)
```bash
cd backend
iniciar_servidor.bat
```

### Opção 3: Script com Configuração MySQL
```bash
cd backend
python run_with_mysql.py
```

## 🔑 Dados de Acesso

- **URL:** http://localhost:5000
- **Email:** mateus@admin
- **Senha:** 123123

## ⚠️ Problemas Comuns

### Erro: "Access denied for user 'root'@'localhost'"
- **Causa:** Variáveis de ambiente MySQL não configuradas
- **Solução:** Use um dos scripts acima que configuram automaticamente

### Erro: "Coluna desconhecida 'habilidade.etapa'"
- **Causa:** Estrutura do banco desatualizada
- **Solução:** Já foi corrigido automaticamente

### Erro: "No such file or directory"
- **Causa:** Executando do diretório errado
- **Solução:** Certifique-se de estar no diretório `backend`

## 📋 Pré-requisitos

1. ✅ MySQL rodando (XAMPP/WAMP)
2. ✅ Python 3.x instalado
3. ✅ Dependências instaladas (`pip install -r requirements.txt`)
4. ✅ Banco `eduplataforma` criado
5. ✅ Usuário criado no sistema

## 🎯 Funcionalidades Disponíveis

- Dashboard
- Cadastro de Escolas
- Cadastro de Turmas
- Cadastro de Alunos
- Geração de Planos de Aula
- Criação de Questões
- Geração de Cadernos de Prova
- Sistema de Habilidades BNCC 