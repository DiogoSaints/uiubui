# Bypass de Cloudflare no Reclame Aqui

Scripts para fazer login no Reclame Aqui com bypass automático de Cloudflare.

## 📋 Instalação

```bash
pip install -r requirements.txt
```

## 🚀 Como Usar

### Opção Recomendada: Pydoll com Chrome Remoto

1. **Abra o Chrome em modo debug**:
   - Clique duas vezes em `abrir_chrome.bat`
   - OU abra um terminal e execute:
   ```
   "C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222
   ```

2. **Execute o script**:
   ```bash
   python cloudflare_bypass_final.py
   ```

### Por que usar Chrome em modo debug?

✅ Usa seu perfil do Chrome (cookies, histórico, sessões)  
✅ Bypass automático de Cloudflare Turnstile  
✅ Sem conflitos de perfil  
✅ Navegador fica aberto para debug  

## 📁 Arquivos

- `cloudflare_bypass_final.py` - Script principal com Pydoll + bypass automático
- `cloudflare_bypass_pydoll.py` - Versão alternativa (requer Chrome fechado)
- `cloudflare_bypass.py` - Versão com Selenium (sem bypass automático)
- `abrir_chrome.bat` - Helper para abrir Chrome em modo debug

## 🛡️ Sobre o Bypass

O script usa [Pydoll](https://pydoll.tech/) que tem suporte nativo para:
- Cloudflare Turnstile
- reCAPTCHA v3
- Comportamento humano realista
- Fingerprinting evasion

## ⚙️ Credenciais

As credenciais estão hardcoded nos scripts:
- URL: `https://www.reclameaqui.com.br/area-da-empresa/`
- Email: `sac10@bbbaterias.com.br`
- Senha: `Simonesac1903`

## 📸 Screenshots

O script salva screenshots automaticamente:
- `screenshot_inicial.png` - Página após Cloudflare
- `antes_login.png` - Formulário preenchido
- `resultado_login.png` - Resultado final
- `erro_*.png` - Screenshots em caso de erro
