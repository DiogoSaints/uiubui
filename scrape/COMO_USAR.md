# 🚀 Como Usar - Guia Rápido

## Passo 1: Abra o Chrome em modo debug

**Opção A - Usando o arquivo .bat:**
1. Clique duas vezes em `abrir_chrome.bat`

**Opção B - Manualmente:**
1. Abra um terminal (Prompt de Comando ou PowerShell)
2. Cole e execute:
```
"C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222
```

## Passo 2: Execute o script

```bash
python cloudflare_bypass_final.py
```

## ✅ É isso!

O script vai:
1. Conectar ao seu Chrome aberto (com SEU perfil)
2. Fazer bypass automático do Cloudflare
3. Preencher email e senha
4. Fazer login
5. Tirar screenshots de tudo

## 📸 Resultados

Todos os screenshots ficam salvos na pasta atual:
- `screenshot_inicial.png`
- `antes_login.png`  
- `resultado_login.png`

## ❌ Problemas?

**"Erro ao conectar"**
→ Certifique-se que o Chrome foi aberto com o comando acima

**"Browser failed to start"**
→ Feche o Chrome normal e use apenas o modo debug

**"Campo não encontrado"**
→ O Cloudflare pode estar bloqueando. Verifique os screenshots.
