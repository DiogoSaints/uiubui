"""
Script para testar bypass do Cloudflare no Reclame Aqui
Usando DrissionPage - uma biblioteca robusta para automação
"""

from DrissionPage import ChromiumPage, ChromiumOptions
import time

# Credenciais
LOGIN_URL = "https://www.reclameaqui.com.br/area-da-empresa/"
EMAIL = "sac10@bbbaterias.com.br"
SENHA = "Simonesac1903"

def main():
    print("🚀 Iniciando teste de bypass Cloudflare...")
    
    # Configurar opções do navegador
    co = ChromiumOptions()
    co.set_argument('--no-sandbox')
    co.set_argument('--disable-dev-shm-usage')
    co.set_argument('--disable-blink-features=AutomationControlled')
    co.set_user_agent('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
    
    # Inicializar navegador
    print("🌐 Abrindo navegador...")
    page = ChromiumPage(addr_or_opts=co)
    
    try:
        # Navegar para a página de login
        print(f"📍 Navegando para: {LOGIN_URL}")
        page.get(LOGIN_URL)
        
        # Aguardar carregamento
        print("⏳ Aguardando carregamento da página (verificando Cloudflare)...")
        time.sleep(5)
        
        # Verificar se há Cloudflare
        if 'cloudflare' in page.html.lower() or 'checking your browser' in page.html.lower():
            print("🛡️  Cloudflare detectado! Aguardando bypass automático...")
            time.sleep(15)  # Aguardar mais tempo
        else:
            print("✅ Nenhum challenge do Cloudflare detectado!")
        
        # Tirar screenshot inicial
        print("📸 Tirando screenshot inicial...")
        page.get_screenshot(path='screenshot_inicial.png')
        print("💾 Screenshot salvo: screenshot_inicial.png")
        
        # Procurar campo de email
        print("🔍 Procurando campo de email...")
        
        # Tentar múltiplos seletores
        email_field = None
        email_selectors = [
            '@id=email',
            '@name=email',
            '@type=email',
            'input[placeholder*=mail]',
            'input[placeholder*=Email]',
        ]
        
        for selector in email_selectors:
            try:
                email_field = page.ele(selector, timeout=2)
                if email_field:
                    print(f"✅ Campo de email encontrado: {selector}")
                    break
            except:
                continue
        
        if not email_field:
            print("❌ Não foi possível encontrar o campo de email!")
            page.get_screenshot(path='erro_sem_campo_email.png')
            print("💾 Screenshot de erro salvo: erro_sem_campo_email.png")
            print("\n📋 Conteúdo da página:")
            print(page.html[:500])
            return
        
        # Preencher email
        print(f"✍️  Preenchendo email: {EMAIL}")
        email_field.input(EMAIL)
        time.sleep(1)
        
        # Procurar campo de senha
        print("🔍 Procurando campo de senha...")
        password_field = None
        password_selectors = [
            '@id=password',
            '@id=senha',
            '@name=password',
            '@name=senha',
            '@type=password',
        ]
        
        for selector in password_selectors:
            try:
                password_field = page.ele(selector, timeout=2)
                if password_field:
                    print(f"✅ Campo de senha encontrado: {selector}")
                    break
            except:
                continue
        
        if not password_field:
            print("❌ Não foi possível encontrar o campo de senha!")
            page.get_screenshot(path='erro_sem_campo_senha.png')
            print("💾 Screenshot de erro salvo: erro_sem_campo_senha.png")
            return
        
        # Preencher senha
        print("✍️  Preenchendo senha...")
        password_field.input(SENHA)
        time.sleep(1)
        
        # Procurar botão de login
        print("🔍 Procurando botão de login...")
        login_button = None
        button_selectors = [
            'button[type=submit]',
            'input[type=submit]',
            'button:contains(Entrar)',
            'button:contains(Login)',
            '@type=submit',
        ]
        
        for selector in button_selectors:
            try:
                login_button = page.ele(selector, timeout=2)
                if login_button:
                    print(f"✅ Botão de login encontrado: {selector}")
                    break
            except:
                continue
        
        if not login_button:
            print("❌ Não foi possível encontrar o botão de login!")
            page.get_screenshot(path='erro_sem_botao_login.png')
            print("💾 Screenshot de erro salvo: erro_sem_botao_login.png")
            return
        
        # Screenshot antes do login
        page.get_screenshot(path='antes_do_login.png')
        print("💾 Screenshot antes do login: antes_do_login.png")
        
        # Clicar no botão
        print("🖱️  Clicando no botão de login...")
        login_button.click()
        
        # Aguardar processamento
        print("⏳ Aguardando processamento do login...")
        time.sleep(5)
        
        # Verificar URL atual
        current_url = page.url
        print(f"📍 URL atual: {current_url}")
        
        # Screenshot final
        page.get_screenshot(path='resultado_login.png')
        print("💾 Screenshot final: resultado_login.png")
        
        # Verificar sucesso
        if 'area-da-empresa' in current_url and 'login' not in current_url.lower():
            print("\n✅ ========================================")
            print("🎉 LOGIN BEM-SUCEDIDO!")
            print("✅ BYPASS DO CLOUDFLARE FUNCIONOU!")
            print("========================================\n")
        elif 'cloudflare' in page.html.lower():
            print("\n⚠️  ========================================")
            print("❌ Bloqueado pelo Cloudflare")
            print("❌ O bypass NÃO funcionou")
            print("========================================\n")
        else:
            print("\n⚠️  ========================================")
            print("⚠️  Status desconhecido - verifique screenshots")
            print("========================================\n")
        
        # Aguardar visualização
        print("⏳ Aguardando 10 segundos para visualização...")
        time.sleep(10)
        
    except Exception as e:
        print(f"\n❌ ERRO: {str(e)}")
        try:
            page.get_screenshot(path='erro_geral.png')
            print("💾 Screenshot de erro salvo: erro_geral.png")
        except:
            print("❌ Não foi possível salvar screenshot do erro")
        
    finally:
        print("\n🔚 Fechando navegador...")
        page.quit()
        print("✅ Teste concluído!")

if __name__ == "__main__":
    main()
