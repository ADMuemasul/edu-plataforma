# Configuração do WhatsApp Business API

## 📋 Pré-requisitos

1. **Conta no Facebook Developer Console**
   - Acesse: https://developers.facebook.com/
   - Crie uma conta ou faça login

2. **Aplicativo WhatsApp Business**
   - Crie um novo aplicativo no Facebook Developer Console
   - Adicione o produto "WhatsApp" ao seu aplicativo

## 🔧 Configuração

### 1. Obter Credenciais

1. **Phone Number ID**:
   - No seu aplicativo, vá para "WhatsApp" > "Getting Started"
   - Copie o "Phone number ID"

2. **Access Token**:
   - Vá para "WhatsApp" > "API Setup"
   - Copie o "Access Token"

3. **Verify Token**:
   - Crie uma string segura (pode ser qualquer coisa)
   - Exemplo: `edu_plataforma_2024_secure_token`

### 2. Configurar Variáveis de Ambiente

Crie um arquivo `.env` na pasta `backend/` com o seguinte conteúdo:

```env
# Configurações do WhatsApp Business API
WHATSAPP_PHONE_NUMBER_ID=seu_phone_number_id_aqui
WHATSAPP_ACCESS_TOKEN=seu_access_token_aqui
WHATSAPP_VERIFY_TOKEN=seu_verify_token_aqui

# Configurações de notificação
WHATSAPP_ENABLE_NOTIFICATIONS=true
WHATSAPP_ENABLE_DAILY_SUMMARY=true
WHATSAPP_ENABLE_DEADLINE_REMINDERS=true

# Dias antes do deadline para enviar lembretes
WHATSAPP_DEADLINE_REMINDER_DAYS=3
```

### 3. Configurar Webhook (Opcional)

Para receber confirmações de entrega das mensagens:

1. No Facebook Developer Console, vá para "WhatsApp" > "Configuration"
2. Configure o Webhook URL: `https://seu-dominio.com/webhook/whatsapp`
3. Verify Token: use o mesmo valor configurado no .env

## 🧪 Teste

### 1. Teste Manual

Execute o script de teste:

```bash
cd backend
python -c "
from whatsapp_notifications import whatsapp_notifier
result = whatsapp_notifier.send_message('(11) 99999-9999', 'Teste do sistema EDU Plataforma')
print('Sucesso!' if result else 'Falha!')
"
```

### 2. Teste de Notificação de Tarefa

1. Acesse o sistema
2. Vá para "Gestão de Atividades"
3. Crie uma nova atividade e atribua para um usuário com WhatsApp cadastrado
4. Verifique se a notificação foi enviada

## 📱 Tipos de Notificação

### 1. Nova Atividade Atribuída
- Enviada quando uma atividade é criada e atribuída a um usuário
- Inclui: título, prioridade, descrição, prazo

### 2. Atualização de Status
- Enviada quando o status de uma atividade é alterado
- Inclui: título, novo status, data/hora da atualização

### 3. Lembrete de Deadline
- Enviada automaticamente para atividades próximas do prazo
- Configurável (padrão: 3 dias antes)

### 4. Resumo Diário
- Enviado diariamente para todos os usuários com WhatsApp
- Inclui: contagem de tarefas por status, tarefas vencidas

## ⚙️ Configurações Avançadas

### Desabilitar Notificações

Para desabilitar temporariamente as notificações:

```env
WHATSAPP_ENABLE_NOTIFICATIONS=false
```

### Configurar Lembretes

Para alterar quantos dias antes do deadline enviar lembretes:

```env
WHATSAPP_DEADLINE_REMINDER_DAYS=5
```

### Agendar Lembretes

Para executar lembretes automaticamente, configure um cron job:

```bash
# Executar a cada hora
0 * * * * cd /caminho/para/edu-plataforma/backend && python deadline_reminder.py

# Executar diariamente às 8h
0 8 * * * cd /caminho/para/edu-plataforma/backend && python deadline_reminder.py
```

## 🔍 Troubleshooting

### Erro: "WhatsApp Business API não está configurada"
- Verifique se o arquivo `.env` existe e está configurado corretamente
- Confirme se as credenciais estão corretas

### Erro: "Número de telefone inválido"
- Verifique se o número está no formato correto: (DDD) 99999-9999
- Certifique-se de que o número está cadastrado no sistema

### Erro: "Falha ao enviar mensagem"
- Verifique se as credenciais da API estão corretas
- Confirme se o número de telefone está aprovado para receber mensagens
- Verifique os logs do Facebook Developer Console

## 📞 Suporte

Para problemas com a API do WhatsApp Business:
- Documentação oficial: https://developers.facebook.com/docs/whatsapp
- Suporte: https://developers.facebook.com/support/ 