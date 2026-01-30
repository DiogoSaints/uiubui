"""
Script SIMPLES para bypass do Cloudflare no Reclame Aqui
Usando Pydoll com bypass automático - SEM perfil (modo guest)
"""

import asyncio
import time
from pydoll.browser.chromium import Chrome
from pydoll.browser.options import ChromiumOptions

# Credenciais
LOGIN_URL = "https://www.reclameaqui.com.br/area-da-empresa/"
EMAIL = "sac10@bbbaterias@bbdi.com.br"
SENHA = "Simonesac1903"

async def main():
    print("🚀 Iniciando bypass automático do Cloudflare...")
    print("")
    
    # Configurar opções do Chrome (SEM perfil para evitar conflitos)
    options = ChromiumOptions()
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--window-size=1920,1080')
    
    # Preferências de navegador realistas (importante para o bypass)
    current_time = int(time.time())
    options.browser_preferences = {
        'profile': {
            'last_engagement_time': str(current_time - (3 * 60 * 60)),
            'exited_cleanly': True,
            'exit_type': 'Normal',
        },
        'safebrowsing': {'enabled': True},
    }
    
    try:
        print("🌐 Abrindo navegador...")
        async with Chrome(options=options) as browser:
            tab = await browser.start()
            
            print(f"📍 Navegando para: {LOGIN_URL}")
            print("🛡️  Bypass automático do Cloudflare ativado!")
            
            # Context manager que faz bypass automático do Cloudflare
            async with tab.expect_and_bypass_cloudflare_captcha():
                await tab.go_to(LOGIN_URL)
            
            print("✅ Página carregada! Cloudflare bypassed!")
            
            # Aguardar o Cloudflare Turnstile ser resolvido completamente
            # O botão só habilita depois que o turnstile é resolvido
            print("⏳ Aguardando Cloudflare Turnstile resolver (10 segundos)...")
            await asyncio.sleep(10)
            
            # Tirar screenshot inicial
            await tab.take_screenshot(path='screenshot_inicial.png')
            print("📸 Screenshot inicial salvo")
            
            # Debug: mostrar URL atual
            current_url = await tab.current_url
            print(f"🔍 URL atual: {current_url}")
            
            # Procurar e preencher campo de usuário/email
            print("🔍 Procurando campo de usuário/email via JS...")
            
            # Tentar preencher via JavaScript direto (mais robusto)
            try:
                js_fill_email = f"""
                (() => {{
                    const el = document.querySelector('#username');
                    if (el) {{
                        el.value = '{EMAIL}';
                        el.dispatchEvent(new Event('input', {{ bubbles: true }}));
                        el.dispatchEvent(new Event('change', {{ bubbles: true }}));
                        return true;
                    }}
                    return false;
                }})();
                """
                success = await tab.execute_script(js_fill_email)
                if success:
                    print(f"✅ Email preenchido via JS: {EMAIL}")
                else:
                    print("❌ Elemento #username não encontrado via JS")
                    await tab.take_screenshot(path='erro_js_email.png')
                    return
            except Exception as e:
                print(f"❌ Erro ao executar JS de email: {e}")
                
            await asyncio.sleep(1)
            
            # Preencher senha via JS
            print("✍️  Preenchendo senha via JS...")
            try:
                js_fill_pass = f"""
                (() => {{
                    const el = document.querySelector('#password');
                    if (el) {{
                        el.value = '{SENHA}';
                        el.dispatchEvent(new Event('input', {{ bubbles: true }}));
                        el.dispatchEvent(new Event('change', {{ bubbles: true }}));
                        return true;
                    }}
                    return false;
                }})();
                """
                success = await tab.execute_script(js_fill_pass)
                if success:
                    print("✅ Senha preenchida via JS")
                else:
                    print("❌ Elemento #password não encontrado via JS")
                    await tab.take_screenshot(path='erro_js_senha.png')
                    return
            except Exception as e:
                print(f"❌ Erro ao executar JS de senha: {e}")
                
            await asyncio.sleep(1)
            
            # Clicar no botão via JS
            print("🖱️  Clicando no botão de login via JS...")
            try:
                js_click_login = """
                (() => {
                    const btn = document.querySelector('button[type="submit"]');
                    if (btn) {
                        btn.disabled = false; // Forçar habilitação se estiver travado
                        btn.click();
                        return true;
                    }
                    return false;
                })();
                """
                success = await tab.execute_script(js_click_login)
                if success:
                    print("✅ Clique realizado via JS")
                else:
                    print("❌ Botão de submit não encontrado via JS")
                    await tab.take_screenshot(path='erro_js_click.png')
                    return
            except Exception as e:
                print(f"❌ Erro ao clicar via JS: {e}")
            
            # Screenshot antes do login (já clicado, mas só pra registro)
            await tab.take_screenshot(path='pos_clique_js.png')
            
            # Aguardar processamento
            print("⏳ Aguardando processamento...")
            await asyncio.sleep(5)
            
            # Verificar URL e resultado
            current_url = await tab.current_url
            print(f"📍 URL atual: {current_url}")
            
            # Screenshot final
            await tab.take_screenshot(path='resultado_login.png')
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
            print("⏳ Aguardando 20 segundos para você visualizar...")
            await asyncio.sleep(20)
            
    except Exception as e:
        print(f"\n❌ ERRO: {str(e)}")
        import traceback
        traceback.print_exc()
    
    print("\n✅ Teste concluído!")
    print("O navegador vai fechar em 3 segundos...")
    await asyncio.sleep(3)

if __name__ == "__main__":
    asyncio.run(main())
