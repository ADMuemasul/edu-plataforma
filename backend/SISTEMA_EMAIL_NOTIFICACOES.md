# 📧 Sistema de Notificações por Email - EDU Plataforma

## 🎯 Visão Geral

O sistema de notificações por email foi implementado para enviar alertas automáticos quando atividades são criadas ou atualizadas no Kanban. Isso garante que os usuários sejam notificados imediatamente sobre suas responsabilidades.

## ✨ Funcionalidades

### 📨 Tipos de Notificação

1. **🎯 Nova Atividade Atribuída**
   - Enviado quando uma atividade é criada com responsável
   - Enviado quando uma atividade é atribuída a um usuário
   - Contém: título, descrição, prazo, prioridade, criador

2. **🔄 Status Atualizado**
   - Enviado quando o status de uma atividade é alterado
   - Mostra: status anterior → novo status
   - Notifica sobre progresso da atividade

### 🎨 Design dos Emails

- **Layout responsivo** - Funciona em desktop e mobile
- **Design moderno** - Cores e estilos da EDU Plataforma
- **Informações completas** - Todos os detalhes da atividade
- **Call-to-action** - Link para acessar a plataforma

## ⚙️ Configuração

### 🔧 Pré-requisitos

1. **Conta Gmail** para envio
2. **Configuração de segurança** do Google:
   - Opção A: Ativar "Acesso a app menos seguro"
   - Opção B: Usar "Senha de App" (recomendado)

### 📝 Configuração Automática

```bash
# No diretório backend
python configurar_email.py
```

Siga as instruções do script para:
1. Inserir email do remetente
2. Inserir senha (normal ou senha de app)
3. Testar configuração
4. Salvar em arquivo .env

### 🔐 Configuração Manual

Crie um arquivo `.env` no diretório `backend/`:

```env
# Configurações de Email para EDU Plataforma
EMAIL_SENDER=seu-email@gmail.com
EMAIL_PASSWORD=sua-senha-ou-senha-de-app
```

## 🧪 Teste do Sistema

### Teste de Configuração
```bash
python configurar_email.py
# Opção 2: Testar notificação
```

### Teste Manual
```python
from email_notifications import email_notifier

# Testar configuração
email_notifier.test_email_configuration()

# Enviar email de teste
email_notifier.send_task_assignment_email(task_id, user_id)
```

## 📊 Integração com Kanban

### 🎯 Pontos de Integração

1. **Criação de Atividade** (`criar_tarefa`)
   - Verifica se há responsável atribuído
   - Envia email automaticamente

2. **Atribuição de Atividade** (`atribuir_tarefa`)
   - Envia email quando atividade é atribuída
   - Notifica o novo responsável

3. **Atualização de Status** (`atualizar_status_minha_tarefa`)
   - Envia email sobre mudança de status
   - Notifica sobre progresso

### 🔄 Fluxo de Notificação

```
Usuário cria atividade → Sistema verifica responsável → Envia email
Usuário atribui atividade → Sistema notifica responsável → Envia email  
Usuário atualiza status → Sistema notifica mudança → Envia email
```

## 🛡️ Tratamento de Erros

### ⚠️ Cenários de Falha

1. **Email não configurado**
   - Sistema continua funcionando
   - Log de aviso no console
   - Não interrompe operações

2. **Erro de envio**
   - Log de erro detalhado
   - Não afeta criação/atualização
   - Sistema continua operacional

3. **Usuário não encontrado**
   - Verificação antes do envio
   - Log de erro específico
   - Continua operação

### 📝 Logs do Sistema

```
✅ Email enviado com sucesso para usuario@email.com - Atividade: Título da Atividade
⚠️ Erro ao enviar email de notificação: [detalhes do erro]
❌ Tarefa 123 ou usuário 456 não encontrado
```

## 🎨 Personalização

### 📧 Templates de Email

Os templates estão em `email_notifications.py`:

- **`send_task_assignment_email`** - Nova atividade
- **`send_task_update_email`** - Atualização de status

### 🎨 Estilos CSS

Os emails usam CSS inline para:
- Layout responsivo
- Cores da marca
- Tipografia consistente
- Elementos visuais

### 🔧 Configurações

```python
# Servidor SMTP
smtp_server = "smtp.gmail.com"
smtp_port = 587

# Remetente
sender_email = os.getenv('EMAIL_SENDER', 'eduplataforma@gmail.com')
sender_password = os.getenv('EMAIL_PASSWORD', '')
```

## 📈 Monitoramento

### 📊 Métricas

- Emails enviados com sucesso
- Falhas de envio
- Usuários notificados
- Tempo de entrega

### 🔍 Logs

Todos os envios são logados no console:
- ✅ Sucessos
- ❌ Erros
- ⚠️ Avisos

## 🚀 Próximos Passos

### 🔮 Melhorias Futuras

1. **Fila de Emails**
   - Processamento assíncrono
   - Retry automático
   - Monitoramento avançado

2. **Templates Dinâmicos**
   - Personalização por usuário
   - Múltiplos idiomas
   - Configuração via admin

3. **Notificações Push**
   - Integração com navegador
   - Notificações em tempo real
   - Preferências do usuário

4. **Relatórios**
   - Dashboard de notificações
   - Estatísticas de envio
   - Análise de engajamento

## 🆘 Suporte

### ❓ Problemas Comuns

1. **"Acesso negado"**
   - Verificar configuração de segurança do Gmail
   - Usar senha de app em vez de senha normal

2. **"Email não enviado"**
   - Verificar credenciais no .env
   - Testar configuração com script

3. **"Usuário não encontrado"**
   - Verificar se usuário existe no banco
   - Confirmar email está correto

### 📞 Contato

Para suporte técnico:
- Verificar logs do console
- Testar com script de configuração
- Verificar arquivo .env

---

**🎓 EDU PLATAFORMA** - Sistema Educacional Inteligente 