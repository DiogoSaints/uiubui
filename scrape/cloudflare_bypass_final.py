"""
Script para bypass do Cloudflare no Reclame Aqui
Usando Pydoll conectando a Chrome em modo debug (com seu perfil)
"""

import asyncio
from pydoll.browser.chromium import Chrome
from pydoll.browser.options import ChromiumOptions

# Credenciais
LOGIN_URL = "https://www.reclameaqui.com.br/area-da-empresa/"
EMAIL = "sac10@bbbaterias@bbdi.com.br"
SENHA = "Simonesac1903"

async def main():
    print("🚀 Iniciando bypass automático do Cloudflare com Pydoll...")
    print("")
    print("⚠️  INSTRUÇÕES:")
    print("1. Abra um terminal NOVO")
    print("2. Execute este comando:")
    print('   "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe" --remote-debugging-port=9222')
    print("3. Aguarde o Chrome abrir")
    print("4. Volte aqui e pressione ENTER")
    print("")
    input("Pressione ENTER quando o Chrome estiver aberto...")
    
    try:
        # Configurar opções para conectar ao Chrome remoto
        options = ChromiumOptions()
        options.set_argument('--remote-debugging-port=9222')
        
        print("🔌 Conectando ao Chrome aberto...")
        async with Chrome.connect('127.0.0.1:9222') as browser:
            # Pegar a aba ativa ou criar nova
            tabs = await browser.list_tabs()
            if tabs:
                tab = tabs[0]
                print(f"✅ Conectado à aba existente")
            else:
                tab = await browser.start()
                print("✅ Nova aba criada")
            
            print(f"📍 Navegando para: {LOGIN_URL}")
            print("🛡️  Bypass automático do Cloudflare ativado!")
            
            # Context manager que faz bypass automático do Cloudflare  
            async with tab.expect_and_bypass_cloudflare_captcha():
                await tab.go_to(LOGIN_URL)
            
            print("✅ Página carregada! Cloudflare bypassed!")
            await asyncio.sleep(2)
            
            # Tirar screenshot inicial
            await tab.save_screenshot('screenshot_inicial.png')
            print("📸 Screenshot inicial salvo")
            
            # Procurar e preencher campo de email
            print("🔍 Procurando campo de email...")
            email_selectors = [
                'input[type="email"]',
                'input[name="email"]',
                '#email',
            ]
            
            email_field = None
            for selector in email_selectors:
                try:
                    email_field = await tab.find(selector=selector, timeout=3)
                    if email_field:
                        print(f"✅ Campo de email encontrado: {selector}")
                        break
                except:
                    continue
            
            if not email_field:
                print("❌ Campo de email não encontrado!")
                await tab.save_screenshot('erro_sem_email.png')
                print("💾 Screenshot salvo: erro_sem_email.png")
                print("\n⚠️  O Chrome continuará aberto para análise.")
                input("Pressione ENTER para sair...")
                return
            
            # Preencher email
            print(f"✍️  Preenchendo email: {EMAIL}")
            await email_field.type(EMAIL)
            await asyncio.sleep(1)
            
            # Procurar campo de senha
            print("🔍 Procurando campo de senha...")
            password_selectors = [
                'input[type="password"]',
                'input[name="password"]',
                '#password',
                '#senha',
            ]
            
            password_field = None
            for selector in password_selectors:
                try:
                    password_field = await tab.find(selector=selector, timeout=3)
                    if password_field:
                        print(f"✅ Campo de senha encontrado: {selector}")
                        break
                except:
                    continue
            
            if not password_field:
                print("❌ Campo de senha não encontrado!")
                await tab.save_screenshot('erro_sem_senha.png')
                print("💾 Screenshot salvo: erro_sem_senha.png")
                print("\n⚠️  O Chrome continuará aberto para análise.")
                input("Pressione ENTER para sair...")
                return
            
            # Preencher senha
            print("✍️  Preenchendo senha...")
            await password_field.type(SENHA)
            await asyncio.sleep(1)
            
            # Procurar botão de login
            print("🔍 Procurando botão de login...")
            button_selectors = [
                'button[type="submit"]',
                'input[type="submit"]',
                'button:has-text("Entrar")',
                'button:has-text("Login")',
            ]
            
            login_button = None
            for selector in button_selectors:
                try:
                    login_button = await tab.find(selector=selector, timeout=3)
                    if login_button:
                        print(f"✅ Botão encontrado: {selector}")
                        break
                except:
                    continue
            
            if not login_button:
                print("❌ Botão de login não encontrado!")
                await tab.save_screenshot('erro_sem_botao.png')
                print("💾 Screenshot salvo: erro_sem_botao.png")
                print("\n⚠️  O Chrome continuará aberto para análise.")
                input("Pressione ENTER para sair...")
                return
            
            # Screenshot antes do login
            await tab.save_screenshot('antes_login.png')
            print("📸 Screenshot antes do login salvo")
            
            # Clicar no botão
            print("🖱️  Clicando no botão de login...")
            await login_button.click()
            
            # Aguardar processamento
            print("⏳ Aguardando processamento...")
            await asyncio.sleep(5)
            
            # Verificar URL e resultado
            current_url = await tab.url
            print(f"📍 URL atual: {current_url}")
            
            # Screenshot final
            await tab.save_screenshot('resultado_login.png')
            print("📸 Screenshot final salvo")
            
            # Verificar sucesso
            if 'area-da-empresa' in current_url and 'login' not in current_url.lower():
                print("\n" + "="*50)
                print("🎉 LOGIN BEM-SUCEDIDO!")
                print("✅ BYPASS DO CLOUDFLARE FUNCIONOU!")
                print("="*50 + "\n")
            else:
                print("\n⚠️  Login pode não ter funcionado. Verifique screenshots.")
            
            # Aguardar visualização
            print("\n⚠️  O Chrome continuará aberto.")
            print("Pressione ENTER para encerrar o script...")
            input()
            
    except Exception as e:
        print(f"\n❌ ERRO: {str(e)}")
        import traceback
        traceback.print_exc()
        print("\nPressione ENTER para sair...")
        input()
    
    print("✅ Teste concluído!")
    print("⚠️  O Chrome continuará aberto. Feche manualmente se quiser.")

if __name__ == "__main__":
    asyncio.run(main())
