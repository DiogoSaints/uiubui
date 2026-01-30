"""
Script para testar bypass do Cloudflare no Reclame Aqui
Usando Selenium com ChromeDriver
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time

# Credenciais
LOGIN_URL = "https://www.reclameaqui.com.br/area-da-empresa/"
EMAIL = "sac10@bbbaterias.com.br"
SENHA = "Simonesac1903"

def main():
    print("🚀 Iniciando teste de bypass Cloudflare...")
    
    # Configurar opções do Chrome para evitar detecção
    options = Options()
    
    # IMPORTANTE: Usar seu perfil do Chrome para ter histórico/cookies
    # Caminho padrão do perfil do Chrome no Windows
    user_data_dir = r"C:\Users\diogo\AppData\Local\Google\Chrome\User Data"
    profile_directory = "Default"  # ou "Profile 1", "Profile 2", etc se você usa múltiplos perfis
    
    options.add_argument(f'--user-data-dir={user_data_dir}')
    options.add_argument(f'--profile-directory={profile_directory}')
    
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu')
    options.add_argument('--window-size=1920,1080')
    options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    
    # Inicializar driver
    print("🌐 Abrindo navegador...")
    driver = webdriver.Chrome(options=options)
    
    # Executar script para remover propriedades de webdriver
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    driver.execute_cdp_cmd('Network.setUserAgentOverride', {
        "userAgent": 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    })
    
    try:
        # Navegar para a página de login
        print(f"📍 Navegando para: {LOGIN_URL}")
        driver.get(LOGIN_URL)
        
        # Aguardar um pouco para ver se aparece challenge do Cloudflare
        print("⏳ Aguardando carregamento da página (verificando Cloudflare)...")
        time.sleep(5)
        
        # Verificar se há challenge do Cloudflare
        page_source = driver.page_source.lower()
        if "cloudflare" in page_source or "checking your browser" in page_source:
            print("🛡️  Cloudflare detectado! Aguardando bypass...")
            time.sleep(10)  # Aguardar mais tempo para o bypass
        else:
            print("✅ Nenhum challenge do Cloudflare detectado!")
        
        # Tentar encontrar o formulário de login
        print("🔍 Procurando formulário de login...")
        wait = WebDriverWait(driver, 20)
        
        # Possíveis seletores para o campo de email
        email_selectors = [
            (By.ID, "email"),
            (By.NAME, "email"),
            (By.CSS_SELECTOR, "input[type='email']"),
            (By.CSS_SELECTOR, "input[placeholder*='email' i]"),
            (By.CSS_SELECTOR, "input[placeholder*='e-mail' i]"),
            (By.XPATH, "//input[contains(@type, 'email')]"),
        ]
        
        email_field = None
        for by, selector in email_selectors:
            try:
                email_field = wait.until(EC.presence_of_element_located((by, selector)))
                print(f"✅ Campo de email encontrado usando: {selector}")
                break
            except:
                continue
        
        if not email_field:
            print("❌ Não foi possível encontrar o campo de email!")
            print("📸 Tirando screenshot para análise...")
            driver.save_screenshot("erro_campo_email.png")
            print("💾 Screenshot salvo como: erro_campo_email.png")
            return
        
        # Preencher email
        print(f"✍️  Preenchendo email: {EMAIL}")
        email_field.clear()
        email_field.send_keys(EMAIL)
        time.sleep(1)
        
        # Procurar campo de senha
        password_selectors = [
            (By.ID, "password"),
            (By.ID, "senha"),
            (By.NAME, "password"),
            (By.NAME, "senha"),
            (By.CSS_SELECTOR, "input[type='password']"),
            (By.XPATH, "//input[contains(@type, 'password')]"),
        ]
        
        password_field = None
        for by, selector in password_selectors:
            try:
                password_field = driver.find_element(by, selector)
                print(f"✅ Campo de senha encontrado usando: {selector}")
                break
            except:
                continue
        
        if not password_field:
            print("❌ Não foi possível encontrar o campo de senha!")
            print("📸 Tirando screenshot para análise...")
            driver.save_screenshot("erro_campo_senha.png")
            print("💾 Screenshot salvo como: erro_campo_senha.png")
            return
        
        # Preencher senha
        print("✍️  Preenchendo senha...")
        password_field.clear()
        password_field.send_keys(SENHA)
        time.sleep(1)
        
        # Procurar botão de login
        login_button_selectors = [
            (By.CSS_SELECTOR, "button[type='submit']"),
            (By.XPATH, "//button[contains(text(), 'Entrar')]"),
            (By.XPATH, "//button[contains(text(), 'Login')]"),
            (By.XPATH, "//input[@type='submit']"),
            (By.CSS_SELECTOR, "input[type='submit']"),
        ]
        
        login_button = None
        for by, selector in login_button_selectors:
            try:
                login_button = driver.find_element(by, selector)
                print(f"✅ Botão de login encontrado usando: {selector}")
                break
            except:
                continue
        
        if not login_button:
            print("❌ Não foi possível encontrar o botão de login!")
            print("📸 Tirando screenshot para análise...")
            driver.save_screenshot("erro_botao_login.png")
            print("💾 Screenshot salvo como: erro_botao_login.png")
            return
        
        # Clicar no botão de login
        print("🖱️  Clicando no botão de login...")
        login_button.click()
        
        # Aguardar processamento
        print("⏳ Aguardando processamento do login...")
        time.sleep(5)
        
        # Verificar resultado
        current_url = driver.current_url
        print(f"📍 URL atual: {current_url}")
        
        # Tirar screenshot final
        print("📸 Tirando screenshot final...")
        driver.save_screenshot("resultado_login.png")
        print("💾 Screenshot salvo como: resultado_login.png")
        
        # Verificar se login foi bem-sucedido
        if "area-da-empresa" in current_url and "login" not in current_url.lower():
            print("🎉 LOGIN BEM-SUCEDIDO!")
            print("✅ Bypass do Cloudflare funcionou!")
        else:
            print("⚠️  Login pode não ter sido bem-sucedido. Verifique o screenshot.")
            
        # Aguardar um pouco para visualizar
        print("⏳ Aguardando 10 segundos para você visualizar...")
        time.sleep(10)
        
    except Exception as e:
        print(f"❌ Erro durante execução: {str(e)}")
        print("📸 Tirando screenshot do erro...")
        driver.save_screenshot("erro_geral.png")
        print("💾 Screenshot salvo como: erro_geral.png")
        
    finally:
        print("🔚 Fechando navegador...")
        driver.quit()
        print("✅ Teste concluído!")

if __name__ == "__main__":
    main()
