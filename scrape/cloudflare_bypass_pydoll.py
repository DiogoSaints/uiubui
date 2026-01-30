"""
Script para bypass do Cloudflare no Reclame Aqui
Usando Pydoll com bypass automático de Cloudflare Turnstile
"""

import asyncio
import time
from pydoll.browser.chromium import Chrome
from pydoll.browser.options import ChromiumOptions

# Credenciais
LOGIN_URL = "https://www.reclameaqui.com.br/area-da-empresa/"
EMAIL = "sac10@bbbaterias.com.br"
SENHA = "Simonesac1903"

async def main():
    print("🚀 Iniciando bypass automático do Cloudflare com Pydoll...")
    print("")
    
    # Configurar opções do Chrome
    options = ChromiumOptions()
    
    # IMPORTANTE: Usar seu perfil do Chrome
    user_data_dir = r"C:\Users\diogo\AppData\Local\Google\Chrome\User Data"
    profile_directory = "Default"  # Mude para "Profile 1", "Profile 2" se usar outro perfil
    
    # Configurações de stealth e perfil
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--window-size=1920,1080')
    options.add_argument(f'--user-data-dir={user_data_dir}')
    options.add_argument(f'--profile-directory={profile_directory}')
    
    # Preferências de navegador realistas (importante para o bypass)
    current_time = int(time.time())
    options.browser_preferences = {
        'profile': {
            'last_engagement_time': str(current_time - (3 * 60 * 60)),  # 3 horas atrás
            'exited_cleanly': True,
            'exit_type': 'Normal',
        },
        'safebrowsing': {'enabled': True},
    }
    
    try:
        print("🌐 Abrindo navegador com seu perfil...")
        async with Chrome(options=options) as browser:
            tab = await browser.start()
            
            print(f"📍 Navegando para: {LOGIN_URL}")
            print("🛡️  Bypass automático do Cloudflare ativado!")
            
            # Context manager que faz bypass automático do Cloudflare
            async with tab.expect_and_bypass_cloudflare_captcha():
                await tab.go_to(LOGIN_URL)
            
            print("✅ Página carregada! Cloudflare bypassed (se havia)!")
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
            print("⏳ Aguardando 15 segundos para você visualizar...")
            await asyncio.sleep(15)
            
    except Exception as e:
        print(f"\n❌ ERRO: {str(e)}")
        import traceback
        traceback.print_exc()
    
    print("✅ Teste concluído!")

if __name__ == "__main__":
    print("⚠️  IMPORTANTE: Feche TODAS as instâncias do Chrome antes de rodar!")
    print("Aguardando 3 segundos...")
    time.sleep(3)
    asyncio.run(main())
