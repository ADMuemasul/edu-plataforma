# 🔐 Guia para Configurar Senha de App do Gmail

## ❌ Problema Identificado

O Google bloqueou o "Acesso a app menos seguro" por questões de segurança. Para usar o sistema de notificações por email, você precisa configurar uma **Senha de App**.

## ✅ Solução: Senha de App

### 📋 Passo a Passo

#### 1. **Acessar Configurações do Google**
- Vá para: https://myaccount.google.com/
- Faça login com: `suport.newplataforma@gmail.com`

#### 2. **Ativar Verificação em Duas Etapas**
- Clique em **"Segurança"**
- Procure por **"Verificação em duas etapas"**
- Clique em **"Ativar"**
- Siga as instruções para configurar

#### 3. **Gerar Senha de App**
- Na seção **"Segurança"**
- Procure por **"Senhas de app"**
- Clique em **"Senhas de app"**
- Selecione **"Outro (nome personalizado)"**
- Digite: `EDU Plataforma`
- Clique em **"Gerar"**

#### 4. **Copiar a Senha**
- O Google gerará uma senha de **16 caracteres**
- Exemplo: `abcd efgh ijkl mnop`
- **Copie esta senha** (sem espaços)

#### 5. **Atualizar Configuração**
- Substitua a senha atual pela senha de app
- A senha de app é mais segura e sempre funciona

## 🔧 Atualizar no Sistema

### Opção 1: Atualizar Diretamente no Código
```python
# No arquivo: backend/email_notifications.py
self.sender_password = os.getenv('EMAIL_PASSWORD', 'SUA_SENHA_DE_APP_AQUI')
```

### Opção 2: Usar Variável de Ambiente
```bash
# Criar arquivo .env no backend/
EMAIL_SENDER=suport.newplataforma@gmail.com
EMAIL_PASSWORD=SUA_SENHA_DE_APP_AQUI
```

## 🧪 Testar Novamente

Após configurar a senha de app:

```bash
cd backend
python testar_email.py
```

## 📧 Exemplo de Senha de App

A senha de app se parece com isso:
```
abcd efgh ijkl mnop
```

**Importante:** Remova os espaços ao usar no sistema!

## 🛡️ Segurança

- ✅ **Senha de App** é mais segura
- ✅ **Funciona sempre** (não é bloqueada)
- ✅ **Pode ser revogada** a qualquer momento
- ✅ **Específica para o app** (não afeta login normal)

## ❓ Problemas Comuns

### "Verificação em duas etapas não aparece"
- Verifique se está logado no Google correto
- Tente acessar diretamente: https://myaccount.google.com/security

### "Senhas de app não aparece"
- Verifique se a verificação em duas etapas está ativada
- Pode demorar alguns minutos para aparecer

### "Senha de app não funciona"
- Verifique se copiou corretamente (16 caracteres)
- Remova espaços se houver
- Gere uma nova senha se necessário

## 🎯 Próximos Passos

1. **Configure a verificação em duas etapas**
2. **Gere a senha de app**
3. **Atualize a configuração no sistema**
4. **Teste o envio de email**
5. **Sistema funcionará automaticamente!**

---

**🎓 EDU PLATAFORMA** - Sistema Educacional Inteligente 